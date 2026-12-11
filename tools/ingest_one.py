#!/usr/bin/env python3
"""Ingest one Cameron County open data collection into the 956maps Portolan v0.3.0 catalog.

Supports:
  - arcgis_rest: paginated direct ArcGIS FeatureServer/Table queries -> native-CRS
    Hilbert-sorted GeoParquet + WGS84 PMTiles (or ZSTD Parquet for non-spatial tables)
  - vector_file: direct HTTP GeoJSON, GeoPackage, Shapefile ZIP, or GeoParquet URL ->
    optional Cameron County bbox clip -> Hilbert-sorted GeoParquet + WGS84 PMTiles
  - ckan_s3 / ckan_s3_multi / http_tabular: httpx streaming CSV/XLSX downloads ->
    GeoParquet+PMTiles for coord-bearing tables (with per-row EPSG:4326 vs EPSG:2279
    detection) or ZSTD Parquet with Cameron County bbox for tabular datasets.

Also outputs a DuckDB column profile JSON to <profiles-dir>/<collection_id>.json.
"""

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

import duckdb
import geopandas as gpd
import httpx
import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import pyproj
import shapely
from pmtiles.reader import MmapSource
from pmtiles.reader import Reader as PMTilesReader
from shapely.ops import transform as shapely_transform

sys.path.insert(0, str(Path(__file__).resolve().parent))

from repack_parquet import (  # noqa: E402
    DEFAULT_SPATIAL_ROW_GROUP_ROWS,
    DEFAULT_TABULAR_ROW_GROUP_ROWS,
    DEFAULT_ZSTD_LEVEL,
    repack_spatial_parquet,
    repack_tabular_parquet,
)
from stac_utils import (  # noqa: E402
    CAMERON_BBOX,
    CAMERON_DEFAULT_TERMS_URL,
    DEFAULT_TARGET,
    SCHEMA_FILE,
    SCHEMA_PORTOLAN_V030,
    SCHEMA_PROJECTION,
    SCHEMA_TABLE,
    SCHEMA_WEB_MAP_LINKS,
    arrow_type_to_stac,
    browser_url_for,
    build_default_style,
    build_navigation_links,
    full_extent_zoom,
    pick_collection_color,
    profile_parquet,
    render_baseline_thumbnail,
    sha256_multihash,
    sync_catalog_links,
    utc_now_rfc3339,
    write_json_atomic,
)

WORK_DIR = Path(__file__).resolve().parent.parent / "work"
DEFAULT_PLAN = WORK_DIR / "catalog_plan.json"
DEFAULT_PROFILES = WORK_DIR / "profiles"
DEFAULT_CATALOG_ROOT = Path(__file__).resolve().parent.parent / "catalog"

# Generous Rio Grande Valley / South Texas bounding box to filter (0, 0) / corrupt coords
PLAUSIBLE_CAMERON_WGS84 = (-99.2, 25.5, -96.8, 27.0)
# Corresponding NAD83 / Texas South (EPSG:2279, US survey feet) range for Cameron County region
PLAUSIBLE_CAMERON_2279 = (900_000.0, 16_200_000.0, 1_650_000.0, 17_000_000.0)


def http_get_with_retry(
    client: httpx.Client,
    url: str,
    params: dict[str, Any] | None = None,
    max_attempts: int = 5,
) -> httpx.Response:
    last_exc: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        try:
            resp = client.get(url, params=params)
            if resp.status_code in (429, 500, 502, 503, 504):
                raise httpx.HTTPStatusError(
                    f"Transient HTTP {resp.status_code}", request=resp.request, response=resp
                )
            resp.raise_for_status()
            return resp
        except Exception as exc:
            last_exc = exc
            if attempt < max_attempts:
                wait_s = min(2.0**attempt, 30.0)
                print(f"  retry {attempt}/{max_attempts} after error ({exc}); sleeping {wait_s:.0f}s", file=sys.stderr)
                time.sleep(wait_s)
    raise RuntimeError(f"GET {url} failed after {max_attempts} attempts: {last_exc}")


def download_file_streaming(client: httpx.Client, url: str, dest: Path, max_attempts: int = 4) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    last_exc: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        try:
            with client.stream("GET", url) as resp:
                if resp.status_code in (429, 500, 502, 503, 504):
                    raise httpx.HTTPStatusError(
                        f"Transient HTTP {resp.status_code}", request=resp.request, response=resp
                    )
                resp.raise_for_status()
                with dest.open("wb") as f:
                    for chunk in resp.iter_bytes(chunk_size=1024 * 256):
                        f.write(chunk)
            return dest
        except Exception as exc:
            last_exc = exc
            if attempt < max_attempts:
                wait_s = min(2.0**attempt, 20.0)
                print(f"  download retry {attempt}/{max_attempts} ({exc}); sleeping {wait_s:.0f}s", file=sys.stderr)
                time.sleep(wait_s)
    raise RuntimeError(f"Download {url} failed after {max_attempts} attempts: {last_exc}")


def fetch_arcgis_layer(
    layer_url: str,
    entry: dict[str, Any],
    work_dir: Path,
) -> tuple[gpd.GeoDataFrame | None, pd.DataFrame | None, dict[str, str], str | None]:
    """Fetch an ArcGIS Feature Layer or Table via direct paginated REST queries."""
    field_descriptions: dict[str, str] = {}
    where_clause = entry.get("where") or "1=1"
    spatial_filter_params: dict[str, str] = {}
    if entry.get("clip_to_cameron"):
        w, s, e, n = CAMERON_BBOX
        spatial_filter_params = {
            "geometry": f"{w},{s},{e},{n}",
            "geometryType": "esriGeometryEnvelope",
            "inSR": "4326",
            "spatialRel": "esriSpatialRelIntersects",
        }

    with httpx.Client(timeout=90.0, follow_redirects=True) as client:
        meta = http_get_with_retry(client, layer_url, params={"f": "json"}).json()
        for fld in meta.get("fields") or []:
            fname = fld.get("name")
            alias = fld.get("alias")
            if fname and alias and alias != fname:
                field_descriptions[fname] = alias

        max_rec = int(meta.get("maxRecordCount") or entry.get("max_record_count") or 1000)
        page_size = min(max_rec, 2000)
        oid_field = meta.get("objectIdField") or (meta.get("uniqueIdField") or {}).get("name") or "OBJECTID"

        cnt_params = {"where": where_clause, "returnCountOnly": "true", "f": "json", **spatial_filter_params}
        cnt_resp = http_get_with_retry(client, f"{layer_url}/query", params=cnt_params).json()
        total = int(cnt_resp.get("count") or 0)
        print(f"  ArcGIS REST {layer_url}: count={total}, page_size={page_size}, oid={oid_field}")

        geom_type = meta.get("geometryType") or entry.get("geometry_type")
        sr = (meta.get("extent") or {}).get("spatialReference") or {}
        wkid = sr.get("latestWkid") or sr.get("wkid")
        native_crs = entry.get("native_crs") or (f"EPSG:{wkid}" if wkid else "EPSG:4326")

        if not geom_type:
            rows: list[dict[str, Any]] = []
            offset = 0
            while True:
                data = http_get_with_retry(
                    client,
                    f"{layer_url}/query",
                    params={
                        "where": where_clause,
                        "outFields": "*",
                        "orderByFields": f"{oid_field} ASC",
                        "resultOffset": offset,
                        "resultRecordCount": page_size,
                        "f": "json",
                    },
                ).json()
                feats = data.get("features") or []
                if not feats:
                    break
                rows.extend(f.get("attributes") or {} for f in feats)
                offset += len(feats)
                if not data.get("exceededTransferLimit") and len(feats) < page_size:
                    break
            return None, pd.DataFrame(rows), field_descriptions, None

        chunks: list[gpd.GeoDataFrame] = []
        offset = 0
        page_num = 0
        while True:
            page_num += 1
            q_params = {
                "where": where_clause,
                "outFields": "*",
                "outSR": "4326",
                "orderByFields": f"{oid_field} ASC",
                "resultOffset": offset,
                "resultRecordCount": page_size,
                "f": "geojson",
                **spatial_filter_params,
            }
            resp = http_get_with_retry(client, f"{layer_url}/query", params=q_params)
            page_file = work_dir / f"page_{page_num:05d}.geojson"
            page_file.write_bytes(resp.content)
            payload = json.loads(resp.content)
            feats = payload.get("features") or []
            if not feats:
                break
            gdf_page = gpd.read_file(page_file)
            chunks.append(gdf_page)
            page_file.unlink(missing_ok=True)
            offset += len(feats)
            if page_num % 25 == 0 or offset >= total:
                print(f"  fetched {offset}/{total} features...")
            exceeded = (payload.get("properties") or {}).get("exceededTransferLimit", False)
            if not exceeded and len(feats) < page_size:
                break

        if not chunks:
            raise RuntimeError(f"Zero features returned from {layer_url}")

        gdf = gpd.GeoDataFrame(pd.concat(chunks, ignore_index=True), geometry="geometry", crs="EPSG:4326")

        # Normalize upstream ArcGIS CRS bugs: raw EPSG:3857 meters mixed into CRS84
        t_3857_to_4326 = pyproj.Transformer.from_crs("EPSG:3857", "EPSG:4326", always_xy=True)
        fixed_merc = 0
        new_geoms = []
        for geom in gdf.geometry:
            if geom is None or geom.is_empty:
                new_geoms.append(None)
                continue
            b = geom.bounds
            if abs(b[0]) > 180.0 or abs(b[2]) > 180.0 or abs(b[1]) > 90.0 or abs(b[3]) > 90.0:
                try:
                    geom = shapely_transform(t_3857_to_4326.transform, geom)
                    fixed_merc += 1
                except Exception:
                    geom = None
            new_geoms.append(geom)
        if fixed_merc:
            print(f"  reprojected {fixed_merc} raw EPSG:3857 geometries back to EPSG:4326")
            gdf = gdf.set_geometry(gpd.GeoSeries(new_geoms, index=gdf.index, crs="EPSG:4326"))

        minx, miny, maxx, maxy = PLAUSIBLE_CAMERON_WGS84
        bounds_df = gdf.geometry.bounds
        in_region = (
            gdf.geometry.notna()
            & ~gdf.geometry.is_empty
            & (bounds_df["maxx"] >= minx)
            & (bounds_df["minx"] <= maxx)
            & (bounds_df["maxy"] >= miny)
            & (bounds_df["miny"] <= maxy)
        )
        n_total = len(gdf)
        n_valid = int(in_region.sum())
        n_invalid = n_total - n_valid

        distinct_valid_pts = 0
        if n_valid > 0:
            c_pts = gdf.loc[in_region, "geometry"].centroid
            distinct_valid_pts = len({(round(float(p.x), 3), round(float(p.y), 3)) for p in c_pts})

        if n_valid == 0 or (n_invalid > 0 and (n_invalid / max(n_total, 1)) > 0.25 and distinct_valid_pts <= 2):
            print(
                f"  converting dummy-geometry ArcGIS layer to tabular Parquet "
                f"(valid_cameron={n_valid}/{n_total}, distinct_pts={distinct_valid_pts})"
            )
            df_attrs = pd.DataFrame(gdf.drop(columns=["geometry"]))
            return None, df_attrs, field_descriptions, None

        if n_invalid > 0:
            print(f"  filtered {n_invalid} out-of-bounds/null geometries from ArcGIS layer")
            gdf = gdf.loc[in_region].copy()

        if native_crs and native_crs != "EPSG:4326":
            try:
                gdf = gdf.to_crs(native_crs)
            except Exception as exc:
                print(f"  warning: could not project to {native_crs} ({exc}); keeping EPSG:4326", file=sys.stderr)
                native_crs = "EPSG:4326"
        return gdf, None, field_descriptions, native_crs


def fetch_vector_file(
    entry: dict[str, Any],
    work_dir: Path,
) -> tuple[gpd.GeoDataFrame, str]:
    """Download a direct GeoJSON, GeoPackage, Shapefile ZIP, or GeoParquet vector file."""
    url = entry["urls"][0]
    url_clean = url.split("?", 1)[0]
    ext = Path(url_clean).suffix.lower() or ".geojson"
    dest = work_dir / f"source{ext}"
    with httpx.Client(timeout=180.0, follow_redirects=True) as client:
        print(f"  downloading {url} -> {dest.name}")
        download_file_streaming(client, url, dest)

    if ext == ".parquet":
        gdf = gpd.read_parquet(dest)
    else:
        layer = entry.get("layer")
        gdf = gpd.read_file(dest, layer=layer) if layer else gpd.read_file(dest)

    if gdf.crs is None:
        gdf = gdf.set_crs(entry.get("native_crs") or "EPSG:4326")

    if entry.get("clip_to_cameron"):
        w, s, e, n = CAMERON_BBOX
        clip_poly = shapely.box(w, s, e, n)
        clip_gdf = gpd.GeoDataFrame(geometry=[clip_poly], crs="EPSG:4326").to_crs(gdf.crs)
        gdf = gdf[gdf.geometry.intersects(clip_gdf.geometry.iloc[0])].copy()

    epsg = gdf.crs.to_epsg() if gdf.crs else 4326
    crs_str = f"EPSG:{epsg}" if epsg else "EPSG:4326"
    if not epsg:
        gdf = gdf.to_crs("EPSG:4326")
    return gdf, crs_str


def load_tabular_file(path: Path, source_label: str | None = None) -> pd.DataFrame:
    suffix = path.suffix.lower()
    if suffix in (".xlsx", ".xls"):
        df = pd.read_excel(path, engine="openpyxl")
    else:
        try:
            df = pd.read_csv(path, low_memory=False)
        except UnicodeDecodeError:
            df = pd.read_csv(path, low_memory=False, encoding="latin-1")
    drop_cols = [c for c in df.columns if str(c).startswith("Unnamed:") and df[c].isna().all()]
    if drop_cols:
        df = df.drop(columns=drop_cols)
    if source_label is not None:
        df["_source_resource"] = source_label
    return df


def fetch_tabular_sources(
    entry: dict[str, Any],
    work_dir: Path,
) -> tuple[gpd.GeoDataFrame | None, pd.DataFrame | None, str | None]:
    urls: list[str] = entry["urls"]
    res_names: list[str] = entry.get("resource_names") or [f"part_{i}" for i in range(len(urls))]
    downloaded: list[tuple[Path, str]] = []

    with httpx.Client(timeout=180.0, follow_redirects=True) as client:
        for i, url in enumerate(urls):
            url_clean = url.split("?", 1)[0]
            ext = Path(url_clean).suffix.lower()
            if ext not in (".csv", ".xlsx", ".xls"):
                ext = ".csv"
            dest = work_dir / f"source_{i:02d}{ext}"
            print(f"  downloading {url} -> {dest.name}")
            download_file_streaming(client, url, dest)
            downloaded.append((dest, res_names[i] if i < len(res_names) else dest.name))

    coord_cfg = entry.get("coord_columns")
    if not coord_cfg:
        all_csv = all(p.suffix.lower() == ".csv" for p, _ in downloaded)
        if all_csv and len(downloaded) == 1:
            return None, None, str(downloaded[0][0])
        frames = [
            load_tabular_file(p, lbl if len(downloaded) > 1 else None)
            for p, lbl in downloaded
        ]
        df = pd.concat(frames, ignore_index=True)
        return None, df, None

    frames = [
        load_tabular_file(p, lbl if len(downloaded) > 1 else None)
        for p, lbl in downloaded
    ]
    df = pd.concat(frames, ignore_index=True)
    x_col = coord_cfg["x"]
    y_col = coord_cfg["y"]
    xs = pd.to_numeric(df[x_col], errors="coerce")
    ys = pd.to_numeric(df[y_col], errors="coerce")

    fb_lon_col = coord_cfg.get("fallback_lon")
    fb_lat_col = coord_cfg.get("fallback_lat")
    if fb_lon_col and fb_lat_col and fb_lon_col in df.columns and fb_lat_col in df.columns:
        fb_x = pd.to_numeric(df[fb_lon_col], errors="coerce")
        fb_y = pd.to_numeric(df[fb_lat_col], errors="coerce")
        need_fb = xs.isna() | ys.isna() | (xs == 0) | (ys == 0)
        xs = xs.where(~need_fb, fb_x)
        ys = ys.where(~need_fb, fb_y)

    w_minx, w_miny, w_maxx, w_maxy = PLAUSIBLE_CAMERON_WGS84
    p_minx, p_miny, p_maxx, p_maxy = PLAUSIBLE_CAMERON_2279
    is_wgs = (xs >= w_minx) & (xs <= w_maxx) & (ys >= w_miny) & (ys <= w_maxy)
    is_2279 = (xs >= p_minx) & (xs <= p_maxx) & (ys >= p_miny) & (ys <= p_maxy)
    n_wgs = int(is_wgs.sum())
    n_2279 = int(is_2279.sum())
    valid_mask = is_wgs | is_2279
    n_dropped = int((~valid_mask).sum())
    print(f"  per-row CRS detection: epsg2279={n_2279}, epsg4326={n_wgs}, invalid_or_null={n_dropped}")

    if n_wgs == 0 and n_2279 == 0:
        print("  no valid coordinates found; falling back to tabular Parquet")
        return None, df, None

    df_valid = df.loc[valid_mask].copy()
    xv = xs.loc[valid_mask].to_numpy(dtype=float)
    yv = ys.loc[valid_mask].to_numpy(dtype=float)
    wgs_sub = is_wgs.loc[valid_mask].to_numpy()

    if n_2279 == 0:
        crs_str = "EPSG:4326"
        geoms = gpd.points_from_xy(xv, yv)
    elif n_wgs == 0:
        crs_str = "EPSG:2279"
        geoms = gpd.points_from_xy(xv, yv)
    else:
        crs_str = "EPSG:2279"
        t_4326_to_2279 = pyproj.Transformer.from_crs("EPSG:4326", "EPSG:2279", always_xy=True)
        tx, ty = t_4326_to_2279.transform(xv[wgs_sub], yv[wgs_sub])
        xv_out = xv.copy()
        yv_out = yv.copy()
        xv_out[wgs_sub] = np.asarray(tx, dtype=float)
        yv_out[wgs_sub] = np.asarray(ty, dtype=float)
        geoms = gpd.points_from_xy(xv_out, yv_out)
        print(f"  normalized {n_wgs} EPSG:4326 rows into EPSG:2279 (total valid={len(df_valid)})")

    gdf = gpd.GeoDataFrame(df_valid, geometry=geoms, crs=crs_str)

    gdf_wgs = gdf.to_crs("EPSG:4326")
    in_bounds = (
        (gdf_wgs.geometry.x >= w_minx)
        & (gdf_wgs.geometry.x <= w_maxx)
        & (gdf_wgs.geometry.y >= w_miny)
        & (gdf_wgs.geometry.y <= w_maxy)
    )
    dropped_oob = int((~in_bounds).sum())
    if dropped_oob:
        print(f"  filtered {dropped_oob} out-of-bounds coordinate rows")
        gdf = gdf.loc[in_bounds].copy()

    redundant = [c for c in ("LAT", "LONG", "Lat", "Long", "lat", "lon", "latitude", "longitude") if c in gdf.columns]
    if redundant and crs_str == "EPSG:4326":
        gdf = gdf.drop(columns=redundant)

    return gdf, None, crs_str


def write_portolan_geoparquet(
    gdf: gpd.GeoDataFrame,
    out_parquet: Path,
    work_dir: Path,
    row_group_rows: int = DEFAULT_SPATIAL_ROW_GROUP_ROWS,
    collection_id: str = "",
) -> tuple[gpd.GeoDataFrame, list[float], int]:
    """Repair geometries, write Hilbert-sorted GeoParquet 1.1 with float32 bbox & ZSTD-15."""
    initial_n = len(gdf)
    gdf = gdf[gdf.geometry.notna() & ~gdf.geometry.is_empty].copy()
    gdf["geometry"] = shapely.make_valid(gdf.geometry.to_numpy())
    gdf = gdf[gdf.geometry.notna() & ~gdf.geometry.is_empty].copy()
    dropped = initial_n - len(gdf)

    if "bbox" in gdf.columns:
        gdf = gdf.drop(columns=["bbox"])

    tmp_raw = work_dir / "raw_geo.parquet"
    gdf.to_parquet(tmp_raw, index=False, compression="zstd")

    repack_spatial_parquet(
        tmp_raw,
        out_parquet,
        collection_id=collection_id,
        row_group_rows=row_group_rows,
        zstd_level=DEFAULT_ZSTD_LEVEL,
    )

    gdf_clean = gpd.read_parquet(out_parquet)
    if "bbox" in gdf_clean.columns:
        gdf_clean = gdf_clean.drop(columns=["bbox"])
    gdf_wgs84 = gdf_clean.to_crs("EPSG:4326") if gdf_clean.crs is not None else gdf_clean
    minx, miny, maxx, maxy = [round(float(v), 6) for v in gdf_wgs84.total_bounds]
    bbox_wgs84 = [minx, miny, maxx, maxy]
    return gdf_wgs84, bbox_wgs84, dropped


def write_portolan_tabular_parquet(
    df: pd.DataFrame | None,
    single_csv_path: str | None,
    out_parquet: Path,
    row_group_rows: int = DEFAULT_TABULAR_ROW_GROUP_ROWS,
    collection_id: str = "",
) -> None:
    """Write hygiene-cleaned, composite-sorted ZSTD-15 Parquet with bounded row groups."""
    out_parquet.parent.mkdir(parents=True, exist_ok=True)
    tmp_raw = out_parquet.with_suffix(".raw.parquet")
    if single_csv_path is not None:
        con = duckdb.connect()
        p_in = single_csv_path.replace("'", "''")
        p_out = str(tmp_raw).replace("'", "''")
        try:
            con.execute(
                f"""
                COPY (SELECT * FROM read_csv_auto('{p_in}', ignore_errors=true))
                TO '{p_out}' (FORMAT PARQUET, COMPRESSION ZSTD, ROW_GROUP_SIZE {row_group_rows});
                """
            )
            con.close()
            repack_tabular_parquet(
                tmp_raw,
                out_parquet,
                collection_id=collection_id,
                row_group_rows=row_group_rows,
                zstd_level=DEFAULT_ZSTD_LEVEL,
            )
            tmp_raw.unlink(missing_ok=True)
            return
        except Exception as exc:
            con.close()
            tmp_raw.unlink(missing_ok=True)
            print(f"  DuckDB CSV load fallback to pandas ({exc})", file=sys.stderr)
            df = load_tabular_file(Path(single_csv_path))

    assert df is not None
    for col in df.columns:
        if df[col].dtype == object:
            df[col] = df[col].where(df[col].notna(), None).map(
                lambda v: None if v is None else str(v)
            )
    table = pa.Table.from_pandas(df, preserve_index=False)
    pq.write_table(table, tmp_raw, compression="zstd", row_group_size=row_group_rows)
    repack_tabular_parquet(
        tmp_raw,
        out_parquet,
        collection_id=collection_id,
        row_group_rows=row_group_rows,
        zstd_level=DEFAULT_ZSTD_LEVEL,
    )
    tmp_raw.unlink(missing_ok=True)


def generate_pmtiles(
    gdf_wgs84: gpd.GeoDataFrame,
    bbox_wgs84: list[float],
    coll_id: str,
    geom_type: str,
    out_pmtiles: Path,
    work_dir: Path,
    keep_fields: list[str] | None = None,
    max_zoom: int = 14,
) -> dict[str, Any]:
    """Generate PMTiles via tippecanoe with vertex-gated limits and safe maxzoom cap."""
    geojsonseq = work_dir / f"{coll_id}.geojsonseq"
    gdf_export = gdf_wgs84.copy()
    if keep_fields:
        valid_fields = [c for c in keep_fields if c in gdf_export.columns and c != "geometry"]
        if valid_fields:
            gdf_export = gdf_export[[*valid_fields, "geometry"]].copy()
    for col in gdf_export.columns:
        if col == "geometry":
            continue
        if pd.api.types.is_datetime64_any_dtype(gdf_export[col]):
            gdf_export[col] = gdf_export[col].map(lambda v: None if pd.isna(v) else v.isoformat())
    gdf_export.to_file(geojsonseq, driver="GeoJSONSeq")

    ext_z = full_extent_zoom(bbox_wgs84)
    min_z = max(0, min(ext_z - 1, 9))
    n_feats = len(gdf_export)
    total_vertices = int(shapely.get_num_coordinates(gdf_export.geometry.to_numpy()).sum()) if n_feats > 0 else 0
    max_z = max(min_z, min(max_zoom, 14))

    cmd = [
        "tippecanoe",
        "-o",
        str(out_pmtiles),
        "-l",
        coll_id,
        "-Z",
        str(min_z),
        "-z",
        str(max_z),
        "--read-parallel",
        "--force",
        "--quiet",
    ]
    if keep_fields:
        for field in keep_fields:
            if field in gdf_export.columns and field != "geometry":
                cmd.extend(["-y", field])
    if n_feats <= 5_000 and total_vertices <= 200_000:
        cmd.extend(["--no-feature-limit", "--no-tile-size-limit", "--no-tiny-polygon-reduction"])
    else:
        cmd.extend(["--coalesce-densest-as-needed", "--extend-zooms-if-still-dropping"])
    cmd.append(str(geojsonseq))

    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"tippecanoe failed ({proc.returncode}): {proc.stderr}")

    with out_pmtiles.open("rb") as f:
        reader = PMTilesReader(MmapSource(f))
        hdr = reader.header()
        meta = reader.metadata()
    layers = [lyr["id"] for lyr in (meta.get("vector_layers") or [])] or [coll_id]
    return {
        "min_zoom": hdr.get("min_zoom"),
        "max_zoom": hdr.get("max_zoom"),
        "layers": layers,
    }


def sanitize_description(raw: str) -> str:
    """Strip HTML tags and wrap bare URLs in markdown links."""
    text = html.unescape(raw or "")
    text = re.sub(r"<[^>]+>", " ", text)
    text = " ".join(text.split())
    text = re.sub(
        r"(?<![(\[<\"'])(https?://[^\s)\]>\"',;]+)",
        lambda m: f"[{m.group(1)}]({m.group(1)})",
        text,
    )
    return text.strip()


def write_collection_docs_and_stac(
    entry: dict[str, Any],
    plan: dict[str, Any],
    coll_dir: Path,
    parquet_path: Path,
    profile: dict[str, Any],
    field_descriptions: dict[str, str],
    pmtiles_path: Path | None,
    pmtiles_info: dict[str, Any] | None,
    style_path: Path | None,
    thumb_path: Path | None,
) -> None:
    target_cfg = dict(DEFAULT_TARGET)
    if isinstance(plan.get("target"), dict):
        target_cfg.update(plan["target"])

    subcat = entry["subcatalog"]
    coll_id = entry["collection_id"]
    title = entry["title"]
    is_spatial = profile["is_spatial"]
    crs_str = profile["crs"]
    bbox = profile["bbox_wgs84"]
    updated = utc_now_rfc3339()
    public_base = target_cfg["public_base"].rstrip("/")
    rel_json_path = f"{subcat}/{coll_id}/collection.json"
    parquet_url = f"{public_base}/{subcat}/{coll_id}/{parquet_path.name}"
    producer_name = entry.get("organization") or "Cameron County, Texas"

    table_columns: list[dict[str, str]] = []
    for col in profile["columns"]:
        cname = col["name"]
        if cname == "bbox":
            desc = "GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning."
        elif cname == "geometry":
            desc = f"Feature geometry ({entry.get('geometry_type') or 'Vector'}) stored in {crs_str or 'EPSG:4326'}."
        else:
            alias = field_descriptions.get(cname)
            if alias:
                desc = f"{alias} (source field `{cname}`)."
            else:
                desc = f"Source attribute `{cname}` ({col['dtype']}; publisher has not released a separate field definition)."
        table_columns.append({
            "name": cname,
            "type": arrow_type_to_stac(col["dtype"]),
            "description": desc,
        })

    license_id = entry.get("license") or "other"
    license_url = entry.get("license_url") or CAMERON_DEFAULT_TERMS_URL

    extensions = [SCHEMA_PORTOLAN_V030, SCHEMA_TABLE, SCHEMA_FILE]
    if is_spatial:
        extensions.append(SCHEMA_WEB_MAP_LINKS)
        if crs_str and crs_str.startswith("EPSG:"):
            extensions.append(SCHEMA_PROJECTION)

    assets: dict[str, dict[str, Any]] = {
        "data": {
            "href": f"./{parquet_path.name}",
            "type": "application/vnd.apache.parquet",
            "title": f"{title} ({'GeoParquet' if is_spatial else 'Parquet'})",
            "description": (
                f"Primary {'Hilbert-sorted GeoParquet 1.1 dataset with bbox covering column in ' + (crs_str or 'EPSG:4326') if is_spatial else 'ZSTD-compressed Parquet table'} for {title}."
            ),
            "roles": ["data"],
            "file:size": parquet_path.stat().st_size,
            "file:checksum": sha256_multihash(parquet_path),
        }
    }
    if is_spatial and pmtiles_path and pmtiles_path.exists():
        assets["visual"] = {
            "href": f"./{pmtiles_path.name}",
            "type": "application/vnd.pmtiles",
            "title": f"{title} Vector Tiles (PMTiles)",
            "description": f"Web Mercator vector tile archive (PMTiles) for interactive browser rendering of {title}.",
            "roles": ["visual"],
            "file:size": pmtiles_path.stat().st_size,
            "file:checksum": sha256_multihash(pmtiles_path),
        }
    if is_spatial and style_path and style_path.exists():
        assets["style-default"] = {
            "href": f"./styles/{style_path.name}",
            "type": "application/vnd.mapbox.style+json",
            "title": "Default Style",
            "description": f"Default MapLibre GL v8 vector tile style for {title}.",
            "roles": ["style", "default"],
            "file:size": style_path.stat().st_size,
            "file:checksum": sha256_multihash(style_path),
        }
    if is_spatial and thumb_path and thumb_path.exists():
        assets["thumbnail"] = {
            "href": f"./{thumb_path.name}",
            "type": "image/jpeg",
            "title": f"{title} Preview",
            "description": f"3:2 map preview thumbnail rendered from the default style for {title}.",
            "roles": ["thumbnail"],
            "file:size": thumb_path.stat().st_size,
            "file:checksum": sha256_multihash(thumb_path),
        }

    source_page = entry.get("source_page_url") or entry["urls"][0]
    links: list[dict[str, Any]] = [
        {"rel": "root", "href": "../../catalog.json", "type": "application/json"},
        {"rel": "parent", "href": "../catalog.json", "type": "application/json"},
        {
            "rel": "describedby",
            "href": "./README.md",
            "type": "text/markdown",
            "title": f"{title} README",
        },
        {
            "rel": "agents",
            "href": "./AGENTS.md",
            "type": "text/markdown",
            "title": f"{title} agent guide",
        },
        {
            "rel": "via",
            "href": source_page,
            "type": "text/html",
            "title": f"Upstream {producer_name} source page",
        },
    ]
    if license_id == "other":
        links.append({
            "rel": "license",
            "href": license_url,
            "type": "text/html",
            "title": f"{producer_name} Terms of Use",
        })
    if is_spatial and pmtiles_path and pmtiles_info:
        links.append({
            "rel": "pmtiles",
            "href": f"./{pmtiles_path.name}",
            "type": "application/vnd.pmtiles",
            "title": f"{title} PMTiles",
            "pmtiles:layers": pmtiles_info["layers"],
        })
    links.extend(build_navigation_links(rel_json_path, target_cfg))

    raw_desc = sanitize_description(entry.get("description") or "")
    base_summary = raw_desc if raw_desc else f"{title} published by {producer_name}."
    stac_desc = (
        f"{base_summary} Mirrored from [{producer_name}]({source_page}) in cloud-native "
        f"{'GeoParquet and PMTiles' if is_spatial else 'ZSTD Parquet'} format. "
        f"Explore and download on the [956maps data browser]({browser_url_for(rel_json_path, target_cfg)}), "
        f"and read [AGENTS.md](AGENTS.md) for DuckDB queries and schema details."
    )

    collection: dict[str, Any] = {
        "type": "Collection",
        "stac_version": "1.1.0",
        "stac_extensions": extensions,
        "id": coll_id,
        "title": title,
        "description": stac_desc,
        "license": license_id,
        "keywords": sorted({*(entry.get("tags") or []), "Cameron County", "Rio Grande Valley", "Texas", subcat}),
        "providers": [
            {
                "name": producer_name,
                "roles": ["producer"],
                "url": source_page,
            },
            {
                "name": "Isaac Corley",
                "roles": ["host"],
                "url": "https://isaac.earth",
            },
        ],
        "extent": {
            "spatial": {"bbox": [bbox]},
            "temporal": {"interval": [profile.get("temporal_interval") or [None, None]]},
        },
        "updated": updated,
        "table:columns": table_columns,
        "table:row_count": profile["row_count"],
        "assets": assets,
        "links": links,
    }
    if is_spatial:
        collection["geoparquet:feature_count"] = profile["row_count"]
        if crs_str and crs_str.startswith("EPSG:"):
            collection["proj:code"] = crs_str

    write_json_atomic(coll_dir / "collection.json", collection)

    # Neutral Source Cooperative README.md
    schema_lines = ["| Column | Type | Null % | Description |", "| --- | --- | ---: | --- |"]
    desc_by_name = {c["name"]: c["description"] for c in table_columns}
    for col in profile["columns"]:
        schema_lines.append(
            f"| `{col['name']}` | `{col['dtype']}` | {col['null_pct']}% | {desc_by_name[col['name']]} |"
        )

    sql_load = "INSTALL spatial; LOAD spatial;\nINSTALL httpfs; LOAD httpfs;\n\n" if is_spatial else "INSTALL httpfs; LOAD httpfs;\n\n"
    readme_text = (
        f"# {title}\n\n"
        f"**[Open in data browser]({browser_url_for(rel_json_path, target_cfg)}) · "
        f"[Hosting repository]({target_cfg['hosting_url']})**\n\n"
        f"> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.\n\n"
        f"{base_summary}\n\n"
        f"## Quick Start (DuckDB)\n\n"
        f"```sql\n"
        f"{sql_load}"
        f"SELECT count(*) AS row_count\n"
        f"FROM read_parquet('{parquet_url}');\n"
        f"```\n\n"
        f"## Schema\n\n"
        + "\n".join(schema_lines)
        + "\n\n"
        f"## License & Provenance\n\n"
        f"- **Producer:** {producer_name}\n"
        f"- **Upstream source:** [{source_page}]({source_page})\n"
        f"- **License:** `{license_id}`"
        + (f" ([Terms of Use]({license_url}))" if license_id == "other" else "")
        + "\n"
        f"- **Native CRS:** `{crs_str or 'Non-spatial tabular (Cameron County AOI bbox)'}`\n"
        f"- **Mirror sync timestamp:** See `updated` in `collection.json`.\n"
    )
    (coll_dir / "README.md").write_text(readme_text)

    crs_note = (
        f"Native CRS is `{crs_str}`. "
        + (
            "Units are **US survey feet** (`ST_Area` returns sq ft; divide by `27878400.0` for sq mi or `43560.0` for acres)."
            if crs_str in ("EPSG:2279", "EPSG:6586")
            else "Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances)."
            if crs_str == "EPSG:4326"
            else "Check CRS units before distance/area calculations."
        )
        if is_spatial
        else "Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest."
    )
    join_cols = entry.get("geo_join_columns") or []
    join_note = (
        f"Potential geographic join columns: {', '.join(f'`{c}`' for c in join_cols)}."
        if join_cols
        else "Inspect `table:columns` in `collection.json` for join keys with sibling collections."
    )
    sample_cols = [c["name"] for c in profile["columns"] if c["name"] not in ("geometry", "bbox")][:5]
    select_list = ", ".join(f'"{c}"' for c in sample_cols) or "*"
    agents_text = (
        f"# AGENTS.md — {title}\n\n"
        f"## Access\n\n"
        f"- **Data URL:** `{parquet_url}`\n"
        f"- **STAC Collection:** `{public_base}/{rel_json_path}`\n"
        f"- **Upstream Source:** {source_page}\n\n"
        f"## Coordinate System & Geography\n\n"
        f"{crs_note}\n\n"
        f"{join_note}\n\n"
        f"## Tested DuckDB Recipes\n\n"
        f"```sql\n"
        f"{sql_load}"
        f"-- Inspect sample records\n"
        f"SELECT {select_list}\n"
        f"FROM read_parquet('{parquet_url}')\n"
        f"LIMIT 10;\n"
        f"```\n\n"
        f"## Production Command\n\n"
        f"```bash\n"
        f"uv run --python 3.13 tools/ingest_one.py --collection {coll_id}\n"
        f"```\n"
    )
    (coll_dir / "AGENTS.md").write_text(agents_text)


def ingest_collection(
    plan_path: Path,
    collection_id: str,
    catalog_root: Path,
    profiles_dir: Path,
    skip_sync: bool = False,
) -> dict[str, Any]:
    plan = json.loads(plan_path.read_text())
    entry = next((c for c in plan["collections"] if c["collection_id"] == collection_id), None)
    if entry is None:
        raise SystemExit(f"Collection '{collection_id}' not found in {plan_path}")

    subcat = entry["subcatalog"]
    coll_dir = catalog_root / subcat / collection_id
    coll_dir.mkdir(parents=True, exist_ok=True)
    parquet_path = coll_dir / f"{collection_id}.parquet"
    pmtiles_path: Path | None = None
    pmtiles_info: dict[str, Any] | None = None
    style_path: Path | None = None
    thumb_path: Path | None = None
    field_descriptions: dict[str, str] = {}
    dropped_geoms = 0

    print(f"=== Ingesting {subcat}/{collection_id} ({entry['source_type']}) ===")
    with tempfile.TemporaryDirectory(prefix=f"956maps_{collection_id}_") as tmp_str:
        work_dir = Path(tmp_str)
        src_type = entry["source_type"]

        if src_type == "arcgis_rest":
            gdf, df, field_descriptions, crs_str = fetch_arcgis_layer(entry["urls"][0], entry, work_dir)
            single_csv = None
        elif src_type == "vector_file":
            gdf, crs_str = fetch_vector_file(entry, work_dir)
            df = None
            single_csv = None
        elif src_type in ("ckan_s3", "ckan_s3_multi", "ckan_datastore", "http_tabular"):
            gdf, df, single_csv_or_crs = fetch_tabular_sources(entry, work_dir)
            if gdf is not None:
                crs_str = single_csv_or_crs
                single_csv = None
            else:
                crs_str = None
                single_csv = single_csv_or_crs
        else:
            raise ValueError(f"Unsupported source_type: {src_type}")

        if gdf is not None:
            is_spatial = True
            rg_rows = int(entry.get("row_group_rows") or DEFAULT_SPATIAL_ROW_GROUP_ROWS)
            gdf_wgs84, bbox_wgs84, dropped_geoms = write_portolan_geoparquet(
                gdf, parquet_path, work_dir, row_group_rows=rg_rows, collection_id=collection_id
            )
            pmtiles_path = coll_dir / f"{collection_id}.pmtiles"
            geom_type = entry.get("geometry_type") or str(gdf_wgs84.geometry.geom_type.mode().iloc[0])
            pmtiles_info = generate_pmtiles(
                gdf_wgs84,
                bbox_wgs84,
                collection_id,
                geom_type,
                pmtiles_path,
                work_dir,
                keep_fields=entry.get("pmtiles_keep_fields"),
                max_zoom=int(entry.get("pmtiles_max_zoom") or 14),
            )
            style_dir = coll_dir / "styles"
            style_dir.mkdir(parents=True, exist_ok=True)
            style_path = style_dir / "default.json"
            style_doc = build_default_style(
                collection_id, entry["title"], subcat, geom_type, pmtiles_info["layers"][0]
            )
            write_json_atomic(style_path, style_doc)

            thumb_path = coll_dir / f"{collection_id}.thumb.jpg"
            fill_c, stroke_c = pick_collection_color(subcat, collection_id)
            render_baseline_thumbnail(gdf_wgs84, thumb_path, fill_c, stroke_c)
        else:
            is_spatial = False
            bbox_wgs84 = list(CAMERON_BBOX)
            rg_rows = int(entry.get("row_group_rows") or DEFAULT_TABULAR_ROW_GROUP_ROWS)
            write_portolan_tabular_parquet(
                df, single_csv, parquet_path, row_group_rows=rg_rows, collection_id=collection_id
            )
            (coll_dir / f"{collection_id}.pmtiles").unlink(missing_ok=True)
            (coll_dir / f"{collection_id}.thumb.jpg").unlink(missing_ok=True)
            styles_dir = coll_dir / "styles"
            if styles_dir.is_dir():
                shutil.rmtree(styles_dir)

    profile_path = profiles_dir / f"{collection_id}.json"
    profile = profile_parquet(
        parquet_path=parquet_path,
        collection_id=collection_id,
        subcatalog=subcat,
        is_spatial=is_spatial,
        bbox_wgs84=bbox_wgs84,
        crs_str=crs_str,
        out_profile_path=profile_path,
        dropped_null_geoms=dropped_geoms,
    )

    write_collection_docs_and_stac(
        entry=entry,
        plan=plan,
        coll_dir=coll_dir,
        parquet_path=parquet_path,
        profile=profile,
        field_descriptions=field_descriptions,
        pmtiles_path=pmtiles_path,
        pmtiles_info=pmtiles_info,
        style_path=style_path,
        thumb_path=thumb_path,
    )

    if not skip_sync:
        sync_catalog_links(catalog_root, plan)

    print(
        f"  DONE {subcat}/{collection_id}: rows={profile['row_count']}, "
        f"parquet={profile['file_size_bytes']:,}B, spatial={is_spatial}, "
        f"profile={profile_path}"
    )
    return profile


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest a single collection into 956maps-catalog.")
    parser.add_argument("--plan", type=Path, default=DEFAULT_PLAN)
    parser.add_argument("--collection", required=True, help="collection_id from catalog_plan.json")
    parser.add_argument("--catalog-root", type=Path, default=DEFAULT_CATALOG_ROOT)
    parser.add_argument("--profiles-dir", type=Path, default=DEFAULT_PROFILES)
    parser.add_argument(
        "--skip-sync",
        action="store_true",
        help="Skip updating parent/root catalog.json links (useful during parallel batch runs).",
    )
    args = parser.parse_args()
    ingest_collection(
        plan_path=args.plan,
        collection_id=args.collection,
        catalog_root=args.catalog_root,
        profiles_dir=args.profiles_dir,
        skip_sync=args.skip_sync,
    )


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Repack & optimize spatial GeoParquet 1.1 and tabular Parquet collections.

Implements empirically validated optimizations for DuckDB-WASM / hyparquet range queries:
  - Spatial GeoParquet 1.1: DuckDB ST_Hilbert sort, default 2,048 rows/RG (1,024 for
    vertex-heavy polygons), outward-rounded float32 bbox struct, 1e-7 deg (~1 cm)
    coordinate quantization, ZSTD level 15.
  - Tabular Parquet: composite-key sort, ZSTD level 15, 16,384-32,768 rows/RG.
  - Schema hygiene: auto-null whitespace-only and literal 'nan'/'None' strings, drop
    redundant ArcGIS system columns (keeping OBJECTID/FID when sole ID column), and
    drop 100%-null columns with a >50% null-column safety guard (warns instead of dropping).
  - STAC metadata sync: updates collection.json (and item.json if present) file sizes,
    SHA-256 multihash checksums, row counts, table:columns, spatial bbox, and UTC
    temporal extents.
"""

import argparse
import json
import re
import sys
import tempfile
import warnings
from pathlib import Path
from typing import Any

import duckdb
import httpx
import numpy as np
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq
import shapely

sys.path.insert(0, str(Path(__file__).resolve().parent))

from stac_utils import (  # noqa: E402
    arrow_type_to_stac,
    compute_utc_temporal_extent,
    sha256_multihash,
    utc_now_rfc3339,
    write_json_atomic,
)

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CATALOG = ROOT / "catalog"
LIVE_BASE = "https://data.source.coop/isaaccorley/956maps"

DEFAULT_SPATIAL_ROW_GROUP_ROWS = 2_048
DEFAULT_VERTEX_HEAVY_ROW_GROUP_ROWS = 1_024
DEFAULT_TABULAR_ROW_GROUP_ROWS = 16_384
DEFAULT_ZSTD_LEVEL = 15
DEFAULT_GRID_PRECISION = 1e-7
NULL_COL_SAFETY_RATIO = 0.50

# Collections with known upstream all-null data bugs that must not be silently dropped.
PROTECTED_NULL_COLLECTIONS: frozenset[str] = frozenset({
    "cameron-elections-2024-precincts",
    "epa-airnow-monitors",
})

# Case-insensitive ArcGIS system/audit columns safe to drop unconditionally.
ALWAYS_DROP_ARCGIS_COLS: frozenset[str] = frozenset({
    "objectid_1",
    "objectid_2",
    "objectid_3",
    "objectid_4",
    "objectid_5",
    "objectid_12",
    "objectid_1_1",
    "globalid",
    "shape__area",
    "shape__length",
    "shape_area",
    "shape_length",
    "shape_leng",
    "shape_star",
    "shape_stle",
    "shape.starea()",
    "shape.stlength()",
    "created_user",
    "created_date",
    "last_edited_user",
    "last_edited_date",
    "creationdate",
    "creator",
    "editdate",
    "editor",
    "created_us",
    "created_da",
    "last_edite",
    "last_edi_1",
})

ARCGIS_JUNK_REGEXES: tuple[re.Pattern[str], ...] = (
    re.compile(r"^objectid_\d+(_\d+)?$", re.IGNORECASE),
    re.compile(r"^shape[._]+(st)?(area|len|length|star|stle)(\(\))?$", re.IGNORECASE),
)

# ArcGIS surrogate ID columns: dropped ONLY if another ID column exists.
ARCGIS_ID_COLS: frozenset[str] = frozenset({"objectid", "fid"})

# Pattern identifying a real domain ID/key column so OBJECTID/FID can be safely dropped.
DOMAIN_ID_COL_RE = re.compile(
    r"(^id$|_id$|id$|^oid$|^gid$|^pid$|^uid$|geoid|fips|parcel|prop_?id|build_?id|"
    r"site_?id|facility|permit|license|code$|_num$|number$|_no$|^apn$|^pin$|^ori$|"
    r"^api$|^huc\d*$|reachcode|musym|mukey|mupolygonkey|permanent_identifier|"
    r"ria_rte_id|route|assetid|taxid|pwsid|npdes|frsid|epa_id|eia_id|usgs_pr_id)",
    re.IGNORECASE,
)

# Default composite sort keys for known tabular collections.
DEFAULT_TABULAR_SORT_KEYS: dict[str, list[str]] = {
    "fbi-nibrs-cameron-incidents": ["year", "ori", "incident_date"],
    "fbi-nibrs-cameron-arrests": ["year", "ori", "arrest_date"],
    "bts-cameron-border-crossings": ["year", "month", "port_code"],
    "tx-comptroller-cameron-mixed-beverage": [
        "obligation_end_date_yyyymmdd",
        "location_city",
        "tabc_permit_number",
    ],
    "tx-comptroller-cameron-franchise-tax": ["entity_city", "sos_status_code", "entity_name"],
    "tx-comptroller-cameron-sales-tax": [
        "outlet_city",
        "outlet_naics_code",
        "outlet_permit_issue_date",
    ],
    "census-lodes8-cameron-od-2023": ["h_county_fips", "w_county_fips", "h_tract", "w_tract"],
}

NULL_STRING_SENTINELS = pa.array(["", "nan", "none"], type=pa.string())


def download_stream(client: httpx.Client, url: str, dest: Path) -> int:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    total = 0
    with client.stream("GET", url) as resp:
        resp.raise_for_status()
        with tmp.open("wb") as f:
            for chunk in resp.iter_bytes(chunk_size=1 << 20):
                f.write(chunk)
                total += len(chunk)
    tmp.replace(dest)
    return total


def inspect_parquet(path: Path) -> dict[str, Any]:
    pf = pq.ParquetFile(path)
    md = pf.metadata
    kv = {k.decode(): v.decode() for k, v in (md.metadata or {}).items()}
    cols = {md.schema.column(i).path for i in range(md.num_columns)}
    bbox_dtype: str | None = None
    if "bbox" in pf.schema_arrow.names:
        bbox_type = pf.schema_arrow.field("bbox").type
        if pa.types.is_struct(bbox_type):
            child_types = {bbox_type.field(i).name: str(bbox_type.field(i).type) for i in range(bbox_type.num_fields)}
            unique_types = set(child_types.values())
            bbox_dtype = next(iter(unique_types)) if len(unique_types) == 1 else str(child_types)
    return {
        "file_bytes": path.stat().st_size,
        "file_mb": round(path.stat().st_size / 1e6, 2),
        "rows": md.num_rows,
        "num_row_groups": md.num_row_groups,
        "num_columns": len(pf.schema_arrow.names),
        "has_geo_metadata": "geo" in kv,
        "has_bbox": "bbox.xmin" in cols,
        "bbox_dtype": bbox_dtype,
    }


def _is_always_drop_arcgis(col_name: str) -> bool:
    low = col_name.lower()
    if low in ALWAYS_DROP_ARCGIS_COLS:
        return True
    return any(rx.match(col_name) for rx in ARCGIS_JUNK_REGEXES)


def _sanitize_string_array(arr: pa.ChunkedArray) -> tuple[pa.ChunkedArray, int]:
    """Strip whitespace and convert empty/whitespace-only/'nan'/'None' strings to NULL."""
    dtype = arr.type
    if pa.types.is_dictionary(dtype):
        if not (pa.types.is_string(dtype.value_type) or pa.types.is_large_string(dtype.value_type)):
            return arr, 0
        arr = arr.cast(dtype.value_type)
        dtype = arr.type

    if not (pa.types.is_string(dtype) or pa.types.is_large_string(dtype)):
        return arr, 0

    before_nulls = arr.null_count
    trimmed = pc.utf8_trim_whitespace(arr)
    lowered = pc.utf8_lower(trimmed)
    sentinels = NULL_STRING_SENTINELS if pa.types.is_string(dtype) else NULL_STRING_SENTINELS.cast(pa.large_string())
    is_sentinel = pc.is_in(lowered, value_set=sentinels)
    cleaned = pc.if_else(is_sentinel, pa.scalar(None, type=dtype), trimmed)
    after_nulls = cleaned.null_count
    return cleaned, max(0, int(after_nulls - before_nulls))


def sanitize_table_strings(
    table: pa.Table,
    exclude_cols: set[str] | None = None,
) -> tuple[pa.Table, int]:
    """Auto-null whitespace-only and literal 'nan'/'None' strings across all string columns."""
    skip = exclude_cols or set()
    total_nulled = 0
    new_arrays: list[pa.ChunkedArray] = []
    new_fields: list[pa.Field] = []

    for i, field in enumerate(table.schema):
        col = table.column(i)
        if field.name in skip:
            new_arrays.append(col)
            new_fields.append(field)
            continue
        cleaned, nulled = _sanitize_string_array(col)
        total_nulled += nulled
        new_arrays.append(cleaned)
        if cleaned.type != field.type:
            new_fields.append(pa.field(field.name, cleaned.type, nullable=True, metadata=field.metadata))
        else:
            new_fields.append(field)

    new_schema = pa.schema(new_fields, metadata=table.schema.metadata)
    return pa.Table.from_arrays(new_arrays, schema=new_schema), total_nulled


def drop_junk_and_null_columns(
    table: pa.Table,
    *,
    geom_col: str | None = None,
    collection_id: str = "",
    drop_arcgis_junk: bool = True,
    drop_all_null: bool = True,
    force_drop_null_cols: bool = False,
) -> tuple[pa.Table, dict[str, Any]]:
    """Drop redundant ArcGIS system columns and 100%-null columns with a >50% safety guard."""
    protected = {c for c in (geom_col, "bbox") if c}
    dropped_arcgis: list[str] = []
    dropped_null: list[str] = []
    warn_msgs: list[str] = []

    keep_names = list(table.column_names)

    if drop_arcgis_junk:
        always_drop = [c for c in keep_names if c not in protected and _is_always_drop_arcgis(c)]
        remaining = [c for c in keep_names if c not in set(always_drop)]

        # Check surrogate ID columns (OBJECTID, FID): only drop if another ID column exists.
        present_arcgis_ids = [c for c in remaining if c.lower() in ARCGIS_ID_COLS]
        if present_arcgis_ids:
            other_non_null_attrs = [
                c
                for c in remaining
                if c not in protected
                and c.lower() not in ARCGIS_ID_COLS
                and table.column(c).null_count < table.num_rows
            ]
            has_domain_id = any(DOMAIN_ID_COL_RE.search(c) for c in other_non_null_attrs)
            if has_domain_id:
                id_drops = present_arcgis_ids
            elif len(present_arcgis_ids) > 1:
                # Keep one surrogate ID (prefer OBJECTID over FID), drop duplicates.
                present_sorted = sorted(present_arcgis_ids, key=lambda x: (0 if x.lower() == "objectid" else 1, x))
                id_drops = present_sorted[1:]
            else:
                id_drops = []
        else:
            id_drops = []

        dropped_arcgis = always_drop + id_drops
        drop_set = set(dropped_arcgis)
        keep_names = [c for c in keep_names if c not in drop_set]

    if drop_all_null and table.num_rows > 0:
        attr_cols = [c for c in keep_names if c not in protected]
        all_null_cols = [c for c in attr_cols if table.column(c).null_count == table.num_rows]
        if all_null_cols:
            null_ratio = len(all_null_cols) / max(len(attr_cols), 1)
            if collection_id in PROTECTED_NULL_COLLECTIONS and not force_drop_null_cols:
                msg = (
                    f"{collection_id}: skipped dropping {len(all_null_cols)}/{len(attr_cols)} "
                    f"100%-null columns (protected collection allowlist)"
                )
                warnings.warn(msg, UserWarning, stacklevel=2)
                warn_msgs.append(msg)
            elif null_ratio > NULL_COL_SAFETY_RATIO and not force_drop_null_cols:
                msg = (
                    f"{collection_id or 'table'}: {len(all_null_cols)}/{len(attr_cols)} "
                    f"({null_ratio:.1%}) columns are 100% null (>50% safety threshold); "
                    f"refusing to auto-drop null columns to prevent masking an ingest/data bug"
                )
                warnings.warn(msg, UserWarning, stacklevel=2)
                warn_msgs.append(msg)
            else:
                dropped_null = all_null_cols
                null_set = set(dropped_null)
                keep_names = [c for c in keep_names if c not in null_set]

    if len(keep_names) != len(table.column_names):
        table = table.select(keep_names)

    return table, {
        "dropped_arcgis_cols": dropped_arcgis,
        "dropped_null_cols": dropped_null,
        "warnings": warn_msgs,
    }


def build_float32_bbox_array(bounds: np.ndarray) -> pa.StructArray:
    """Build GeoParquet 1.1 outward-rounded float32 bbox struct<xmin, ymin, xmax, ymax>."""
    if len(bounds) == 0:
        empty = pa.array([], type=pa.float32())
        return pa.StructArray.from_arrays([empty, empty, empty, empty], names=["xmin", "ymin", "xmax", "ymax"])

    xmin_f64 = bounds[:, 0].astype(np.float64)
    ymin_f64 = bounds[:, 1].astype(np.float64)
    xmax_f64 = bounds[:, 2].astype(np.float64)
    ymax_f64 = bounds[:, 3].astype(np.float64)

    xmin32 = xmin_f64.astype(np.float32)
    xmin32 = np.where(xmin32.astype(np.float64) > xmin_f64, np.nextafter(xmin32, np.float32(-np.inf)), xmin32)

    ymin32 = ymin_f64.astype(np.float32)
    ymin32 = np.where(ymin32.astype(np.float64) > ymin_f64, np.nextafter(ymin32, np.float32(-np.inf)), ymin32)

    xmax32 = xmax_f64.astype(np.float32)
    xmax32 = np.where(xmax32.astype(np.float64) < xmax_f64, np.nextafter(xmax32, np.float32(np.inf)), xmax32)

    ymax32 = ymax_f64.astype(np.float32)
    ymax32 = np.where(ymax32.astype(np.float64) < ymax_f64, np.nextafter(ymax32, np.float32(np.inf)), ymax32)

    return pa.StructArray.from_arrays(
        [
            pa.array(xmin32, type=pa.float32()),
            pa.array(ymin32, type=pa.float32()),
            pa.array(xmax32, type=pa.float32()),
            pa.array(ymax32, type=pa.float32()),
        ],
        names=["xmin", "ymin", "xmax", "ymax"],
    )


def compute_hilbert_order(bounds: np.ndarray) -> np.ndarray:
    """Compute spatial Hilbert curve row order via DuckDB ST_Hilbert on bbox midpoints."""
    n = len(bounds)
    if n <= 1:
        return np.arange(n, dtype=np.int64)

    cx = (bounds[:, 0] + bounds[:, 2]) * 0.5
    cy = (bounds[:, 1] + bounds[:, 3]) * 0.5
    minx = float(np.nanmin(bounds[:, 0]))
    miny = float(np.nanmin(bounds[:, 1]))
    maxx = float(np.nanmax(bounds[:, 2]))
    maxy = float(np.nanmax(bounds[:, 3]))
    if maxx <= minx:
        maxx = minx + 1e-6
    if maxy <= miny:
        maxy = miny + 1e-6

    con = duckdb.connect(":memory:")
    try:
        try:
            con.execute("LOAD spatial;")
        except Exception:
            con.execute("INSTALL spatial; LOAD spatial;")
        pts = pa.table({
            "idx": pa.array(np.arange(n, dtype=np.int64)),
            "cx": pa.array(cx, type=pa.float64()),
            "cy": pa.array(cy, type=pa.float64()),
        })
        con.register("pts", pts)
        order_tbl = con.execute(
            f"""
            SELECT idx
            FROM pts
            ORDER BY ST_Hilbert(
                cx,
                cy,
                {{'min_x': {minx!r}, 'min_y': {miny!r}, 'max_x': {maxx!r}, 'max_y': {maxy!r}}}::BOX_2D
            ) ASC, idx ASC
            """
        ).fetch_arrow_table()
        return order_tbl.column("idx").to_numpy(zero_copy_only=False)
    finally:
        con.close()


def _is_geographic_crs(geo_col_meta: dict[str, Any]) -> bool:
    crs = geo_col_meta.get("crs")
    if crs is None:
        return True  # GeoParquet default is OGC:CRS84 (lon/lat degrees)
    if isinstance(crs, dict):
        crs_type = str(crs.get("type", "")).lower()
        if "geographic" in crs_type:
            return True
        crs_id = crs.get("id") or {}
        if str(crs_id.get("code", "")) in ("4326", "4269", "CRS84"):
            return True
        if "projected" in crs_type:
            return False
    crs_str = str(crs).upper()
    return "4326" in crs_str or "CRS84" in crs_str or "4269" in crs_str


def _choose_spatial_row_group_rows(
    n_rows: int,
    mean_vertices: float,
    uncompressed_bytes: int,
    explicit_rg_rows: int | None,
) -> int:
    if explicit_rg_rows is not None:
        return max(1, min(explicit_rg_rows, max(n_rows, 1)))
    if n_rows <= 1:
        return 1
    if uncompressed_bytes < 1_000_000 and n_rows <= DEFAULT_SPATIAL_ROW_GROUP_ROWS:
        return n_rows
    if mean_vertices > 100.0:
        return min(DEFAULT_VERTEX_HEAVY_ROW_GROUP_ROWS, n_rows)
    return min(DEFAULT_SPATIAL_ROW_GROUP_ROWS, n_rows)


def infer_tabular_sort_keys(collection_id: str, column_names: list[str]) -> list[str]:
    """Select composite sort keys for a tabular Parquet file."""
    col_set = set(column_names)
    if collection_id in DEFAULT_TABULAR_SORT_KEYS:
        matched = [c for c in DEFAULT_TABULAR_SORT_KEYS[collection_id] if c in col_set]
        if matched:
            return matched

    low_map = {c.lower(): c for c in column_names}
    candidates = [
        ("year", "ori", "incident_date"),
        ("year", "ori", "arrest_date"),
        ("year", "month"),
        ("county", "year"),
        ("county_name", "year"),
        ("year",),
    ]
    for group in candidates:
        matched = [low_map[k] for k in group if k in low_map]
        if len(matched) == len(group):
            return matched
    return []


def repack_spatial_parquet(
    src_pq: Path,
    out_pq: Path,
    *,
    collection_id: str = "",
    row_group_rows: int | None = DEFAULT_SPATIAL_ROW_GROUP_ROWS,
    zstd_level: int = DEFAULT_ZSTD_LEVEL,
    grid_precision: float | None = DEFAULT_GRID_PRECISION,
    simplify_tolerance: float | None = None,
    clip_bbox: tuple[float, float, float, float] | None = None,
    drop_arcgis_junk: bool = True,
    drop_all_null: bool = True,
    force_drop_null_cols: bool = False,
    sanitize_strings: bool = True,
) -> dict[str, Any]:
    """Repack a spatial GeoParquet file into an optimized GeoParquet 1.1 file."""
    table = pq.read_table(src_pq)
    raw_meta = dict(table.schema.metadata or {})
    geo_meta = json.loads(raw_meta.get(b"geo", b"{}").decode("utf-8"))
    geom_col = geo_meta.get("primary_column") or ("geometry" if "geometry" in table.column_names else None)
    if not geom_col or geom_col not in table.column_names:
        raise ValueError(f"{src_pq}: missing GeoParquet geometry column")

    geo_col_meta = dict((geo_meta.get("columns") or {}).get(geom_col) or {})
    is_geo_crs = _is_geographic_crs(geo_col_meta)

    cells_nulled = 0
    if sanitize_strings:
        table, cells_nulled = sanitize_table_strings(table, exclude_cols={geom_col, "bbox"})

    table, hygiene_info = drop_junk_and_null_columns(
        table,
        geom_col=geom_col,
        collection_id=collection_id,
        drop_arcgis_junk=drop_arcgis_junk,
        drop_all_null=drop_all_null,
        force_drop_null_cols=force_drop_null_cols,
    )

    # Decode WKB geometries.
    wkb_list = table.column(geom_col).to_pylist()
    geoms = shapely.from_wkb(wkb_list)

    # Drop null/empty geometries (only if present) and repair invalid ones.
    valid_mask = (~shapely.is_missing(geoms)) & (~shapely.is_empty(geoms))
    dropped_empty_geoms = int((~valid_mask).sum())
    if dropped_empty_geoms:
        keep_idx = np.flatnonzero(valid_mask)
        table = table.take(pa.array(keep_idx, type=pa.int64()))
        geoms = geoms[keep_idx]

    invalid_mask = ~shapely.is_valid(geoms)
    repaired_geoms = int(invalid_mask.sum())
    if repaired_geoms:
        geoms = geoms.copy()
        geoms[invalid_mask] = shapely.make_valid(geoms[invalid_mask])

    clipped_out = 0
    if clip_bbox is not None and len(geoms) > 0:
        clip_box = shapely.box(*clip_bbox)
        intersects_mask = shapely.intersects(geoms, clip_box)
        clipped_out = int((~intersects_mask).sum())
        if clipped_out:
            keep_idx = np.flatnonzero(intersects_mask)
            table = table.take(pa.array(keep_idx, type=pa.int64()))
            geoms = geoms[keep_idx]

    if simplify_tolerance is not None and simplify_tolerance > 0 and len(geoms) > 0:
        geoms = shapely.simplify(geoms, tolerance=simplify_tolerance, preserve_topology=True)

    if grid_precision is not None and grid_precision > 0 and is_geo_crs and len(geoms) > 0:
        geoms = shapely.set_precision(geoms, grid_size=grid_precision, mode="pointwise")
        post_invalid = ~shapely.is_valid(geoms)
        if bool(post_invalid.any()):
            geoms = geoms.copy()
            geoms[post_invalid] = shapely.make_valid(geoms[post_invalid])

    total_verts = int(shapely.get_num_coordinates(geoms).sum()) if len(geoms) > 0 else 0
    mean_verts = total_verts / max(len(geoms), 1)

    bounds = shapely.bounds(geoms) if len(geoms) > 0 else np.empty((0, 4), dtype=np.float64)

    # Hilbert sort via DuckDB ST_Hilbert.
    if len(geoms) > 1:
        order = compute_hilbert_order(bounds)
        table = table.take(pa.array(order, type=pa.int64()))
        geoms = geoms[order]
        bounds = bounds[order]

    # Replace geometry WKB column and outward-rounded float32 bbox struct column.
    wkb_arr = pa.array(shapely.to_wkb(geoms), type=pa.binary())
    bbox_arr = build_float32_bbox_array(bounds)

    out_cols: list[tuple[str, pa.Array | pa.ChunkedArray]] = []
    for name in table.column_names:
        if name == geom_col:
            out_cols.append((geom_col, wkb_arr))
        elif name == "bbox":
            continue
        else:
            out_cols.append((name, table.column(name)))
    out_cols.append(("bbox", bbox_arr))

    out_table = pa.table(dict(out_cols))

    geom_types = sorted({str(t) for t in shapely.get_type_id(geoms)})
    type_names = sorted({g.geom_type for g in geoms if g is not None}) if len(geoms) <= 10_000 else None
    if type_names is None:
        id_to_name = {
            0: "Point",
            1: "LineString",
            2: "LinearRing",
            3: "Polygon",
            4: "MultiPoint",
            5: "MultiLineString",
            6: "MultiPolygon",
            7: "GeometryCollection",
        }
        type_names = sorted({id_to_name.get(int(t), "Geometry") for t in np.unique(shapely.get_type_id(geoms))})
    _ = geom_types

    total_bbox = (
        [
            float(np.nanmin(bounds[:, 0])),
            float(np.nanmin(bounds[:, 1])),
            float(np.nanmax(bounds[:, 2])),
            float(np.nanmax(bounds[:, 3])),
        ]
        if len(bounds) > 0
        else None
    )

    new_col_meta: dict[str, Any] = {
        "encoding": "WKB",
        "geometry_types": type_names,
        "covering": {
            "bbox": {
                "xmin": ["bbox", "xmin"],
                "ymin": ["bbox", "ymin"],
                "xmax": ["bbox", "xmax"],
                "ymax": ["bbox", "ymax"],
            }
        },
    }
    if total_bbox is not None:
        new_col_meta["bbox"] = total_bbox
    if "crs" in geo_col_meta and geo_col_meta["crs"] is not None:
        new_col_meta["crs"] = geo_col_meta["crs"]

    new_geo_meta = {
        "version": "1.1.0",
        "primary_column": geom_col,
        "columns": {geom_col: new_col_meta},
        "creator": {"library": "956maps-repack", "version": "2.0.0"},
    }

    new_meta = {k: v for k, v in raw_meta.items() if k not in (b"geo", b"pandas")}
    new_meta[b"geo"] = json.dumps(new_geo_meta).encode("utf-8")
    out_table = out_table.replace_schema_metadata(new_meta)

    rg_rows = _choose_spatial_row_group_rows(
        n_rows=out_table.num_rows,
        mean_vertices=mean_verts,
        uncompressed_bytes=out_table.nbytes,
        explicit_rg_rows=row_group_rows,
    )

    out_pq.parent.mkdir(parents=True, exist_ok=True)
    tmp_out = out_pq.with_suffix(out_pq.suffix + ".tmp")
    pq.write_table(
        out_table,
        tmp_out,
        compression="zstd",
        compression_level=zstd_level,
        row_group_size=rg_rows,
        write_statistics=True,
    )
    tmp_out.replace(out_pq)

    return {
        "spatial": True,
        "row_group_rows": rg_rows,
        "zstd_level": zstd_level,
        "grid_precision": grid_precision if is_geo_crs else None,
        "simplify_tolerance": simplify_tolerance,
        "cells_nulled": cells_nulled,
        "dropped_empty_geoms": dropped_empty_geoms,
        "repaired_geoms": repaired_geoms,
        "clipped_out": clipped_out,
        "total_vertices": total_verts,
        "mean_vertices": round(mean_verts, 2),
        "total_bbox": [round(v, 6) for v in total_bbox] if total_bbox else None,
        **hygiene_info,
    }


def repack_tabular_parquet(
    src_pq: Path,
    out_pq: Path,
    *,
    collection_id: str = "",
    row_group_rows: int = DEFAULT_TABULAR_ROW_GROUP_ROWS,
    sort_cols: list[str] | None = None,
    zstd_level: int = DEFAULT_ZSTD_LEVEL,
    drop_arcgis_junk: bool = True,
    drop_all_null: bool = True,
    force_drop_null_cols: bool = False,
    sanitize_strings: bool = True,
) -> dict[str, Any]:
    """Repack a tabular Parquet file with composite-key sorting, schema hygiene, and ZSTD-15."""
    table = pq.read_table(src_pq)

    cells_nulled = 0
    if sanitize_strings:
        table, cells_nulled = sanitize_table_strings(table)

    table, hygiene_info = drop_junk_and_null_columns(
        table,
        geom_col=None,
        collection_id=collection_id,
        drop_arcgis_junk=drop_arcgis_junk,
        drop_all_null=drop_all_null,
        force_drop_null_cols=force_drop_null_cols,
    )

    resolved_sort = [c for c in (sort_cols or []) if c in table.column_names]
    if not resolved_sort:
        resolved_sort = infer_tabular_sort_keys(collection_id, table.column_names)

    if resolved_sort and table.num_rows > 1:
        con = duckdb.connect(":memory:")
        try:
            con.execute("SET TimeZone = 'UTC';")
            con.register("src_tbl", table)
            order_clause = ", ".join(f'"{c.replace(chr(34), chr(34) * 2)}" ASC NULLS LAST' for c in resolved_sort)
            table = con.execute(f"SELECT * FROM src_tbl ORDER BY {order_clause}").fetch_arrow_table()
        finally:
            con.close()

    rg_rows = max(1, min(row_group_rows, max(table.num_rows, 1)))
    out_pq.parent.mkdir(parents=True, exist_ok=True)
    tmp_out = out_pq.with_suffix(out_pq.suffix + ".tmp")
    pq.write_table(
        table,
        tmp_out,
        compression="zstd",
        compression_level=zstd_level,
        row_group_size=rg_rows,
        write_statistics=True,
    )
    tmp_out.replace(out_pq)

    return {
        "spatial": False,
        "row_group_rows": rg_rows,
        "sort_cols": resolved_sort,
        "zstd_level": zstd_level,
        "cells_nulled": cells_nulled,
        **hygiene_info,
    }


def _sync_table_columns(
    existing_cols: list[dict[str, Any]],
    parquet_path: Path,
) -> list[dict[str, Any]]:
    """Keep existing descriptions for surviving columns and add any newly created columns."""
    pf = pq.ParquetFile(parquet_path)
    desc_by_name = {c["name"]: c.get("description", "") for c in existing_cols if isinstance(c, dict) and "name" in c}
    synced: list[dict[str, Any]] = []
    for field in pf.schema_arrow:
        name = field.name
        dtype_str = str(field.type)
        if name == "bbox":
            desc = (
                "GeoParquet 1.1 per-feature outward-rounded float32 bounding box struct "
                "(xmin, ymin, xmax, ymax) for row-group pruning."
            )
            stac_type = "struct"
        else:
            desc = desc_by_name.get(name) or f"Source attribute `{name}` ({dtype_str})."
            stac_type = arrow_type_to_stac(dtype_str)
        synced.append({"name": name, "type": stac_type, "description": desc})
    return synced


def sync_stac_metadata(
    coll_dir: Path,
    parquet_path: Path,
    pmtiles_path: Path | None = None,
    *,
    is_spatial: bool,
    allow_historical: bool = False,
) -> dict[str, Any]:
    """Sync collection.json (and item.json if present) sizes, checksums, row counts, and UTC extent."""
    coll_json_path = coll_dir / "collection.json"
    coll = json.loads(coll_json_path.read_text())
    cid = coll.get("id") or coll_dir.name

    pf = pq.ParquetFile(parquet_path)
    row_count = pf.metadata.num_rows
    pq_size = parquet_path.stat().st_size
    pq_checksum = sha256_multihash(parquet_path)

    assets = coll.get("assets") or {}
    if "data" in assets:
        assets["data"]["file:size"] = pq_size
        assets["data"]["file:checksum"] = pq_checksum

    pm_size: int | None = None
    pm_checksum: str | None = None
    if pmtiles_path is not None and pmtiles_path.exists():
        pm_size = pmtiles_path.stat().st_size
        pm_checksum = sha256_multihash(pmtiles_path)
        if "visual" in assets:
            assets["visual"]["file:size"] = pm_size
            assets["visual"]["file:checksum"] = pm_checksum

    coll["table:row_count"] = row_count
    if is_spatial:
        coll["geoparquet:feature_count"] = row_count
    if "table:columns" in coll:
        coll["table:columns"] = _sync_table_columns(coll["table:columns"], parquet_path)

    # Refresh spatial bbox from GeoParquet metadata if geographic CRS.
    if is_spatial:
        kv = {k.decode(): v.decode() for k, v in (pf.metadata.metadata or {}).items()}
        geo_meta = json.loads(kv.get("geo", "{}"))
        pcol = geo_meta.get("primary_column", "geometry")
        col_meta = (geo_meta.get("columns") or {}).get(pcol) or {}
        geo_bbox = col_meta.get("bbox")
        if geo_bbox and len(geo_bbox) == 4 and _is_geographic_crs(col_meta):
            rounded_bbox = [round(float(v), 6) for v in geo_bbox]
            coll.setdefault("extent", {}).setdefault("spatial", {})["bbox"] = [rounded_bbox]

    # Refresh UTC-accurate temporal extent.
    temporal_interval, _ = compute_utc_temporal_extent(
        parquet_path,
        collection_id=cid,
        allow_historical=allow_historical,
    )
    coll.setdefault("extent", {}).setdefault("temporal", {})["interval"] = [temporal_interval]
    coll["updated"] = utc_now_rfc3339()
    write_json_atomic(coll_json_path, coll)

    # Also sync item.json (or any STAC Feature items) if present in collection directory.
    synced_items: list[str] = []
    item_candidates = [coll_dir / "item.json"]
    items_dir = coll_dir / "items"
    if items_dir.is_dir():
        item_candidates.extend(sorted(items_dir.glob("*.json")))

    for item_path in item_candidates:
        if not item_path.is_file():
            continue
        item = json.loads(item_path.read_text())
        if item.get("type") != "Feature":
            continue
        item_assets = item.get("assets") or {}
        for asset in item_assets.values():
            href = str(asset.get("href") or "")
            if Path(href).name == parquet_path.name:
                asset["file:size"] = pq_size
                asset["file:checksum"] = pq_checksum
            elif pmtiles_path is not None and pm_size is not None and Path(href).name == pmtiles_path.name:
                asset["file:size"] = pm_size
                asset["file:checksum"] = pm_checksum
        props = item.setdefault("properties", {})
        if "table:row_count" in props:
            props["table:row_count"] = row_count
        if temporal_interval[0] and temporal_interval[1]:
            if "start_datetime" in props or "end_datetime" in props:
                props["start_datetime"] = temporal_interval[0]
                props["end_datetime"] = temporal_interval[1]
        props["updated"] = coll["updated"]
        write_json_atomic(item_path, item)
        synced_items.append(str(item_path.relative_to(coll_dir)))

    return {
        "row_count": row_count,
        "parquet_size": pq_size,
        "pmtiles_size": pm_size,
        "temporal_interval": temporal_interval,
        "synced_items": synced_items,
    }


def repack_collection(
    catalog_root: Path,
    rel_collection: str,
    row_group_rows: int | None = DEFAULT_SPATIAL_ROW_GROUP_ROWS,
    tabular_row_group_rows: int = DEFAULT_TABULAR_ROW_GROUP_ROWS,
    sort_cols: list[str] | None = None,
    pull_live: bool = False,
    zstd_level: int = DEFAULT_ZSTD_LEVEL,
    grid_precision: float | None = DEFAULT_GRID_PRECISION,
    simplify_tolerance: float | None = None,
    clip_bbox: tuple[float, float, float, float] | None = None,
    drop_arcgis_junk: bool = True,
    drop_all_null: bool = True,
    force_drop_null_cols: bool = False,
    sanitize_strings: bool = True,
    allow_historical: bool = False,
    quiet: bool = False,
) -> dict[str, Any]:
    rel_dir = rel_collection.strip("/")
    coll_dir = catalog_root / rel_dir
    coll_json_path = coll_dir / "collection.json"
    cid = coll_dir.name

    with tempfile.TemporaryDirectory(prefix=f"repack956_{cid}_") as tmp_str:
        tmp_dir = Path(tmp_str)
        if pull_live:
            coll_dir.mkdir(parents=True, exist_ok=True)
            with httpx.Client(timeout=120.0, follow_redirects=True) as client:
                resp = client.get(f"{LIVE_BASE}/{rel_dir}/collection.json")
                resp.raise_for_status()
                coll = resp.json()
                write_json_atomic(coll_json_path, coll)
                data_href = (coll.get("assets") or {}).get("data", {}).get("href") or f"./{cid}.parquet"
                data_name = Path(data_href).name
                src_pq = tmp_dir / data_name
                download_stream(client, f"{LIVE_BASE}/{rel_dir}/{data_name}", src_pq)
        else:
            if not coll_json_path.exists():
                raise SystemExit(f"Missing collection.json: {coll_json_path}")
            coll = json.loads(coll_json_path.read_text())
            data_href = (coll.get("assets") or {}).get("data", {}).get("href") or f"./{cid}.parquet"
            data_name = Path(data_href).name
            src_pq = tmp_dir / f"{cid}.orig.parquet"
            local_pq = coll_dir / data_name
            if not local_pq.exists():
                raise SystemExit(f"Missing local Parquet: {local_pq} (pass --pull-live to fetch from Source Coop)")
            src_pq.write_bytes(local_pq.read_bytes())

        before = inspect_parquet(src_pq)
        out_pq = coll_dir / data_name
        is_spatial = before["has_geo_metadata"]

        if is_spatial:
            details = repack_spatial_parquet(
                src_pq,
                out_pq,
                collection_id=cid,
                row_group_rows=row_group_rows,
                zstd_level=zstd_level,
                grid_precision=grid_precision,
                simplify_tolerance=simplify_tolerance,
                clip_bbox=clip_bbox,
                drop_arcgis_junk=drop_arcgis_junk,
                drop_all_null=drop_all_null,
                force_drop_null_cols=force_drop_null_cols,
                sanitize_strings=sanitize_strings,
            )
        else:
            details = repack_tabular_parquet(
                src_pq,
                out_pq,
                collection_id=cid,
                row_group_rows=tabular_row_group_rows,
                sort_cols=sort_cols,
                zstd_level=zstd_level,
                drop_arcgis_junk=drop_arcgis_junk,
                drop_all_null=drop_all_null,
                force_drop_null_cols=force_drop_null_cols,
                sanitize_strings=sanitize_strings,
            )

        after = inspect_parquet(out_pq)
        expected_rows = before["rows"] - details.get("dropped_empty_geoms", 0) - details.get("clipped_out", 0)
        if after["rows"] != expected_rows:
            raise RuntimeError(
                f"Row parity failed for {rel_dir}: expected={expected_rows} after={after['rows']}"
            )
        if is_spatial and (not after["has_geo_metadata"] or not after["has_bbox"] or after["bbox_dtype"] != "float"):
            raise RuntimeError(
                f"GeoParquet 1.1 float32 bbox validation failed on {rel_dir}: {after}"
            )

        stac_sync = sync_stac_metadata(
            coll_dir,
            out_pq,
            is_spatial=is_spatial,
            allow_historical=allow_historical,
        )

    result = {
        "path": rel_dir,
        "spatial": is_spatial,
        "before": before,
        "after": after,
        "details": details,
        "stac_sync": stac_sync,
    }
    if not quiet:
        print(json.dumps(result, indent=2))
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Repack 956maps GeoParquet/Parquet collections.")
    parser.add_argument(
        "--collections",
        required=True,
        help="Comma-separated '<subcatalog>/<collection_id>' paths to repack.",
    )
    parser.add_argument("--catalog-root", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument(
        "--row-group-rows",
        type=int,
        default=DEFAULT_SPATIAL_ROW_GROUP_ROWS,
        help=f"Target rows per spatial row group (default: {DEFAULT_SPATIAL_ROW_GROUP_ROWS}).",
    )
    parser.add_argument(
        "--tabular-row-group-rows",
        type=int,
        default=DEFAULT_TABULAR_ROW_GROUP_ROWS,
        help=f"Target rows per tabular row group (default: {DEFAULT_TABULAR_ROW_GROUP_ROWS}).",
    )
    parser.add_argument(
        "--zstd-level",
        type=int,
        default=DEFAULT_ZSTD_LEVEL,
        help=f"ZSTD compression level (default: {DEFAULT_ZSTD_LEVEL}).",
    )
    parser.add_argument(
        "--grid-precision",
        type=float,
        default=DEFAULT_GRID_PRECISION,
        help="Coordinate precision grid in degrees for geographic CRS (0 to disable; default: 1e-7).",
    )
    parser.add_argument(
        "--simplify-tolerance",
        type=float,
        default=None,
        help="Optional Douglas-Peucker simplification tolerance in CRS units.",
    )
    parser.add_argument(
        "--sort-cols",
        type=str,
        default="",
        help="Comma-separated sort columns for tabular (non-spatial) Parquet files.",
    )
    parser.add_argument("--no-drop-junk", action="store_true", help="Do not drop ArcGIS system columns.")
    parser.add_argument("--no-drop-nulls", action="store_true", help="Do not drop 100%-null columns.")
    parser.add_argument(
        "--force-drop-null-cols",
        action="store_true",
        help="Override the >50% all-null safety guard and drop all 100%-null columns.",
    )
    parser.add_argument("--no-sanitize-strings", action="store_true", help="Skip whitespace/'nan'/'None' nulling.")
    parser.add_argument(
        "--pull-live",
        action="store_true",
        help="Fetch current Parquet and collection.json from Source Cooperative before repacking.",
    )
    parser.add_argument("--manifest", type=Path, default=None, help="Optional JSON manifest output path.")
    args = parser.parse_args(argv)

    rel_paths = [s.strip().strip("/") for s in args.collections.split(",") if s.strip()]
    sort_cols = [s.strip() for s in args.sort_cols.split(",") if s.strip()] or None
    grid = args.grid_precision if args.grid_precision and args.grid_precision > 0 else None

    results = [
        repack_collection(
            catalog_root=args.catalog_root,
            rel_collection=rp,
            row_group_rows=args.row_group_rows,
            tabular_row_group_rows=args.tabular_row_group_rows,
            sort_cols=sort_cols,
            pull_live=args.pull_live,
            zstd_level=args.zstd_level,
            grid_precision=grid,
            simplify_tolerance=args.simplify_tolerance,
            drop_arcgis_junk=not args.no_drop_junk,
            drop_all_null=not args.no_drop_nulls,
            force_drop_null_cols=args.force_drop_null_cols,
            sanitize_strings=not args.no_sanitize_strings,
        )
        for rp in rel_paths
    ]
    if args.manifest:
        args.manifest.parent.mkdir(parents=True, exist_ok=True)
        args.manifest.write_text(
            json.dumps(
                {
                    "source_base": LIVE_BASE,
                    "total_repacked": len(results),
                    "collections": [r["path"] for r in results],
                    "details": results,
                },
                indent=2,
            )
            + "\n"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

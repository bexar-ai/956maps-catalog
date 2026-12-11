#!/usr/bin/env python3
"""Bulk catalog optimizer for 956maps-catalog (GeoParquet 1.1, Tabular Parquet, PMTiles, STAC).

Applies empirically validated optimizations across catalog collections:
  - Spatial GeoParquet 1.1: ST_Hilbert sort, row_group_rows=2048 (1024 for vertex-heavy
    polygons), outward-rounded float32 bbox struct, 1e-7 deg coordinate quantization,
    ZSTD level 15, ArcGIS junk & 100%-null column hygiene (with >50% safety guard),
    whitespace/'nan'/'None' string nulling.
  - Tabular Parquet: composite-key sort, ZSTD level 15, 16,384-row groups.
  - Oversized PMTiles (>2 MB): rebuilt via tippecanoe with --coalesce-densest-as-needed,
    maxzoom capped at z14, vertex-gated --no-tile-size-limit (<=5,000 features AND
    <=200,000 total vertices), and curated display/tooltip -y attribute whitelists
    (always unioned with any MapLibre style-referenced fields).
  - STAC sync: refreshes collection.json (and item.json if present) file sizes,
    SHA-256 multihash checksums, row counts, table:columns, spatial bbox, and UTC
    temporal extents (never rewriting neutral Source Cooperative READMEs).

Example:
    uv run --python 3.13 tools/optimize_catalog.py --dry-run
    uv run --python 3.13 tools/optimize_catalog.py --priority p0
    uv run --python 3.13 tools/optimize_catalog.py --catalog-root catalog/
"""

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

import geopandas as gpd
import pandas as pd
import shapely
from pmtiles.reader import MmapSource
from pmtiles.reader import Reader as PMTilesReader

sys.path.insert(0, str(Path(__file__).resolve().parent))

from repack_parquet import (  # noqa: E402
    DEFAULT_GRID_PRECISION,
    DEFAULT_SPATIAL_ROW_GROUP_ROWS,
    DEFAULT_TABULAR_ROW_GROUP_ROWS,
    DEFAULT_ZSTD_LEVEL,
    inspect_parquet,
    repack_spatial_parquet,
    repack_tabular_parquet,
    sync_stac_metadata,
)
from stac_utils import CAMERON_BBOX, full_extent_zoom  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CATALOG = ROOT / "catalog"
DEFAULT_PMTILES_THRESHOLD_MB = 2.0
VERTEX_GATE_MAX_FEATURES = 5_000
VERTEX_GATE_MAX_VERTICES = 200_000
MAX_AUTO_PMTILES_FIELDS = 10

# Per-collection Parquet optimization profiles from empirical audit benchmarks.
SPATIAL_PROFILES: dict[str, dict[str, Any]] = {
    "cob-ebfe-flood-risk": {
        "priority": "p0",
        "row_group_rows": 1_024,
        "simplify_tolerance": 4.5e-6,
        "grid_precision": 1e-6,
        "clip_bbox": tuple(CAMERON_BBOX),
    },
    "noaa-laguna-madre-seagrass": {
        "priority": "p0",
        "row_group_rows": 1_024,
        "simplify_tolerance": 4.5e-6,
        "grid_precision": 1e-6,
    },
    "usfws-nwi-wetlands": {
        "priority": "p0",
        "row_group_rows": 2_048,
        "simplify_tolerance": 4.5e-6,
        "grid_precision": 1e-6,
    },
    "cameron-cad-parcels-2026": {"priority": "p0", "row_group_rows": 2_048},
    "cameron-address-points": {"priority": "p0", "row_group_rows": 2_048},
    "usa-structures-buildings": {"priority": "p0", "row_group_rows": 2_048},
    "tpwd-conservation-areas": {"priority": "p0", "row_group_rows": 1_024, "grid_precision": 1e-6},
    "cob-building-footprints": {"priority": "p1", "row_group_rows": 2_048},
    "txdot-cameron-roadway-inventory": {"priority": "p1", "row_group_rows": 2_048},
    "bpub-lead-service-lines": {"priority": "p1", "row_group_rows": 2_048},
    "census-tiger-cameron-blocks": {"priority": "p1", "row_group_rows": 2_048},
    "harlingen-zoning": {"priority": "p1", "row_group_rows": 2_048},
    "la-feria-zoning": {"priority": "p1", "row_group_rows": 2_048},
    "cob-resacas": {
        "priority": "p1",
        "row_group_rows": 1_024,
        "simplify_tolerance": 4.5e-6,
        "grid_precision": 1e-6,
    },
    "cob-building-permits": {"priority": "p1", "row_group_rows": 2_048},
    "cob-road-centerlines": {"priority": "p1", "row_group_rows": 2_048},
    "harlingen-flum": {"priority": "p1", "row_group_rows": 2_048},
    "usda-ssurgo-soils": {"priority": "p1", "row_group_rows": 2_048, "grid_precision": 1e-6},
    "fema-nfhl-flood-zones": {"priority": "p1", "row_group_rows": 1_024, "grid_precision": 1e-6},
    "nhdplus-flowlines": {"priority": "p2", "row_group_rows": 2_048, "grid_precision": 1e-6},
    "nhdplus-waterbodies": {"priority": "p2", "row_group_rows": 2_048, "grid_precision": 1e-6},
    "usgs-geologic-atlas": {"priority": "p2", "row_group_rows": 2_048, "grid_precision": 1e-6},
    "cameron-streets-911": {"priority": "p2", "row_group_rows": 2_048},
    "cob-sidewalks": {"priority": "p2", "row_group_rows": 2_048},
    "harlingen-hwws-water-mains": {"priority": "p2", "row_group_rows": 2_048},
}

# Curated PMTiles display/tooltip -y whitelists and zoom caps for oversized vector tile archives.
CURATED_PMTILES_PROFILES: dict[str, dict[str, Any]] = {
    "cameron-cad-parcels-2026": {
        "priority": "p0",
        "max_zoom": 14,
        "keep_fields": [
            "prop_id",
            "geo_id",
            "situsdispl",
            "market",
            "appraised",
            "acres",
            "yrbuilt",
            "statecd",
            "class",
        ],
    },
    "cob-ebfe-flood-risk": {
        "priority": "p0",
        "max_zoom": 14,
        "keep_fields": ["fld_zone", "zone_subty", "sfha_tf", "static_bfe", "depth", "est_risk"],
    },
    "usa-structures-buildings": {
        "priority": "p0",
        "max_zoom": 14,
        "keep_fields": ["BUILD_ID", "OCC_CLS", "PRIM_OCC", "SQFEET", "PROP_ADDR"],
    },
    "cameron-address-points": {
        "priority": "p0",
        "max_zoom": 14,
        "keep_fields": ["address", "City_Post_", "zipcode", "community", "Struc_type", "Subdivisio"],
    },
    "noaa-laguna-madre-seagrass": {
        "priority": "p0",
        "max_zoom": 14,
        "keep_fields": ["bioticClass", "bioticCommunity", "cover", "acres"],
    },
    "usfws-nwi-wetlands": {
        "priority": "p0",
        "max_zoom": 13,
        "keep_fields": ["ATTRIBUTE", "WETLAND_TYPE", "ACRES"],
    },
    "tpwd-conservation-areas": {
        "priority": "p0",
        "max_zoom": 12,
        "simplification": 4,
        "keep_fields": ["Veg_ID", "Descriptive_Landcover", "Habitat_Name", "COA_Category", "Acres"],
    },
    "cob-building-footprints": {
        "priority": "p1",
        "max_zoom": 14,
        "keep_fields": ["name", "type", "status", "source", "t_e_meters", "area"],
    },
    "txdot-cameron-roadway-inventory": {
        "priority": "p1",
        "max_zoom": 14,
        "keep_fields": ["RIA_RTE_ID", "HWY", "HSYS", "F_SYSTEM", "NUM_LANES", "SPD_MAX", "ADT_CUR", "ADT_YEAR"],
    },
    "census-tiger-cameron-blocks": {
        "priority": "p1",
        "max_zoom": 14,
        "keep_fields": ["GEOID", "NAME", "TRACT", "BLKGRP", "POP100", "HU100"],
    },
    "census-acs5-cameron-2024": {
        "priority": "p1",
        "max_zoom": 14,
        "keep_fields": [
            "GEOID",
            "NAME",
            "B01001_001E",
            "B19013_001E",
            "B25077_001E",
            "B17020_calc_pctChildPovE",
        ],
    },
    "epa-ejscreen-v232": {
        "priority": "p1",
        "max_zoom": 14,
        "keep_fields": [
            "ID",
            "CNTY_NAME",
            "ACSTOTPOP",
            "DEMOGIDX_2",
            "PEOPCOLORPCT",
            "LOWINCPCT",
            "P_PM25",
            "P_OZONE",
            "P_D2_PM25",
            "P_D2_OZONE",
        ],
    },
    "epa-ejscreen-cameron-2023": {
        "priority": "p1",
        "max_zoom": 14,
        "keep_fields": [
            "ID",
            "CNTY_NAME",
            "ACSTOTPOP",
            "DEMOGIDX_2",
            "PEOPCOLORPCT",
            "LOWINCPCT",
            "P_PM25",
            "P_OZONE",
            "P_D2_PM25",
            "P_D2_OZONE",
        ],
    },
    "epa-walkability-cameron": {
        "priority": "p1",
        "max_zoom": 14,
        "keep_fields": ["GEOID20", "GEOID10", "NatWalkInd", "TotPop", "HH", "CBSA_Name"],
    },
    "hud-chas-cameron": {
        "priority": "p1",
        "max_zoom": 14,
        "keep_fields": ["GEOID", "NAME", "COUNTY", "T2_EST1", "T8_EST68", "T8_EST69"],
    },
    "bpub-lead-service-lines": {
        "priority": "p1",
        "max_zoom": 13,
        "keep_fields": ["address", "utilmaterial", "utilstatus", "everlead", "utilverified", "utildiameter"],
    },
    "harlingen-flum": {
        "priority": "p1",
        "max_zoom": 13,
        "keep_fields": ["GEO_ID", "situsDispl", "FLU", "FLU_Desc", "EXLU_Desc", "calcAcres"],
    },
    "harlingen-zoning": {
        "priority": "p1",
        "max_zoom": 13,
        "keep_fields": ["Zone", "SUP", "Rezone"],
    },
    "la-feria-zoning": {
        "priority": "p1",
        "max_zoom": 13,
        "keep_fields": ["ZONE", "DISTRICT", "PROP_ID", "GEO_ID", "situsDispl", "acres"],
    },
    "cob-building-permits": {
        "priority": "p1",
        "max_zoom": 13,
        "keep_fields": ["PermitNumber", "PermitCategory", "PermitType", "Address", "PermitStatus", "JobValue", "IssuedDate"],
    },
    "cob-road-centerlines": {
        "priority": "p1",
        "max_zoom": 14,
        "keep_fields": ["NAME", "UNIQUE_NM", "DIR", "SUFFIX", "LEFT_LOW", "RIGHT_HIGH", "STATUS"],
    },
    "cameron-streets-911": {
        "priority": "p2",
        "max_zoom": 12,
        "keep_fields": ["Street", "SURFACE", "LCITY", "RCITY", "COMMUNITY"],
    },
    "cob-sidewalks": {
        "priority": "p2",
        "max_zoom": 13,
        "keep_fields": ["ASSETID", "STREET", "CONDITION", "DISTRICT"],
    },
    "harlingen-hwws-water-mains": {
        "priority": "p2",
        "max_zoom": 14,
        "keep_fields": ["MATERIAL", "DIAMETER"],
    },
    "nhdplus-flowlines": {
        "priority": "p2",
        "max_zoom": 13,
        "keep_fields": ["permanent_identifier", "gnis_name", "reachcode", "ftype", "lengthkm"],
    },
    "usda-ssurgo-soils": {
        "priority": "p1",
        "max_zoom": 13,
        "keep_fields": ["musym", "muname", "hydgrpdcd", "drclassdcd", "farmlndcl", "muacres"],
    },
}

# Priority mapping for tabular collections from audit_opus_perf_partition.json.
TABULAR_PRIORITIES: dict[str, str] = {
    "fbi-nibrs-cameron-incidents": "p1",
    "tx-comptroller-cameron-mixed-beverage": "p1",
    "tx-comptroller-cameron-franchise-tax": "p2",
    "fbi-nibrs-cameron-arrests": "p2",
    "census-lodes8-cameron-od-2023": "p2",
    "tx-comptroller-cameron-sales-tax": "p2",
    "bts-cameron-border-crossings": "p2",
}

TOOLTIP_PRIORITY_RE = re.compile(
    r"(^id$|_id$|geoid|fips|name|title|label|address|situs|street|road|hwy|route|"
    r"class|zone|zoning|cat|category|type|status|desc|value|market|apprais|"
    r"acres|area|pop|count|year|yrbuilt|city|county|district|material|cond|risk|depth)",
    re.IGNORECASE,
)

HEAVY_TEXT_EXCLUDE_RE = re.compile(
    r"(legal\d*|url|hyperlink|google_lin|acaurl|docpath|comment|notes|remarks|uuid|globalid|usng)",
    re.IGNORECASE,
)


def extract_style_fields(coll_dir: Path) -> list[str]:
    """Collect all property names referenced by MapLibre ['get', ...] / ['has', ...] expressions."""
    styles_dir = coll_dir / "styles"
    if not styles_dir.is_dir():
        return []

    found: set[str] = set()

    def _walk(obj: Any) -> None:
        if isinstance(obj, list):
            if len(obj) >= 2 and obj[0] in ("get", "has") and isinstance(obj[1], str):
                found.add(obj[1])
            for item in obj:
                _walk(item)
        elif isinstance(obj, dict):
            for val in obj.values():
                _walk(val)

    for style_file in sorted(styles_dir.glob("*.json")):
        try:
            _walk(json.loads(style_file.read_text()))
        except Exception:
            continue
    return sorted(found)


def select_pmtiles_fields(
    collection_id: str,
    available_cols: list[str],
    style_fields: list[str],
    curated_fields: list[str] | None = None,
) -> list[str] | None:
    """Choose -y display/tooltip attribute whitelist, always preserving style-referenced fields.

    Returns None to keep all remaining post-hygiene columns when the table is already narrow
    and has no curated whitelist.
    """
    avail_set = set(available_cols)
    avail_lower = {c.lower(): c for c in available_cols}
    must_keep = [c for c in style_fields if c in avail_set]

    if curated_fields:
        resolved: list[str] = []
        seen: set[str] = set()
        for f in [*must_keep, *curated_fields]:
            actual = f if f in avail_set else avail_lower.get(f.lower())
            if actual and actual not in seen:
                resolved.append(actual)
                seen.add(actual)
        if resolved:
            return resolved

    if len(available_cols) <= 16:
        return None

    # Auto-curate display/tooltip whitelist for wide tables (>16 columns).
    selected: list[str] = list(must_keep)
    seen = set(selected)
    for col in available_cols:
        if col in seen or HEAVY_TEXT_EXCLUDE_RE.search(col):
            continue
        if TOOLTIP_PRIORITY_RE.search(col):
            selected.append(col)
            seen.add(col)
            if len(selected) >= MAX_AUTO_PMTILES_FIELDS:
                break

    if not selected:
        for col in available_cols:
            if not HEAVY_TEXT_EXCLUDE_RE.search(col):
                selected.append(col)
                if len(selected) >= min(6, len(available_cols)):
                    break

    return selected or None


def inspect_pmtiles_max_tile_bytes(pmtiles_path: Path) -> dict[str, Any]:
    """Read PMTiles header metadata and basic zoom range."""
    with pmtiles_path.open("rb") as f:
        reader = PMTilesReader(MmapSource(f))
        hdr = reader.header()
        meta = reader.metadata()
    layers = [lyr["id"] for lyr in (meta.get("vector_layers") or [])]
    return {
        "file_bytes": pmtiles_path.stat().st_size,
        "file_mb": round(pmtiles_path.stat().st_size / 1e6, 2),
        "min_zoom": hdr.get("min_zoom"),
        "max_zoom": hdr.get("max_zoom"),
        "layers": layers,
    }


def rebuild_pmtiles(
    parquet_path: Path,
    out_pmtiles: Path,
    *,
    collection_id: str,
    coll_dir: Path,
    keep_fields: list[str] | None = None,
    max_zoom: int = 14,
    simplification: int | None = None,
) -> dict[str, Any]:
    """Rebuild a PMTiles archive from an optimized GeoParquet file with smart tippecanoe flags."""
    gdf = gpd.read_parquet(parquet_path)
    if "bbox" in gdf.columns:
        gdf = gdf.drop(columns=["bbox"])
    if gdf.crs is not None and gdf.crs.to_epsg() != 4326:
        gdf = gdf.to_crs("EPSG:4326")

    attr_cols = [c for c in gdf.columns if c != "geometry"]
    style_fields = extract_style_fields(coll_dir)
    selected_fields = select_pmtiles_fields(
        collection_id=collection_id,
        available_cols=attr_cols,
        style_fields=style_fields,
        curated_fields=keep_fields,
    )

    if selected_fields is not None:
        gdf = gdf[[*selected_fields, "geometry"]].copy()

    # Convert timestamp/date columns to ISO strings for GeoJSONSeq export.
    for col in gdf.columns:
        if col == "geometry":
            continue
        if pd.api.types.is_datetime64_any_dtype(gdf[col]):
            gdf[col] = gdf[col].map(lambda v: None if pd.isna(v) else v.isoformat())

    geoms = gdf.geometry.to_numpy()
    n_feats = len(gdf)
    total_vertices = int(shapely.get_num_coordinates(geoms).sum()) if n_feats > 0 else 0

    minx, miny, maxx, maxy = [float(v) for v in gdf.total_bounds]
    bbox_wgs84 = [minx, miny, maxx, maxy]
    ext_z = full_extent_zoom(bbox_wgs84)
    min_z = max(0, min(ext_z - 1, 9))
    capped_max_z = max(min_z, min(max_zoom, 14))

    with tempfile.TemporaryDirectory(prefix=f"pmopt_{collection_id}_") as tmp_str:
        tmp_dir = Path(tmp_str)
        geojsonseq = tmp_dir / f"{collection_id}.geojsonseq"
        tmp_pmtiles = tmp_dir / f"{collection_id}.pmtiles"
        gdf.to_file(geojsonseq, driver="GeoJSONSeq")

        cmd = [
            "tippecanoe",
            "-o",
            str(tmp_pmtiles),
            "-l",
            collection_id,
            "-Z",
            str(min_z),
            "-z",
            str(capped_max_z),
            "--read-parallel",
            "--force",
            "--quiet",
        ]

        if selected_fields:
            for field in selected_fields:
                cmd.extend(["-y", field])

        if simplification is not None and simplification > 0:
            cmd.extend([f"--simplification={simplification}"])

        # Vertex-gated --no-tile-size-limit: prevents giant dissolved MultiPolygons from
        # blowing past MapLibre's 500 KB tile budget (e.g., tpwd-conservation-areas).
        if n_feats <= VERTEX_GATE_MAX_FEATURES and total_vertices <= VERTEX_GATE_MAX_VERTICES:
            cmd.extend(["--no-feature-limit", "--no-tile-size-limit", "--no-tiny-polygon-reduction"])
        else:
            cmd.extend(["--coalesce-densest-as-needed", "--extend-zooms-if-still-dropping"])

        cmd.append(str(geojsonseq))

        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode != 0:
            raise RuntimeError(f"tippecanoe failed for {collection_id} ({proc.returncode}): {proc.stderr}")

        out_pmtiles.parent.mkdir(parents=True, exist_ok=True)
        staged = out_pmtiles.with_suffix(".pmtiles.tmp")
        staged.write_bytes(tmp_pmtiles.read_bytes())
        staged.replace(out_pmtiles)

    info = inspect_pmtiles_max_tile_bytes(out_pmtiles)
    info["kept_fields"] = selected_fields or attr_cols
    info["total_vertices"] = total_vertices
    info["vertex_gated_unlimited"] = n_feats <= VERTEX_GATE_MAX_FEATURES and total_vertices <= VERTEX_GATE_MAX_VERTICES
    return info


def load_audit_priorities(audit_plan_path: Path | None) -> dict[str, str]:
    """Load optional collection priority overrides from audit_opus_perf_partition.json."""
    priorities: dict[str, str] = {}
    for cid, cfg in SPATIAL_PROFILES.items():
        if "priority" in cfg:
            priorities[cid] = cfg["priority"]
    for cid, cfg in CURATED_PMTILES_PROFILES.items():
        if "priority" in cfg and cid not in priorities:
            priorities[cid] = cfg["priority"]
    for cid, prio in TABULAR_PRIORITIES.items():
        priorities.setdefault(cid, prio)

    if audit_plan_path and audit_plan_path.exists():
        entries = json.loads(audit_plan_path.read_text())
        for entry in entries:
            cid = entry.get("collection_id")
            prio = entry.get("priority")
            if cid and prio and not str(cid).startswith("_"):
                priorities[cid] = str(prio).lower()
    return priorities


def discover_collections(catalog_root: Path) -> list[tuple[str, Path]]:
    """Return sorted list of ('<subcatalog>/<collection_id>', coll_dir) pairs with Parquet assets."""
    out: list[tuple[str, Path]] = []
    for coll_json in sorted(catalog_root.glob("*/*/collection.json")):
        coll_dir = coll_json.parent
        rel = f"{coll_dir.parent.name}/{coll_dir.name}"
        coll = json.loads(coll_json.read_text())
        data_href = (coll.get("assets") or {}).get("data", {}).get("href") or ""
        if data_href.lower().endswith(".parquet") and (coll_dir / Path(data_href).name).exists():
            out.append((rel, coll_dir))
    return out


def optimize_one_collection(
    catalog_root: Path,
    rel_collection: str,
    *,
    pmtiles_threshold_mb: float = DEFAULT_PMTILES_THRESHOLD_MB,
    rebuild_all_pmtiles: bool = False,
    skip_parquet: bool = False,
    skip_pmtiles: bool = False,
    lossless: bool = False,
    force_drop_null_cols: bool = False,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Optimize Parquet + optional PMTiles + STAC metadata for one catalog collection."""
    coll_dir = catalog_root / rel_collection
    cid = coll_dir.name
    coll_json_path = coll_dir / "collection.json"
    coll = json.loads(coll_json_path.read_text())
    assets = coll.get("assets") or {}

    data_href = (assets.get("data") or {}).get("href") or f"./{cid}.parquet"
    parquet_path = coll_dir / Path(data_href).name
    visual_href = (assets.get("visual") or {}).get("href")
    pmtiles_path = (coll_dir / Path(visual_href).name) if (visual_href and visual_href.endswith(".pmtiles")) else None
    if pmtiles_path is not None and not pmtiles_path.exists():
        pmtiles_path = None

    pq_before = inspect_parquet(parquet_path)
    is_spatial = pq_before["has_geo_metadata"]
    pm_before = (
        {"file_bytes": pmtiles_path.stat().st_size, "file_mb": round(pmtiles_path.stat().st_size / 1e6, 2)}
        if pmtiles_path is not None
        else None
    )

    spatial_cfg = SPATIAL_PROFILES.get(cid, {})
    pm_cfg = CURATED_PMTILES_PROFILES.get(cid, {})

    should_rebuild_pm = (
        not skip_pmtiles
        and is_spatial
        and pmtiles_path is not None
        and (
            rebuild_all_pmtiles
            or (pm_before is not None and pm_before["file_mb"] > pmtiles_threshold_mb)
            or cid in CURATED_PMTILES_PROFILES
        )
    )

    plan_summary = {
        "collection": rel_collection,
        "spatial": is_spatial,
        "parquet_before_mb": pq_before["file_mb"],
        "pmtiles_before_mb": pm_before["file_mb"] if pm_before else 0.0,
        "will_repack_parquet": not skip_parquet,
        "will_rebuild_pmtiles": should_rebuild_pm,
        "row_group_rows": (
            spatial_cfg.get("row_group_rows")
            if is_spatial
            else DEFAULT_TABULAR_ROW_GROUP_ROWS
        ),
        "simplify_tolerance": None if lossless else spatial_cfg.get("simplify_tolerance"),
        "grid_precision": (
            DEFAULT_GRID_PRECISION
            if lossless
            else spatial_cfg.get("grid_precision", DEFAULT_GRID_PRECISION)
        ),
        "pmtiles_max_zoom": pm_cfg.get("max_zoom", 14) if should_rebuild_pm else None,
        "pmtiles_keep_fields": pm_cfg.get("keep_fields") if should_rebuild_pm else None,
    }
    if dry_run:
        return {"dry_run": True, **plan_summary}

    pq_details: dict[str, Any] | None = None
    if not skip_parquet:
        with tempfile.TemporaryDirectory(prefix=f"optpq_{cid}_") as tmp_str:
            src_copy = Path(tmp_str) / parquet_path.name
            src_copy.write_bytes(parquet_path.read_bytes())
            if is_spatial:
                pq_details = repack_spatial_parquet(
                    src_copy,
                    parquet_path,
                    collection_id=cid,
                    row_group_rows=spatial_cfg.get("row_group_rows", DEFAULT_SPATIAL_ROW_GROUP_ROWS)
                    if cid in SPATIAL_PROFILES
                    else None,
                    zstd_level=DEFAULT_ZSTD_LEVEL,
                    grid_precision=(
                        DEFAULT_GRID_PRECISION
                        if lossless
                        else spatial_cfg.get("grid_precision", DEFAULT_GRID_PRECISION)
                    ),
                    simplify_tolerance=None if lossless else spatial_cfg.get("simplify_tolerance"),
                    clip_bbox=None if lossless else spatial_cfg.get("clip_bbox"),
                    force_drop_null_cols=force_drop_null_cols,
                )
            else:
                pq_details = repack_tabular_parquet(
                    src_copy,
                    parquet_path,
                    collection_id=cid,
                    row_group_rows=DEFAULT_TABULAR_ROW_GROUP_ROWS,
                    zstd_level=DEFAULT_ZSTD_LEVEL,
                    force_drop_null_cols=force_drop_null_cols,
                )

    pm_after: dict[str, Any] | None = None
    if should_rebuild_pm and pmtiles_path is not None:
        pm_after = rebuild_pmtiles(
            parquet_path,
            pmtiles_path,
            collection_id=cid,
            coll_dir=coll_dir,
            keep_fields=pm_cfg.get("keep_fields"),
            max_zoom=int(pm_cfg.get("max_zoom", 14)),
            simplification=pm_cfg.get("simplification"),
        )

    stac_sync = sync_stac_metadata(
        coll_dir,
        parquet_path,
        pmtiles_path=pmtiles_path if pm_after is not None else None,
        is_spatial=is_spatial,
    )

    pq_after = inspect_parquet(parquet_path)
    pq_saved_bytes = pq_before["file_bytes"] - pq_after["file_bytes"]
    pm_saved_bytes = (
        (pm_before["file_bytes"] - pm_after["file_bytes"])
        if (pm_before is not None and pm_after is not None)
        else 0
    )

    return {
        "collection": rel_collection,
        "spatial": is_spatial,
        "parquet_before": pq_before,
        "parquet_after": pq_after,
        "parquet_saved_mb": round(pq_saved_bytes / 1e6, 2),
        "parquet_details": pq_details,
        "pmtiles_before": pm_before,
        "pmtiles_after": pm_after,
        "pmtiles_saved_mb": round(pm_saved_bytes / 1e6, 2),
        "total_saved_mb": round((pq_saved_bytes + pm_saved_bytes) / 1e6, 2),
        "stac_sync": stac_sync,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Bulk optimize 956maps-catalog GeoParquet 1.1, tabular Parquet, PMTiles, and STAC metadata."
    )
    parser.add_argument("--catalog-root", type=Path, default=DEFAULT_CATALOG, help="Path to catalog/ directory.")
    parser.add_argument(
        "--collections",
        type=str,
        default="",
        help="Optional comma-separated '<subcatalog>/<collection_id>' or '<collection_id>' filter.",
    )
    parser.add_argument(
        "--priority",
        choices=("p0", "p1", "p2", "all"),
        default="all",
        help="Filter by audit priority tier (default: all).",
    )
    parser.add_argument(
        "--audit-plan",
        type=Path,
        default=None,
        help="Optional path to audit_opus_perf_partition.json for priority overrides.",
    )
    parser.add_argument(
        "--pmtiles-threshold-mb",
        type=float,
        default=DEFAULT_PMTILES_THRESHOLD_MB,
        help=f"Rebuild PMTiles larger than this MB threshold (default: {DEFAULT_PMTILES_THRESHOLD_MB}).",
    )
    parser.add_argument("--rebuild-all-pmtiles", action="store_true", help="Rebuild all spatial PMTiles regardless of size.")
    parser.add_argument("--skip-parquet", action="store_true", help="Skip Parquet repacking.")
    parser.add_argument("--skip-pmtiles", action="store_true", help="Skip PMTiles rebuilding.")
    parser.add_argument(
        "--lossless",
        action="store_true",
        help="Disable 0.5m DP polygon simplification on oversampled layers (keep 1e-7 deg lossless quantization only).",
    )
    parser.add_argument(
        "--force-drop-null-cols",
        action="store_true",
        help="Override >50%% all-null column safety guard.",
    )
    parser.add_argument("--dry-run", action="store_true", help="Print optimization plan without modifying any files.")
    parser.add_argument("--report", type=Path, default=None, help="Optional path to write JSON execution report.")
    args = parser.parse_args(argv)

    priorities = load_audit_priorities(args.audit_plan)
    all_collections = discover_collections(args.catalog_root)

    filter_tokens = {s.strip().strip("/") for s in args.collections.split(",") if s.strip()}
    selected: list[tuple[str, Path]] = []
    for rel, coll_dir in all_collections:
        cid = coll_dir.name
        if filter_tokens and rel not in filter_tokens and cid not in filter_tokens:
            continue
        if args.priority != "all":
            if priorities.get(cid, "p2") != args.priority:
                continue
        selected.append((rel, coll_dir))

    if not selected:
        print("No matching collections found.", file=sys.stderr)
        return 1

    print(
        f"Optimizing {len(selected)} collection(s) under {args.catalog_root} "
        f"(priority={args.priority}, lossless={args.lossless}, dry_run={args.dry_run})",
        flush=True,
    )

    results: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []

    for idx, (rel, _) in enumerate(selected, start=1):
        try:
            res = optimize_one_collection(
                args.catalog_root,
                rel,
                pmtiles_threshold_mb=args.pmtiles_threshold_mb,
                rebuild_all_pmtiles=args.rebuild_all_pmtiles,
                skip_parquet=args.skip_parquet,
                skip_pmtiles=args.skip_pmtiles,
                lossless=args.lossless,
                force_drop_null_cols=args.force_drop_null_cols,
                dry_run=args.dry_run,
            )
            results.append(res)
            if args.dry_run:
                print(
                    f"[{idx}/{len(selected)}] PLAN {rel}: "
                    f"pq={res['parquet_before_mb']:.2f}MB pm={res['pmtiles_before_mb']:.2f}MB "
                    f"rebuild_pm={res['will_rebuild_pmtiles']}",
                    flush=True,
                )
            else:
                print(
                    f"[{idx}/{len(selected)}] OK {rel}: "
                    f"pq {res['parquet_before']['file_mb']:.2f}->{res['parquet_after']['file_mb']:.2f}MB "
                    f"(saved {res['parquet_saved_mb']:+.2f}MB), "
                    f"pm saved {res['pmtiles_saved_mb']:+.2f}MB",
                    flush=True,
                )
        except Exception as exc:
            errors.append({"collection": rel, "error": str(exc)})
            print(f"[{idx}/{len(selected)}] ERROR {rel}: {exc}", file=sys.stderr, flush=True)

    summary: dict[str, Any] = {
        "catalog_root": str(args.catalog_root),
        "total_targeted": len(selected),
        "succeeded": len(results),
        "failed": len(errors),
        "dry_run": args.dry_run,
        "errors": errors,
        "results": results,
    }
    if not args.dry_run:
        total_pq_saved = round(sum(r["parquet_saved_mb"] for r in results), 2)
        total_pm_saved = round(sum(r["pmtiles_saved_mb"] for r in results), 2)
        summary["total_parquet_saved_mb"] = total_pq_saved
        summary["total_pmtiles_saved_mb"] = total_pm_saved
        summary["total_saved_mb"] = round(total_pq_saved + total_pm_saved, 2)
        print(
            f"\nSummary: {len(results)}/{len(selected)} succeeded, {len(errors)} failed | "
            f"Parquet saved {total_pq_saved:+.2f} MB, PMTiles saved {total_pm_saved:+.2f} MB, "
            f"Total saved {summary['total_saved_mb']:+.2f} MB",
            flush=True,
        )

    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(summary, indent=2) + "\n")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())

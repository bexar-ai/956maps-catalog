"""STAC v0.3.0 builders, style/thumbnail helpers, catalog link sync, and DuckDB profiler for 956maps."""

import fcntl
import hashlib
import json
import math
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import duckdb
import geopandas as gpd
import matplotlib
import matplotlib.pyplot as plt
import pyarrow.parquet as pq

matplotlib.use("Agg")

SCHEMA_PORTOLAN_V030 = "https://schemas.portolan-sdi.org/portolan/v0.3.0/schema.json"
SCHEMA_TABLE = "https://stac-extensions.github.io/table/v1.2.0/schema.json"
SCHEMA_FILE = "https://stac-extensions.github.io/file/v2.1.0/schema.json"
SCHEMA_PROJECTION = "https://stac-extensions.github.io/projection/v2.0.0/schema.json"
SCHEMA_WEB_MAP_LINKS = "https://stac-extensions.github.io/web-map-links/v1.3.0/schema.json"

CAMERON_FIPS = "48061"
CAMERON_BBOX = [-97.92, 25.82, -97.10, 26.44]
CAMERON_CENTER = [-97.50, 26.14]
CAMERON_DEFAULT_TERMS_URL = "https://www.cameroncountytx.gov/"

DEFAULT_TARGET: dict[str, str] = {
    "id": "956maps",
    "public_base": "https://data.source.coop/isaaccorley/956maps",
    "hosting_url": "https://source.coop/isaaccorley/956maps",
    "browser_url": "https://956maps.com/",
    "vcs_url": "https://github.com/isaaccorley/956maps-catalog",
    "issues_url": "https://github.com/isaaccorley/956maps-catalog/issues",
}

DEFAULT_SUBCATALOGS: dict[str, dict[str, str]] = {
    "parcels-and-property": {
        "title": "Parcels & Property",
        "description": "Appraisal parcels, zoning districts, subdivisions, plats, building footprints, and land use layers for Cameron County, Texas (Brownsville, Harlingen, San Benito, South Padre Island, and unincorporated areas).",
    },
    "infrastructure-and-utilities": {
        "title": "Infrastructure & Utilities",
        "description": "Water and wastewater service areas, drainage districts, stormwater networks, electric transmission, broadband availability, municipal parks, and public utilities across Cameron County.",
    },
    "environment-and-water": {
        "title": "Environment & Water",
        "description": "FEMA floodplains, coastal barrier resources, Laguna Madre wetlands, resacas, Rio Grande hydrology, hurricane storm surge zones, USDA soils, wildlife refuges, and conservation lands in Cameron County.",
    },
    "starbase-and-energy": {
        "title": "Starbase & Energy",
        "description": "Starbase / Boca Chica launch complex corridors, FAA airspace and temporary flight restriction zones, Port of Brownsville LNG and energy terminals, wind farms, pipelines, and industrial energy facilities.",
    },
    "transportation-and-borders": {
        "title": "Transportation & Borders",
        "description": "Roadways, TxDOT bridges and traffic counts, international bridges and ports of entry, rail corridors, airports, Port of Brownsville navigation channels, transit routes, and bicycle/pedestrian networks.",
    },
    "safety-and-emergency": {
        "title": "Safety & Emergency",
        "description": "Emergency service districts, fire stations, law enforcement jurisdictions, hurricane evacuation routes, shelters, hospitals, EMS facilities, and public safety incident archives in Cameron County.",
    },
    "economy-and-housing": {
        "title": "Economy & Housing",
        "description": "Census demographic and housing profiles, Opportunity Zones, Tax Increment Reinvestment Zones (TIRZ), colonias, HUD affordable housing, employment, trade, and commercial activity indicators.",
    },
    "civic-and-boundaries": {
        "title": "Civic & Boundaries",
        "description": "County and municipal boundaries, ETJ limits, commissioner and justice-of-the-peace precincts, school districts, voting precincts, ZIP codes, libraries, and civic institutions across Cameron County.",
    },
    "imagery-and-elevation": {
        "title": "Imagery & Elevation",
        "description": "Cloud-Optimized GeoTIFF (COG) bare-earth LiDAR digital elevation models, coastal topobathy elevation, NAIP aerial orthophotography, and satellite land-cover rasters for Cameron County.",
    },
}

# Distinct coastal South Texas / Rio Grande Valley civic palette per subcatalog.
SUBCATALOG_COLORS: dict[str, tuple[str, str]] = {
    "parcels-and-property": ("#B84A27", "#7A2F17"),
    "infrastructure-and-utilities": ("#2F6F4E", "#1C4532"),
    "environment-and-water": ("#0E7490", "#164E63"),
    "starbase-and-energy": ("#D97706", "#92400E"),
    "transportation-and-borders": ("#2C5282", "#1A365D"),
    "safety-and-emergency": ("#9B2C2C", "#63171B"),
    "economy-and-housing": ("#553C9A", "#322659"),
    "civic-and-boundaries": ("#1B5E63", "#0E3C40"),
    "imagery-and-elevation": ("#65A30D", "#3F6212"),
}

SUBCATALOG_PALETTES: dict[str, list[str]] = {
    "parcels-and-property": ["#B84A27", "#C8643B", "#9A3412", "#D97706", "#A44A3F"],
    "infrastructure-and-utilities": ["#2F6F4E", "#388E3C", "#0F766E", "#4D7C0F", "#15803D"],
    "environment-and-water": ["#0E7490", "#0891B2", "#0F766E", "#155E75", "#0284C7"],
    "starbase-and-energy": ["#D97706", "#EA580C", "#B45309", "#C2410C", "#B7791F"],
    "transportation-and-borders": ["#2C5282", "#3182CE", "#2B6CB0", "#1E40AF", "#0369A1"],
    "safety-and-emergency": ["#9B2C2C", "#C53030", "#B91C1C", "#DC2626", "#7F1D1D"],
    "economy-and-housing": ["#553C9A", "#6B46C1", "#4C51BF", "#7C3AED", "#4338CA"],
    "civic-and-boundaries": ["#1B5E63", "#2A7B82", "#0F4C5C", "#3D8B8E", "#19647E"],
    "imagery-and-elevation": ["#65A30D", "#4D7C0F", "#15803D", "#166534", "#3F6212"],
}


def utc_now_rfc3339() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def write_json_atomic(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + f".tmp.{os.getpid()}")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    tmp.replace(path)


def sha256_multihash(path: Path) -> str:
    """Return STAC file:checksum multihash (0x12=sha2-256, 0x20=32 bytes)."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "1220" + h.hexdigest()


def browser_url_for(rel_json_path: str, target_cfg: dict[str, str]) -> str:
    base = target_cfg["browser_url"].rstrip("/")
    rel = rel_json_path.lstrip("./")
    if not rel or rel == "catalog.json":
        return f"{base}/"
    return f"{base}/#/{rel}"


def build_navigation_links(rel_json_path: str, target_cfg: dict[str, str]) -> list[dict[str, str]]:
    return [
        {
            "rel": "alternate",
            "href": browser_url_for(rel_json_path, target_cfg),
            "type": "text/html",
            "title": "Open in 956maps data browser",
        },
        {
            "rel": "vcs",
            "href": target_cfg["vcs_url"],
            "type": "text/html",
            "title": "Source repository",
        },
        {
            "rel": "issues",
            "href": target_cfg["issues_url"],
            "type": "text/html",
            "title": "Issue tracker",
        },
        {
            "rel": "about",
            "href": target_cfg["hosting_url"],
            "type": "text/html",
            "title": "Source Cooperative hosting page",
        },
    ]


def full_extent_zoom(bbox: list[float], width: int = 1024, height: int = 768) -> int:
    west, south, east, north = bbox[0], bbox[1], bbox[2], bbox[3]
    span_x = max(east - west, 1e-6) / 360.0

    def merc(lat: float) -> float:
        lat = max(min(lat, 85.0511), -85.0511)
        return (1.0 - math.log(math.tan(math.radians(lat)) + 1.0 / math.cos(math.radians(lat))) / math.pi) / 2.0

    span_y = max(abs(merc(south) - merc(north)), 1e-6)
    fits = [width / (512.0 * span_x), height / (512.0 * span_y)]
    return max(0, min(14, math.floor(math.log2(min(fits)))))


def pick_collection_color(subcatalog: str, coll_id: str) -> tuple[str, str]:
    palette = SUBCATALOG_PALETTES.get(subcatalog, ["#1B5E63"])
    idx = int(hashlib.md5(coll_id.encode("utf-8")).hexdigest()[:8], 16) % len(palette)
    fill = palette[idx]
    _, stroke = SUBCATALOG_COLORS.get(subcatalog, ("#1B5E63", "#0E3C40"))
    return fill, stroke


def build_default_style(
    coll_id: str,
    title: str,
    subcatalog: str,
    geom_type: str,
    source_layer: str,
) -> dict[str, Any]:
    fill_color, stroke_color = pick_collection_color(subcatalog, coll_id)
    g = (geom_type or "").lower()
    layers: list[dict[str, Any]] = []
    if "polygon" in g:
        layers.append({
            "id": f"{coll_id}-fill",
            "type": "fill",
            "source": "data",
            "source-layer": source_layer,
            "paint": {
                "fill-color": fill_color,
                "fill-opacity": 0.45,
            },
        })
        layers.append({
            "id": f"{coll_id}-outline",
            "type": "line",
            "source": "data",
            "source-layer": source_layer,
            "paint": {
                "line-color": stroke_color,
                "line-width": 1.2,
                "line-opacity": 0.9,
            },
        })
    elif "line" in g:
        layers.append({
            "id": f"{coll_id}-line",
            "type": "line",
            "source": "data",
            "source-layer": source_layer,
            "paint": {
                "line-color": fill_color,
                "line-width": ["interpolate", ["linear"], ["zoom"], 9, 1.0, 14, 2.5],
                "line-opacity": 0.85,
            },
        })
    else:
        layers.append({
            "id": f"{coll_id}-circle",
            "type": "circle",
            "source": "data",
            "source-layer": source_layer,
            "paint": {
                "circle-color": fill_color,
                "circle-radius": ["interpolate", ["linear"], ["zoom"], 9, 2.5, 14, 5.5],
                "circle-stroke-color": "#FFFFFF",
                "circle-stroke-width": 0.8,
                "circle-opacity": 0.85,
            },
        })

    return {
        "version": 8,
        "name": f"{title} — Default",
        "sources": {
            "data": {
                "type": "vector",
                "url": f"pmtiles://../{coll_id}.pmtiles",
            }
        },
        "layers": layers,
    }


def render_baseline_thumbnail(
    gdf_wgs84: gpd.GeoDataFrame,
    out_path: Path,
    fill_color: str,
    stroke_color: str,
) -> None:
    """Render a 3:2 landscape JPEG thumbnail (900x600) in Web Mercator."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    sample = gdf_wgs84
    if len(sample) > 50_000:
        sample = sample.sample(n=50_000, random_state=42)
    gdf_3857 = sample.to_crs("EPSG:3857")
    minx, miny, maxx, maxy = gdf_3857.total_bounds
    dx = max(maxx - minx, 500.0)
    dy = max(maxy - miny, 500.0)
    cx = (minx + maxx) / 2.0
    cy = (miny + maxy) / 2.0

    target_aspect = 1.5
    if dx / dy > target_aspect:
        half_w = dx * 0.54
        half_h = half_w / target_aspect
    else:
        half_h = dy * 0.54
        half_w = half_h * target_aspect

    fig, ax = plt.subplots(figsize=(6.0, 4.0), dpi=150)
    fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
    ax.set_facecolor("#F6F4EF")
    ax.set_xlim(cx - half_w, cx + half_w)
    ax.set_ylim(cy - half_h, cy + half_h)

    gtypes = set(gdf_3857.geometry.geom_type.dropna().unique())
    if any("Polygon" in t for t in gtypes):
        gdf_3857.plot(
            ax=ax,
            facecolor=fill_color,
            edgecolor=stroke_color,
            alpha=0.55,
            linewidth=0.7,
            zorder=3,
        )
    elif any("Line" in t for t in gtypes):
        gdf_3857.plot(ax=ax, color=fill_color, linewidth=1.1, alpha=0.85, zorder=3)
    else:
        gdf_3857.plot(
            ax=ax,
            color=fill_color,
            edgecolor="#FFFFFF",
            linewidth=0.3,
            markersize=10 if len(gdf_3857) < 2000 else 3,
            alpha=0.85,
            zorder=3,
        )

    try:
        import contextily as ctx

        ctx.add_basemap(
            ax,
            source="https://services.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}",
            alpha=0.75,
            attribution="",
            zorder=1,
        )
    except Exception:
        pass

    ax.set_axis_off()
    fig.savefig(out_path, format="jpeg", dpi=150, pil_kwargs={"quality": 85})
    plt.close(fig)


def arrow_type_to_stac(dtype_str: str) -> str:
    s = dtype_str.lower()
    if "int" in s:
        return "integer"
    if "float" in s or "double" in s or "decimal" in s:
        return "double"
    if "bool" in s:
        return "boolean"
    if "timestamp" in s or "date" in s:
        return "datetime"
    if "binary" in s or "wkb" in s:
        return "byte_array"
    return "string"


def _json_safe(val: Any) -> Any:
    if val is None or isinstance(val, (bool, int, float, str)):
        if isinstance(val, float) and (math.isnan(val) or math.isinf(val)):
            return None
        return val
    return str(val)


MIN_VALID_STAC_YEAR = 1950
MAX_VALID_STAC_YEAR = 2100
HISTORICAL_COLLECTION_KEYWORDS: tuple[str, ...] = (
    "historic",
    "historical",
    "archive",
    "nrhp",
    "landmark",
    "cemetery",
    "cemeteries",
    "census-19",
)


def is_historical_collection(collection_id: str | None) -> bool:
    """Return True when a collection slug represents an intentionally historical dataset."""
    if not collection_id:
        return False
    slug = collection_id.lower()
    return any(kw in slug for kw in HISTORICAL_COLLECTION_KEYWORDS)


def _utc_timestamp_sql(quoted_col: str, col_type: str) -> str:
    """Return a DuckDB SQL expression yielding a UTC wall-clock TIMESTAMP independent of local TZ."""
    ctype_upper = col_type.upper()
    if "TIME ZONE" in ctype_upper or "TIMESTAMPTZ" in ctype_upper:
        return f"timezone('UTC', {quoted_col})"
    return f"{quoted_col}::TIMESTAMP"


def compute_utc_temporal_extent(
    parquet_path: Path,
    *,
    collection_id: str | None = None,
    min_valid_year: int | None = MIN_VALID_STAC_YEAR,
    max_valid_year: int | None = MAX_VALID_STAC_YEAR,
    allow_historical: bool = False,
) -> tuple[list[str | None], dict[str, dict[str, str]]]:
    """Compute UTC-accurate STAC temporal extent from all DATE/TIMESTAMP columns in a Parquet file.

    Explicitly sets DuckDB TimeZone='UTC' and converts TIMESTAMPTZ via timezone('UTC', col)
    so ISO-8601 '...Z' values never shift backward under non-UTC host timezones. Filters out
    bogus placeholder dates (< 1950-01-01 such as 1899-12-30 OLE zero-dates or 1900-01-01
    sentinels) unless allow_historical=True or collection_id is intentionally historical.
    """
    con = duckdb.connect(":memory:")
    try:
        con.execute("SET TimeZone = 'UTC';")
        p_sql = str(parquet_path).replace("'", "''")
        desc_rows = con.execute(f"DESCRIBE SELECT * FROM read_parquet('{p_sql}')").fetchall()

        skip_min_filter = allow_historical or is_historical_collection(collection_id) or min_valid_year is None
        col_ranges: dict[str, dict[str, str]] = {}

        for col_name, col_type, *_ in desc_rows:
            ctype_upper = col_type.upper()
            if not any(tt in ctype_upper for tt in ("DATE", "TIMESTAMP")):
                continue
            qcol = '"' + col_name.replace('"', '""') + '"'
            ts_expr = _utc_timestamp_sql(qcol, col_type)
            predicates = [f"{qcol} IS NOT NULL"]
            if not skip_min_filter and min_valid_year is not None:
                predicates.append(f"{ts_expr} >= TIMESTAMP '{min_valid_year:04d}-01-01 00:00:00'")
            if max_valid_year is not None:
                predicates.append(f"{ts_expr} <= TIMESTAMP '{max_valid_year:04d}-12-31 23:59:59'")
            where_sql = " AND ".join(predicates)
            t_row = con.execute(
                f"""
                SELECT min({ts_expr}), max({ts_expr})
                FROM read_parquet('{p_sql}')
                WHERE {where_sql}
                """
            ).fetchone()
            if t_row and t_row[0] is not None and t_row[1] is not None:
                col_ranges[col_name] = {
                    "min": t_row[0].strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "max": t_row[1].strftime("%Y-%m-%dT%H:%M:%SZ"),
                }

        if col_ranges:
            t_min = min(r["min"] for r in col_ranges.values())
            t_max = max(r["max"] for r in col_ranges.values())
            return [t_min, t_max], col_ranges
        return [None, None], col_ranges
    finally:
        con.close()


def profile_parquet(
    parquet_path: Path,
    collection_id: str,
    subcatalog: str,
    is_spatial: bool,
    bbox_wgs84: list[float],
    crs_str: str | None,
    out_profile_path: Path,
    dropped_null_geoms: int = 0,
    allow_historical: bool = False,
    min_valid_year: int | None = MIN_VALID_STAC_YEAR,
) -> dict[str, Any]:
    """Profile Parquet columns with DuckDB (explicitly in UTC) and write structured profile JSON."""
    con = duckdb.connect()
    con.execute("SET TimeZone = 'UTC';")
    if is_spatial:
        try:
            con.execute("LOAD spatial;")
        except Exception:
            con.execute("INSTALL spatial; LOAD spatial;")

    p_sql = str(parquet_path).replace("'", "''")
    row_count = int(con.execute(f"SELECT count(*) FROM read_parquet('{p_sql}')").fetchone()[0])
    desc_rows = con.execute(f"DESCRIBE SELECT * FROM read_parquet('{p_sql}')").fetchall()

    skip_min_filter = allow_historical or is_historical_collection(collection_id) or min_valid_year is None
    columns_profile: list[dict[str, Any]] = []
    numeric_types = (
        "TINYINT",
        "SMALLINT",
        "INTEGER",
        "BIGINT",
        "HUGEINT",
        "UTINYINT",
        "USMALLINT",
        "UINTEGER",
        "UBIGINT",
        "FLOAT",
        "DOUBLE",
        "DECIMAL",
    )

    for col_name, col_type, *_ in desc_rows:
        qcol = '"' + col_name.replace('"', '""') + '"'
        ctype_upper = col_type.upper()
        if col_name in ("geometry", "bbox") or "GEOMETRY" in ctype_upper or "STRUCT" in ctype_upper:
            null_cnt = int(
                con.execute(
                    f"SELECT count(*) FILTER (WHERE {qcol} IS NULL) FROM read_parquet('{p_sql}')"
                ).fetchone()[0]
            )
            columns_profile.append({
                "name": col_name,
                "dtype": col_type,
                "null_count": null_cnt,
                "null_pct": round((null_cnt / row_count * 100.0), 2) if row_count else 0.0,
                "distinct_count": None,
                "top_20_values": [],
            })
            continue

        stats_row = con.execute(
            f"""
            SELECT
                count(*) FILTER (WHERE {qcol} IS NULL) AS null_cnt,
                approx_count_distinct({qcol}) AS approx_dist
            FROM read_parquet('{p_sql}')
            """
        ).fetchone()
        null_cnt = int(stats_row[0])
        distinct_cnt = int(stats_row[1])
        if row_count <= 200_000:
            distinct_cnt = int(
                con.execute(
                    f"SELECT count(DISTINCT {qcol}) FROM read_parquet('{p_sql}')"
                ).fetchone()[0]
            )

        top_rows = con.execute(
            f"""
            SELECT CAST({qcol} AS VARCHAR) AS val, count(*) AS cnt
            FROM read_parquet('{p_sql}')
            WHERE {qcol} IS NOT NULL
            GROUP BY 1
            ORDER BY 2 DESC, 1 ASC
            LIMIT 20
            """
        ).fetchall()
        top_20 = [{"value": _json_safe(r[0]), "count": int(r[1])} for r in top_rows]

        entry: dict[str, Any] = {
            "name": col_name,
            "dtype": col_type,
            "null_count": null_cnt,
            "null_pct": round((null_cnt / row_count * 100.0), 2) if row_count else 0.0,
            "distinct_count": distinct_cnt,
            "top_20_values": top_20,
        }

        if any(ctype_upper.startswith(nt) for nt in numeric_types):
            q_row = con.execute(
                f"""
                SELECT
                    min({qcol})::DOUBLE,
                    quantile_cont({qcol}, 0.25)::DOUBLE,
                    quantile_cont({qcol}, 0.50)::DOUBLE,
                    quantile_cont({qcol}, 0.75)::DOUBLE,
                    max({qcol})::DOUBLE
                FROM read_parquet('{p_sql}')
                WHERE {qcol} IS NOT NULL
                """
            ).fetchone()
            entry["numeric_stats"] = {
                "min": _json_safe(q_row[0]),
                "p25": _json_safe(q_row[1]),
                "median": _json_safe(q_row[2]),
                "p75": _json_safe(q_row[3]),
                "max": _json_safe(q_row[4]),
            }

        if any(tt in ctype_upper for tt in ("DATE", "TIMESTAMP")):
            ts_expr = _utc_timestamp_sql(qcol, col_type)
            predicates = [f"{qcol} IS NOT NULL"]
            if not skip_min_filter and min_valid_year is not None:
                predicates.append(f"{ts_expr} >= TIMESTAMP '{min_valid_year:04d}-01-01 00:00:00'")
            predicates.append(f"{ts_expr} <= TIMESTAMP '{MAX_VALID_STAC_YEAR:04d}-12-31 23:59:59'")
            where_sql = " AND ".join(predicates)
            t_row = con.execute(
                f"""
                SELECT min({ts_expr}), max({ts_expr})
                FROM read_parquet('{p_sql}')
                WHERE {where_sql}
                """
            ).fetchone()
            if t_row and t_row[0] is not None and t_row[1] is not None:
                entry["temporal_range"] = {
                    "min": t_row[0].strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "max": t_row[1].strftime("%Y-%m-%dT%H:%M:%SZ"),
                }

        columns_profile.append(entry)

    t_mins = [c["temporal_range"]["min"] for c in columns_profile if "temporal_range" in c]
    t_maxs = [c["temporal_range"]["max"] for c in columns_profile if "temporal_range" in c]
    temporal_interval = [min(t_mins), max(t_maxs)] if t_mins and t_maxs else [None, None]

    pf = pq.ParquetFile(parquet_path)
    profile = {
        "collection_id": collection_id,
        "subcatalog": subcatalog,
        "parquet_path": str(parquet_path),
        "file_size_bytes": parquet_path.stat().st_size,
        "row_count": row_count,
        "num_row_groups": pf.metadata.num_row_groups,
        "max_row_group_rows": max(
            (pf.metadata.row_group(i).num_rows for i in range(pf.metadata.num_row_groups)),
            default=0,
        ),
        "is_spatial": is_spatial,
        "crs": crs_str,
        "bbox_wgs84": bbox_wgs84,
        "temporal_interval": temporal_interval,
        "dropped_null_or_empty_geoms": dropped_null_geoms,
        "columns": columns_profile,
    }
    con.close()
    write_json_atomic(out_profile_path, profile)
    return profile


def sync_catalog_links(catalog_root: Path, plan: dict[str, Any] | None = None) -> None:
    """Safely synchronize subcatalog and root catalog.json child links + neutral READMEs."""
    lock_path = catalog_root / ".sync.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("w") as lock_f:
        fcntl.flock(lock_f.fileno(), fcntl.LOCK_EX)
        try:
            _sync_catalog_links_unlocked(catalog_root, plan)
        finally:
            fcntl.flock(lock_f.fileno(), fcntl.LOCK_UN)
    try:
        lock_path.unlink(missing_ok=True)
    except OSError:
        pass


def _sync_catalog_links_unlocked(catalog_root: Path, plan: dict[str, Any] | None) -> None:
    target_cfg = dict(DEFAULT_TARGET)
    if plan and isinstance(plan.get("target"), dict):
        target_cfg.update(plan["target"])
    subcats_meta = dict(DEFAULT_SUBCATALOGS)
    if plan and isinstance(plan.get("subcatalogs"), dict):
        for k, v in plan["subcatalogs"].items():
            subcats_meta.setdefault(k, v)

    root_children: list[dict[str, str]] = []
    newest_updated: str | None = None

    for sub_id, meta in subcats_meta.items():
        sub_dir = catalog_root / sub_id
        if not sub_dir.is_dir():
            continue

        coll_links: list[dict[str, str]] = []
        sub_newest: str | None = None
        for coll_json_path in sorted(sub_dir.glob("*/collection.json")):
            coll = json.loads(coll_json_path.read_text())
            cid = coll_json_path.parent.name
            coll_links.append({
                "rel": "child",
                "href": f"./{cid}/collection.json",
                "type": "application/json",
                "title": coll.get("title") or cid,
            })
            u = coll.get("updated")
            if u and (sub_newest is None or u > sub_newest):
                sub_newest = u

        if not coll_links:
            continue

        if sub_newest and (newest_updated is None or sub_newest > newest_updated):
            newest_updated = sub_newest

        sub_cat: dict[str, Any] = {
            "type": "Catalog",
            "stac_version": "1.1.0",
            "stac_extensions": [SCHEMA_PORTOLAN_V030],
            "id": sub_id,
            "title": meta["title"],
            "description": (
                f"{meta['description']} Browse collections in the "
                f"[956maps data browser]({browser_url_for(f'{sub_id}/catalog.json', target_cfg)}) "
                f"or consult [AGENTS.md](AGENTS.md) for DuckDB recipes and join keys."
            ),
            "links": [
                {"rel": "root", "href": "../catalog.json", "type": "application/json"},
                {"rel": "parent", "href": "../catalog.json", "type": "application/json"},
                {
                    "rel": "describedby",
                    "href": "./README.md",
                    "type": "text/markdown",
                    "title": f"{meta['title']} README",
                },
                {
                    "rel": "agents",
                    "href": "./AGENTS.md",
                    "type": "text/markdown",
                    "title": f"{meta['title']} agent guide",
                },
                *build_navigation_links(f"{sub_id}/catalog.json", target_cfg),
                *coll_links,
            ],
        }
        if sub_newest:
            sub_cat["updated"] = sub_newest
        write_json_atomic(sub_dir / "catalog.json", sub_cat)

        rows_md = []
        for cl in coll_links:
            cid = Path(cl["href"]).parent.name
            b_url = browser_url_for(f"{sub_id}/{cid}/collection.json", target_cfg)
            rows_md.append(f"| [{cl['title']}]({b_url}) | `{cid}` | [README]({cid}/README.md) · [AGENTS]({cid}/AGENTS.md) |")
        sub_readme = (
            f"# {meta['title']}\n\n"
            f"**[Open in data browser]({browser_url_for(f'{sub_id}/catalog.json', target_cfg)}) · "
            f"[Hosting repository]({target_cfg['hosting_url']})**\n\n"
            f"> For automated query recipes and CRS notes, see [AGENTS.md](AGENTS.md).\n\n"
            f"{meta['description']}\n\n"
            f"## Collections\n\n"
            f"| Collection | ID | Documentation |\n"
            f"| --- | --- | --- |\n"
            + "\n".join(rows_md)
            + "\n\n"
            "## License & Provenance\n\n"
            "Mirrored from public Cameron County, municipal, Texas state, and federal open data portals. "
            "See each collection's `collection.json` and `README.md` for its exact license and `rel: via` source link.\n"
        )
        (sub_dir / "README.md").write_text(sub_readme)

        agents_path = sub_dir / "AGENTS.md"
        if not agents_path.exists():
            sub_agents = (
                f"# AGENTS.md — {meta['title']}\n\n"
                f"Subcatalog under [956maps](../AGENTS.md) (`{target_cfg['public_base']}/{sub_id}/catalog.json`).\n\n"
                f"## Collections\n\n"
                + "\n".join(f"- `{Path(cl['href']).parent.name}` — {cl['title']}" for cl in coll_links)
                + "\n\nRead each collection's `AGENTS.md` for native CRS, join keys, and tested DuckDB queries.\n"
            )
            agents_path.write_text(sub_agents)

        root_children.append({
            "rel": "child",
            "href": f"./{sub_id}/catalog.json",
            "type": "application/json",
            "title": meta["title"],
        })

    root_path = catalog_root / "catalog.json"
    if root_path.exists():
        root_doc = json.loads(root_path.read_text())
        non_child_links = [lnk for lnk in root_doc.get("links", []) if lnk.get("rel") != "child"]
        root_doc["links"] = [*non_child_links, *root_children]
        if newest_updated:
            root_doc["updated"] = newest_updated
        write_json_atomic(root_path, root_doc)

#!/usr/bin/env python3
"""Generate data-driven MapLibre GL v8 styles (and optional 3:2 thumbnails) for 956maps.

Strictly enforces Portolan v0.3.0 and browser legend rules:
  - Legends derive from fill-color (fill layer) or circle-color (circle layer) using
    `match` or `step` expressions ONLY.
  - Every `match` label is verified against measured DuckDB profile `top_20_values`.
  - Uses `["to-string", ["get", col]]` so all match keys are uniformly strings.
  - Source URL uses `pmtiles://../<coll_id>.pmtiles` with exact `source-layer` from
    the collection's `rel: pmtiles` link.
  - Zero `symbol` layers without `glyphs`.
  - Honors official ArcGIS multi-class renderers when provided in arcgis_schemas.json.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
from typing import Any

import geopandas as gpd
import matplotlib
import matplotlib.pyplot as plt

matplotlib.use("Agg")

WORK_DIR = Path(__file__).resolve().parent.parent / "work"
DEFAULT_PLAN = WORK_DIR / "catalog_plan.json"
DEFAULT_UPSTREAM = WORK_DIR / "upstream_docs"
DEFAULT_PROFILES = WORK_DIR / "profiles"
DEFAULT_CATALOG_ROOT = Path(__file__).resolve().parent.parent / "catalog"

# Distinct coastal South Texas / Rio Grande Valley palettes rotated across sibling collections
CATEGORICAL_PALETTES: list[list[str]] = [
    ["#0E7490", "#B84A27", "#D97706", "#2F6F4E", "#553C9A", "#C43E5C", "#2C5282", "#8C5A2B", "#1B5E63", "#7C3AED", "#A16207", "#475569"],
    ["#1B5E63", "#C8643B", "#2F6F4E", "#9B2C2C", "#B7791F", "#4C51BF", "#0E7490", "#9D174D", "#65A30D", "#EA580C", "#6D28D9", "#64748B"],
    ["#2C5282", "#D97706", "#2F6F4E", "#B84A27", "#7C3AED", "#0D9488", "#DC2626", "#CA8A04", "#4F46E5", "#BE185D", "#15803D", "#4B5563"],
    ["#2F6F4E", "#B84A27", "#2B6CB0", "#C05621", "#6B46C1", "#0F766E", "#B91C1C", "#A16207", "#1D4ED8", "#9D174D", "#4D7C0F", "#52525B"],
]

SEQUENTIAL_RAMPS: list[list[str]] = [
    ["#CCFBF1", "#5EEAD4", "#14B8A6", "#0E7490", "#164E63"],  # Laguna Madre teal
    ["#FDE68A", "#F59E0B", "#D97706", "#B84A27", "#7A2F17"],  # Coastal terracotta/ochre
    ["#E0E7FF", "#A5B4FC", "#6366F1", "#4338CA", "#312E81"],  # Civic indigo
    ["#DCFCE7", "#86EFAC", "#22C55E", "#15803D", "#14532D"],  # Resaca palm sage
]

# Optional explicit flagship style specs: collection_id -> list of (style_slug, title, candidate_columns, kind)
FLAGSHIP_STYLES: dict[str, list[tuple[str, str, list[str], str]]] = {}

SKIP_STYLE_COLS = {
    "geometry",
    "bbox",
    "objectid",
    "objectid_1",
    "fid",
    "globalid",
    "shape__area",
    "shape__length",
    "shape_area",
    "shape_length",
    "creationdate",
    "editdate",
    "creator",
    "editor",
    "_source_resource",
    "id",
}

DENSE_POLYGON_ZOOM_COLLECTIONS: set[str] = set()

# Exact 3:2 Brownsville urban core window for dense parcel/zoning fabrics
BROWNSVILLE_CORE_WGS84: tuple[float, float, float, float] = (-97.54, 25.88, -97.44, 25.94)


def sha256_multihash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return "1220" + h.hexdigest()


def write_json_atomic(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + f".tmp.{os.getpid()}")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    tmp.replace(path)


def rgba_to_hex(rgba: list[int] | None, fallback: str = "#0E7490") -> str:
    if not rgba or len(rgba) < 3:
        return fallback
    r, g, b = [max(0, min(255, int(v))) for v in rgba[:3]]
    if r > 242 and g > 242 and b > 242:
        return fallback
    return f"#{r:02X}{g:02X}{b:02X}"


def pick_palette(coll_id: str) -> list[str]:
    idx = int(hashlib.md5(coll_id.encode("utf-8")).hexdigest()[:8], 16) % len(CATEGORICAL_PALETTES)
    return CATEGORICAL_PALETTES[idx]


def pick_ramp(coll_id: str) -> list[str]:
    idx = int(hashlib.md5((coll_id + ":ramp").encode("utf-8")).hexdigest()[:8], 16) % len(SEQUENTIAL_RAMPS)
    return SEQUENTIAL_RAMPS[idx]


def find_arcgis_renderer(entry: dict[str, Any], arcgis_schemas: dict[str, Any]) -> dict[str, Any] | None:
    slug = entry.get("ckan_slug") or entry["collection_id"]
    sch = arcgis_schemas.get(slug)
    if sch is None and entry.get("urls"):
        u0 = entry["urls"][0].rstrip("/").lower()
        for v in arcgis_schemas.values():
            if (v.get("layer_url") or "").rstrip("/").lower() == u0:
                sch = v
                break
    return sch.get("renderer") if sch else None


def build_layer_block(
    coll_id: str,
    geom_type: str,
    source_layer: str,
    color_expr: Any,
    stroke_color: str = "#2D3748",
) -> list[dict[str, Any]]:
    g = (geom_type or "").lower()
    if "polygon" in g:
        return [
            {
                "id": f"{coll_id}-fill",
                "type": "fill",
                "source": "data",
                "source-layer": source_layer,
                "paint": {
                    "fill-color": color_expr,
                    "fill-opacity": 0.62,
                },
            },
            {
                "id": f"{coll_id}-outline",
                "type": "line",
                "source": "data",
                "source-layer": source_layer,
                "paint": {
                    "line-color": stroke_color,
                    "line-width": 1.0,
                    "line-opacity": 0.85,
                },
            },
        ]
    if "line" in g:
        return [
            {
                "id": f"{coll_id}-line",
                "type": "line",
                "source": "data",
                "source-layer": source_layer,
                "paint": {
                    "line-color": color_expr,
                    "line-width": ["interpolate", ["linear"], ["zoom"], 9, 1.2, 14, 3.0],
                    "line-opacity": 0.9,
                },
            }
        ]
    return [
        {
            "id": f"{coll_id}-circle",
            "type": "circle",
            "source": "data",
            "source-layer": source_layer,
            "paint": {
                "circle-color": color_expr,
                "circle-radius": ["interpolate", ["linear"], ["zoom"], 9, 3.0, 14, 6.0],
                "circle-stroke-color": "#FFFFFF",
                "circle-stroke-width": 0.9,
                "circle-opacity": 0.9,
            },
        }
    ]


def make_match_expr(
    col_profile: dict[str, Any],
    palette: list[str],
    official_colors: dict[str, str] | None = None,
    max_cats: int = 12,
) -> list[Any] | None:
    top_vals = col_profile.get("top_20_values") or []
    valid_vals = [str(v["value"]) for v in top_vals if v.get("value") is not None and str(v["value"]).strip() != ""]
    if len(valid_vals) < 2:
        return None
    seen: set[str] = set()
    chosen: list[str] = []
    for val in valid_vals:
        if val not in seen:
            seen.add(val)
            chosen.append(val)
        if len(chosen) >= max_cats:
            break
    if len(chosen) < 2:
        return None

    expr: list[Any] = ["match", ["to-string", ["get", col_profile["name"]]]]
    for i, val in enumerate(chosen):
        color = (official_colors or {}).get(val) or palette[i % len(palette)]
        expr.extend([val, color])
    expr.append("#94A3B8")
    return expr


def make_step_expr(col_profile: dict[str, Any], ramp: list[str]) -> list[Any] | None:
    stats = col_profile.get("numeric_stats")
    if not stats:
        return None
    vals = [stats.get("min"), stats.get("p25"), stats.get("median"), stats.get("p75"), stats.get("max")]
    if any(v is None for v in vals):
        return None
    mn, p25, med, p75, mx = [float(v) for v in vals]
    if mx <= mn:
        return None
    stops = sorted({round(p25, 4), round(med, 4), round(p75, 4)})
    stops = [s for s in stops if mn < s < mx]
    if not stops:
        stops = [round((mn + mx) / 2.0, 4)]

    expr: list[Any] = ["step", ["to-number", ["get", col_profile["name"]], mn], ramp[0]]
    for i, s in enumerate(stops):
        expr.extend([s, ramp[min(i + 1, len(ramp) - 1)]])
    return expr


def extract_official_renderer_colors(renderer: dict[str, Any] | None) -> tuple[str | None, dict[str, str]]:
    if not isinstance(renderer, dict):
        return None, {}
    if renderer.get("type") == "uniqueValue":
        field = renderer.get("field1")
        colors: dict[str, str] = {}
        for info in renderer.get("uniqueValueInfos") or []:
            val = info.get("value")
            sym = info.get("symbol") or {}
            rgba = sym.get("color") or (sym.get("outline") or {}).get("color")
            if val is not None and rgba:
                colors[str(val)] = rgba_to_hex(rgba)
        return field, colors
    return None, {}


def auto_pick_columns(profile: dict[str, Any]) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
    best_cat: dict[str, Any] | None = None
    best_num: dict[str, Any] | None = None

    for col in profile["columns"]:
        cname = col["name"]
        if cname.lower() in SKIP_STYLE_COLS or col["null_pct"] > 75.0:
            continue
        dist = col.get("distinct_count") or 0
        if "numeric_stats" in col and dist >= 4:
            stats = col["numeric_stats"]
            if stats.get("max") is not None and stats.get("min") is not None and stats["max"] > stats["min"]:
                if best_num is None:
                    best_num = col
        if 2 <= dist <= 16 and len(col.get("top_20_values") or []) >= 2:
            if best_cat is None or (2 <= dist <= 12 and (best_cat.get("distinct_count") or 99) > 12):
                best_cat = col
    return best_cat, best_num


def _extract_get_col(expr: Any) -> str | None:
    if not isinstance(expr, list) or not expr:
        return None
    if expr[0] == "get" and len(expr) >= 2 and isinstance(expr[1], str):
        return expr[1]
    for child in expr[1:]:
        found = _extract_get_col(child)
        if found:
            return found
    return None


def eval_color_expr(gdf: gpd.GeoDataFrame, color_expr: Any, fallback_color: str) -> Any:
    if isinstance(color_expr, str):
        return color_expr
    if not isinstance(color_expr, list) or len(color_expr) < 3:
        return fallback_color

    op = color_expr[0]
    if op == "step":
        col = _extract_get_col(color_expr[1])
        if not col or col not in gdf.columns:
            return fallback_color
        import pandas as pd

        default_c = str(color_expr[2])
        stops: list[tuple[float, str]] = []
        rest = color_expr[3:]
        for i in range(0, len(rest) - 1, 2):
            try:
                stops.append((float(rest[i]), str(rest[i + 1])))
            except (TypeError, ValueError):
                continue
        nums = pd.to_numeric(gdf[col], errors="coerce")

        def _pick(v: Any) -> str:
            if pd.isna(v):
                return "#94A3B8"
            c = default_c
            for thresh, col_hex in stops:
                if v >= thresh:
                    c = col_hex
                else:
                    break
            return c

        return nums.map(_pick)

    if op == "match":
        col = _extract_get_col(color_expr[1])
        if not col or col not in gdf.columns:
            return fallback_color
        fallback_c = str(color_expr[-1])
        cmap: dict[str, str] = {}
        pairs = color_expr[2:-1]
        for i in range(0, len(pairs) - 1, 2):
            k, c_hex = pairs[i], str(pairs[i + 1])
            if isinstance(k, list):
                for item in k:
                    cmap[str(item)] = c_hex
            else:
                cmap[str(k)] = c_hex

        def _match_val(v: Any) -> str:
            if v is None:
                return fallback_c
            s = str(v)
            if s in cmap:
                return cmap[s]
            if s.endswith(".0") and s[:-2] in cmap:
                return cmap[s[:-2]]
            return fallback_c

        return gdf[col].map(_match_val)

    return fallback_color


def render_styled_thumbnail(
    parquet_path: Path,
    out_thumb: Path,
    color_expr: Any,
    fallback_color: str,
    coll_id: str = "",
) -> None:
    """Render a crisp 3:2 thumbnail matching the collection's default MapLibre paint expression."""
    gdf = gpd.read_parquet(parquet_path)
    if len(gdf) == 0:
        return

    gtypes_raw = set(gdf.geometry.geom_type.dropna().unique())
    is_polygon = any("Polygon" in t for t in gtypes_raw)
    use_urban_window = is_polygon and (coll_id in DENSE_POLYGON_ZOOM_COLLECTIONS or len(gdf) > 50_000)

    if use_urban_window:
        from pyproj import Transformer

        minlon, minlat, maxlon, maxlat = BROWNSVILLE_CORE_WGS84
        if gdf.crs is not None and gdf.crs.to_epsg() != 4326:
            t_native = Transformer.from_crs("EPSG:4326", gdf.crs, always_xy=True)
            nx0, ny0 = t_native.transform(minlon, minlat)
            nx1, ny1 = t_native.transform(maxlon, maxlat)
            sub = gdf.cx[min(nx0, nx1) : max(nx0, nx1), min(ny0, ny1) : max(ny0, ny1)]
        else:
            sub = gdf.cx[minlon:maxlon, minlat:maxlat]
        if len(sub) >= 200:
            gdf = sub
        elif len(gdf) > 50_000:
            gdf = gdf.sample(n=50_000, random_state=42)
    elif len(gdf) > 50_000:
        gdf = gdf.sample(n=50_000, random_state=42)

    gdf_3857 = gdf.to_crs("EPSG:3857")

    if use_urban_window:
        from pyproj import Transformer

        t_merc = Transformer.from_crs("EPSG:4326", "EPSG:3857", always_xy=True)
        wx0, wy0 = t_merc.transform(BROWNSVILLE_CORE_WGS84[0], BROWNSVILLE_CORE_WGS84[1])
        wx1, wy1 = t_merc.transform(BROWNSVILLE_CORE_WGS84[2], BROWNSVILLE_CORE_WGS84[3])
        cx = (wx0 + wx1) / 2.0
        cy = (wy0 + wy1) / 2.0
        half_w = abs(wx1 - wx0) / 2.0
        half_h = half_w / 1.5
    else:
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

    colors = eval_color_expr(gdf_3857, color_expr, fallback_color)

    gtypes = set(gdf_3857.geometry.geom_type.dropna().unique())
    if any("Polygon" in t for t in gtypes):
        gdf_3857.plot(
            ax=ax,
            color=colors,
            edgecolor="#2D3748",
            alpha=0.80 if use_urban_window else 0.72,
            linewidth=0.22 if use_urban_window else 0.6,
            zorder=3,
        )
    elif any("Line" in t for t in gtypes):
        gdf_3857.plot(ax=ax, color=colors, linewidth=1.2, alpha=0.88, zorder=3)
    else:
        gdf_3857.plot(
            ax=ax,
            color=colors,
            edgecolor="#FFFFFF",
            linewidth=0.3,
            markersize=10 if len(gdf_3857) < 2000 else 3,
            alpha=0.88,
            zorder=3,
        )

    try:
        import contextily as ctx

        ctx.add_basemap(
            ax,
            source="https://services.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}",
            alpha=0.72,
            attribution="",
            zorder=1,
        )
    except Exception:
        pass

    ax.set_axis_off()
    fig.savefig(out_thumb, format="jpeg", dpi=150, pil_kwargs={"quality": 85})
    plt.close(fig)


def generate_styles_for_collection(
    entry: dict[str, Any],
    catalog_root: Path,
    profiles_dir: Path,
    arcgis_schemas: dict[str, Any],
    render_thumbs: bool = False,
) -> int:
    subcat = entry["subcatalog"]
    coll_id = entry["collection_id"]
    coll_dir = catalog_root / subcat / coll_id
    coll_json_path = coll_dir / "collection.json"
    profile_path = profiles_dir / f"{coll_id}.json"

    if not coll_json_path.exists() or not profile_path.exists():
        return 0

    profile = json.loads(profile_path.read_text())
    if not profile.get("is_spatial"):
        return 0

    coll = json.loads(coll_json_path.read_text())
    pmtiles_link = next((lnk for lnk in coll.get("links", []) if lnk.get("rel") == "pmtiles"), None)
    if not pmtiles_link:
        return 0
    source_layer = (pmtiles_link.get("pmtiles:layers") or [coll_id])[0]
    geom_type = entry.get("geometry_type") or "Polygon"
    palette = pick_palette(coll_id)
    ramp = pick_ramp(coll_id)

    col_by_name = {c["name"]: c for c in profile["columns"]}
    col_by_lower = {c["name"].lower(): c for c in profile["columns"]}

    renderer = find_arcgis_renderer(entry, arcgis_schemas)
    official_field, official_colors = extract_official_renderer_colors(renderer)

    planned: list[tuple[str, str, str, Any, str | None]] = []

    if coll_id in FLAGSHIP_STYLES:
        for slug, stitle, candidates, kind in FLAGSHIP_STYLES[coll_id]:
            col_p = None
            for cand in candidates:
                col_p = col_by_name.get(cand) or col_by_lower.get(cand.lower())
                if col_p:
                    break
            if not col_p:
                continue
            if kind == "categorical":
                expr = make_match_expr(
                    col_p,
                    palette,
                    official_colors if official_field and official_field.lower() == col_p["name"].lower() else None,
                )
                if expr:
                    planned.append((
                        slug,
                        stitle,
                        f"Categorical MapLibre `match` style colored by `{col_p['name']}` (verified against published values).",
                        expr,
                        col_p["name"],
                    ))
            elif kind == "numeric":
                expr = make_step_expr(col_p, ramp)
                if expr:
                    planned.append((
                        slug,
                        stitle,
                        f"Graduated MapLibre `step` style by `{col_p['name']}` using measured DuckDB quartiles.",
                        expr,
                        col_p["name"],
                    ))

    if official_field and not any(p[4] and p[4].lower() == official_field.lower() for p in planned):
        col_p = col_by_name.get(official_field) or col_by_lower.get(official_field.lower())
        if col_p:
            expr = make_match_expr(col_p, palette, official_colors)
            if expr:
                slug = "default" if not planned else f"by-{official_field.lower().replace('_', '-')}"
                planned.insert(
                    0,
                    (
                        slug,
                        f"Official Style ({official_field})",
                        f"Official upstream categorical palette on `{col_p['name']}` verified against published values.",
                        expr,
                        col_p["name"],
                    ),
                )

    best_cat, best_num = auto_pick_columns(profile)
    if best_cat and not any(p[4] == best_cat["name"] for p in planned):
        expr = make_match_expr(best_cat, palette)
        if expr:
            slug = "default" if not planned else f"by-{best_cat['name'].lower().replace(' ', '-').replace('_', '-')}"
            planned.append((
                slug,
                f"By {best_cat['name'].replace('_', ' ').title()}",
                f"Data-driven MapLibre `match` style colored by `{best_cat['name']}`.",
                expr,
                best_cat["name"],
            ))

    if best_num and not any(p[4] == best_num["name"] for p in planned):
        expr = make_step_expr(best_num, ramp)
        if expr:
            slug = "default" if not planned else f"by-{best_num['name'].lower().replace(' ', '-').replace('_', '-')}"
            planned.append((
                slug,
                f"By {best_num['name'].replace('_', ' ').title()}",
                f"Graduated MapLibre `step` style on `{best_num['name']}` using measured quartiles.",
                expr,
                best_num["name"],
            ))

    if not planned:
        planned.append((
            "default",
            f"{entry['title']} — Default Palette",
            f"Clean civic palette style for {entry['title']}.",
            palette[0],
            None,
        ))

    planned = planned[:3]
    first = planned[0]
    planned[0] = ("default", first[1], first[2], first[3], first[4])

    styles_dir = coll_dir / "styles"
    styles_dir.mkdir(parents=True, exist_ok=True)
    for old_key in [k for k, v in (coll.get("assets") or {}).items() if "style" in (v.get("roles") or [])]:
        del coll["assets"][old_key]

    for idx, (slug, stitle, sdesc, color_expr, _) in enumerate(planned):
        filename = f"{slug}.json"
        style_path = styles_dir / filename
        style_doc = {
            "version": 8,
            "name": f"{entry['title']} — {stitle}",
            "sources": {
                "data": {
                    "type": "vector",
                    "url": f"pmtiles://../{coll_id}.pmtiles",
                }
            },
            "layers": build_layer_block(coll_id, geom_type, source_layer, color_expr),
        }
        write_json_atomic(style_path, style_doc)
        asset_key = "style-default" if idx == 0 else f"style-{slug}"
        roles = ["style", "default"] if idx == 0 else ["style"]
        coll["assets"][asset_key] = {
            "href": f"./styles/{filename}",
            "type": "application/vnd.mapbox.style+json",
            "title": stitle,
            "description": sdesc,
            "roles": roles,
            "file:size": style_path.stat().st_size,
            "file:checksum": sha256_multihash(style_path),
        }

    if render_thumbs:
        thumb_path = coll_dir / f"{coll_id}.thumb.jpg"
        parquet_path = Path(profile["parquet_path"])
        if parquet_path.exists():
            render_styled_thumbnail(parquet_path, thumb_path, planned[0][3], palette[0], coll_id=coll_id)
            if "thumbnail" in coll["assets"] and thumb_path.exists():
                coll["assets"]["thumbnail"]["file:size"] = thumb_path.stat().st_size
                coll["assets"]["thumbnail"]["file:checksum"] = sha256_multihash(thumb_path)

    write_json_atomic(coll_json_path, coll)
    return len(planned)


def _worker_run(args_tuple: tuple[dict[str, Any], Path, Path, dict[str, Any], bool]) -> tuple[str, int]:
    entry, catalog_root, profiles_dir, arcgis_schemas, render_thumbs = args_tuple
    n = generate_styles_for_collection(
        entry=entry,
        catalog_root=catalog_root,
        profiles_dir=profiles_dir,
        arcgis_schemas=arcgis_schemas,
        render_thumbs=render_thumbs,
    )
    return entry["collection_id"], n


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate data-driven MapLibre styles for 956maps.")
    parser.add_argument("--plan", type=Path, default=DEFAULT_PLAN)
    parser.add_argument("--upstream-dir", type=Path, default=DEFAULT_UPSTREAM)
    parser.add_argument("--profiles-dir", type=Path, default=DEFAULT_PROFILES)
    parser.add_argument("--catalog-root", type=Path, default=DEFAULT_CATALOG_ROOT)
    parser.add_argument("--collections", type=str, default="", help="Comma-separated subset of collection_ids.")
    parser.add_argument(
        "--render-thumbnails",
        action="store_true",
        help="Re-render 3:2 JPEG thumbnails using the default data-driven style colors.",
    )
    parser.add_argument("--workers", type=int, default=6, help="Parallel worker processes.")
    args = parser.parse_args()

    plan = json.loads(args.plan.read_text())
    schemas_path = args.upstream_dir / "arcgis_schemas.json"
    arcgis_schemas = json.loads(schemas_path.read_text()) if schemas_path.exists() else {}
    only_set = {c.strip() for c in args.collections.split(",") if c.strip()}

    entries = [e for e in plan["collections"] if not only_set or e["collection_id"] in only_set]
    total_colls = 0
    total_styles = 0
    if args.workers > 1 and len(entries) > 1:
        tasks = [
            (entry, args.catalog_root, args.profiles_dir, arcgis_schemas, args.render_thumbnails)
            for entry in entries
        ]
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            futs = [pool.submit(_worker_run, t) for t in tasks]
            for fut in as_completed(futs):
                _, n = fut.result()
                if n > 0:
                    total_colls += 1
                    total_styles += n
    else:
        for entry in entries:
            n = generate_styles_for_collection(
                entry=entry,
                catalog_root=args.catalog_root,
                profiles_dir=args.profiles_dir,
                arcgis_schemas=arcgis_schemas,
                render_thumbs=args.render_thumbnails,
            )
            if n > 0:
                total_colls += 1
                total_styles += n

    print(f"Generated {total_styles} style(s) across {total_colls} spatial collection(s).")


if __name__ == "__main__":
    main()

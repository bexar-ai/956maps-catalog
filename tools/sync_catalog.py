#!/usr/bin/env python3
"""Synchronize all 9 Cameron County thematic subcatalogs and root catalog.json + README TOCs deterministically.

Safe and idempotent: running twice produces zero diff. Run after batch ingestion
and enrichment finish, or with --include-empty to scaffold an empty skeleton.
"""

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

from stac_utils import (  # noqa: E402
    DEFAULT_SUBCATALOGS,
    DEFAULT_TARGET,
    SCHEMA_PORTOLAN_V030,
    browser_url_for,
    build_navigation_links,
    write_json_atomic,
)

WORK_DIR = Path(__file__).resolve().parent.parent / "work"
DEFAULT_PLAN = WORK_DIR / "catalog_plan.json"
DEFAULT_CATALOG_ROOT = Path(__file__).resolve().parent.parent / "catalog"
DEFAULT_LOGO = DEFAULT_CATALOG_ROOT / "_assets" / "logo.png"


def is_cog_collection(coll: dict[str, Any]) -> bool:
    for a in (coll.get("assets") or {}).values():
        atype = (a.get("type") or "").lower()
        href = (a.get("href") or "").lower()
        if "geotiff" in atype or href.endswith((".tif", ".tiff")):
            return True
    return False


def sync_all(
    catalog_root: Path,
    plan: dict[str, Any] | None = None,
    logo_src: Path | None = None,
    include_empty: bool = False,
) -> dict[str, Any]:
    target_cfg = dict(DEFAULT_TARGET)
    if plan and isinstance(plan.get("target"), dict):
        target_cfg.update(plan["target"])
    subcats_meta: dict[str, dict[str, str]] = dict(DEFAULT_SUBCATALOGS)
    if plan and isinstance(plan.get("subcatalogs"), dict):
        for k, v in plan["subcatalogs"].items():
            subcats_meta.setdefault(k, v)
    public_base = target_cfg["public_base"].rstrip("/")

    logo_dest = catalog_root / "_assets" / "logo.png"
    if logo_src and logo_src.exists():
        logo_dest.parent.mkdir(parents=True, exist_ok=True)
        if logo_src.resolve() != logo_dest.resolve():
            shutil.copy2(logo_src, logo_dest)

    root_children: list[dict[str, str]] = []
    subcat_toc_rows: list[str] = []
    newest_updated: str | None = None
    total_collections = 0
    total_spatial = 0
    total_raster = 0
    total_tabular = 0

    for sub_id, meta in subcats_meta.items():
        sub_dir = catalog_root / sub_id
        if include_empty:
            sub_dir.mkdir(parents=True, exist_ok=True)
        if not sub_dir.is_dir():
            continue

        coll_links: list[dict[str, str]] = []
        coll_toc_rows: list[str] = []
        sub_newest: str | None = None
        sub_spatial = 0
        sub_raster = 0
        sub_tabular = 0

        for coll_json_path in sorted(sub_dir.glob("*/collection.json")):
            coll = json.loads(coll_json_path.read_text())
            cid = coll_json_path.parent.name
            title = coll.get("title") or cid
            is_cog = is_cog_collection(coll)
            is_spatial = is_cog or any(lnk.get("rel") == "pmtiles" for lnk in coll.get("links", [])) or (
                "geoparquet:feature_count" in coll
            )
            if is_cog:
                sub_raster += 1
                sub_spatial += 1
            elif is_spatial:
                sub_spatial += 1
            else:
                sub_tabular += 1

            row_cnt = coll.get("table:row_count")
            cnt_str = f"{row_cnt:,}" if isinstance(row_cnt, int) else "—"
            kind_str = (
                "Cloud-Optimized GeoTIFF (COG)"
                if is_cog
                else ("GeoParquet + PMTiles" if is_spatial else "Parquet (Tabular)")
            )
            b_url = browser_url_for(f"{sub_id}/{cid}/collection.json", target_cfg)
            coll_toc_rows.append(
                f"| [{title}]({b_url}) | `{cid}` | {kind_str} | {cnt_str} | [README]({cid}/README.md) · [AGENTS]({cid}/AGENTS.md) |"
            )

            coll_links.append({
                "rel": "child",
                "href": f"./{cid}/collection.json",
                "type": "application/json",
                "title": title,
            })
            u = coll.get("updated")
            if u and (sub_newest is None or u > sub_newest):
                sub_newest = u

        if not coll_links and not include_empty:
            continue

        total_collections += len(coll_links)
        total_spatial += sub_spatial
        total_raster += sub_raster
        total_tabular += sub_tabular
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
                f"or read [AGENTS.md](AGENTS.md) for DuckDB query conventions."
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

        if coll_toc_rows:
            collections_md = (
                "| Collection | ID | Format | Rows | Documentation |\n"
                "| --- | --- | --- | ---: | --- |\n"
                + "\n".join(coll_toc_rows)
            )
        else:
            collections_md = "_No collections ingested yet._"

        sub_readme = (
            f"# {meta['title']}\n\n"
            f"**[Open in data browser]({browser_url_for(f'{sub_id}/catalog.json', target_cfg)}) · "
            f"[Hosting repository]({target_cfg['hosting_url']})**\n\n"
            f"> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS rules and DuckDB access patterns.\n\n"
            f"{meta['description']}\n\n"
            f"## Collections\n\n"
            f"{collections_md}\n\n"
            "## License & Provenance\n\n"
            "Mirrored from public Cameron County, municipal, Texas state, and federal open data portals. "
            "See each collection's `collection.json` and `README.md` for its exact license and `rel: via` source link.\n"
        )
        (sub_dir / "README.md").write_text(sub_readme)

        if coll_links:
            agents_list = "\n".join(
                f"- `{Path(cl['href']).parent.name}` — {cl['title']} (`{public_base}/{sub_id}/{Path(cl['href']).parent.name}/collection.json`)"
                for cl in coll_links
            )
        else:
            agents_list = "- _Pending initial dataset ingestion._"

        sub_agents = (
            f"# AGENTS.md — {meta['title']}\n\n"
            f"- **STAC Subcatalog:** `{public_base}/{sub_id}/catalog.json`\n"
            f"- **Parent Catalog:** `../AGENTS.md`\n\n"
            f"## Collections\n\n"
            f"{agents_list}\n\n"
            "Read each collection's `AGENTS.md` for CRS unit rules, decoded domain tables, join keys, and tested DuckDB queries.\n"
        )
        (sub_dir / "AGENTS.md").write_text(sub_agents)

        root_children.append({
            "rel": "child",
            "href": f"./{sub_id}/catalog.json",
            "type": "application/json",
            "title": meta["title"],
        })
        if not coll_links:
            count_breakdown = "0"
        elif sub_raster:
            count_breakdown = f"{len(coll_links)} ({sub_spatial - sub_raster} vector, {sub_raster} raster, {sub_tabular} tabular)"
        else:
            count_breakdown = f"{len(coll_links)} ({sub_spatial} spatial, {sub_tabular} tabular)"
        subcat_toc_rows.append(
            f"| [{meta['title']}]({browser_url_for(f'{sub_id}/catalog.json', target_cfg)}) | `{sub_id}` | {count_breakdown} | {meta['description']} | [README]({sub_id}/README.md) |"
        )

    root_links: list[dict[str, str]] = [
        {
            "rel": "self",
            "href": f"{public_base}/catalog.json",
            "type": "application/json",
        },
        {"rel": "root", "href": "./catalog.json", "type": "application/json"},
        {
            "rel": "describedby",
            "href": "./README.md",
            "type": "text/markdown",
            "title": "Catalog README",
        },
        {
            "rel": "agents",
            "href": "./AGENTS.md",
            "type": "text/markdown",
            "title": "Catalog agent guide",
        },
    ]
    if logo_dest.exists():
        root_links.append({
            "rel": "icon",
            "href": "./_assets/logo.png",
            "type": "image/png",
            "title": "956maps — Cameron County Open Data logo",
        })
    root_links.extend(build_navigation_links("catalog.json", target_cfg))
    root_links.extend(root_children)

    root_doc: dict[str, Any] = {
        "type": "Catalog",
        "stac_version": "1.1.0",
        "stac_extensions": [SCHEMA_PORTOLAN_V030],
        "id": target_cfg["id"],
        "title": "956maps — Cameron County Open Data",
        "description": (
            "Cloud-native geospatial and civic open data catalog for Cameron County, Texas "
            "(Brownsville, Harlingen, San Benito, South Padre Island, Port Isabel, Starbase). "
            "Republishes public municipal, county, state, and federal datasets into spatially sorted GeoParquet, "
            "PMTiles vector tiles, Cloud-Optimized GeoTIFFs, and ZSTD Parquet tables hosted on "
            f"[Source Cooperative]({target_cfg['hosting_url']}). "
            f"Browse and download collections in the [956maps data browser]({target_cfg['browser_url']}), "
            "or read [AGENTS.md](AGENTS.md) for DuckDB queries, coordinate system notes, and cross-collection join keys."
        ),
        "links": root_links,
    }
    if newest_updated:
        root_doc["updated"] = newest_updated
    write_json_atomic(catalog_root / "catalog.json", root_doc)

    root_readme = (
        "# 956maps — Cameron County Open Data\n\n"
        f"**[Open in data browser]({target_cfg['browser_url']}) · "
        f"[Hosting repository]({target_cfg['hosting_url']})**\n\n"
        "> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for DuckDB access patterns, "
        "CRS unit conversions (`EPSG:2279` Texas South US survey feet vs `EPSG:4326`), and cross-collection join keys.\n\n"
        "Cloud-native [Portolan v0.3.0](https://github.com/portolan-sdi/portolan-spec) open data mirror for "
        "Cameron County, Texas (FIPS `48061` — Brownsville, Harlingen, San Benito, South Padre Island, Port Isabel, "
        "Los Fresnos, La Feria, and Starbase / Boca Chica). Datasets are republished from public municipal, county, "
        "Texas state, and federal sources into Hilbert-sorted GeoParquet 1.1, PMTiles vector tiles, "
        "Cloud-Optimized GeoTIFFs, and ZSTD Parquet tables hosted on "
        f"[Source Cooperative]({target_cfg['hosting_url']}).\n\n"
        "## Thematic Subcatalogs\n\n"
        "| Subcatalog | ID | Collections | Scope | Docs |\n"
        "| --- | --- | --- | --- | --- |\n"
        + "\n".join(subcat_toc_rows)
        + "\n\n"
        "## Quick Start (DuckDB)\n\n"
        "```sql\n"
        "INSTALL spatial; LOAD spatial;\n"
        "INSTALL httpfs; LOAD httpfs;\n\n"
        "-- Inspect catalog index directly from Source Cooperative\n"
        f"SELECT id, subcatalog, title, format, rows\n"
        f"FROM read_json_auto('{public_base}/index.json'),\n"
        "     UNNEST(collections) AS t(c)\n"
        "LIMIT 20;\n"
        "```\n\n"
        "## License, Provenance & Upstream Quirks\n\n"
        "This repository hosts an independent cloud-native mirror of public datasets for Cameron County, Texas, "
        "and is not an official Cameron County, City of Brownsville, or City of Harlingen portal. "
        "Municipal, county, Texas state, and federal collections retain their respective upstream public licenses. "
        "Every collection links directly to its authoritative upstream source via `rel: via`.\n\n"
        "For verifiable upstream portal quirks, CRS defects, and API caveats documented during mirroring, "
        "see [UPSTREAM_BUGS.md](UPSTREAM_BUGS.md).\n"
    )
    (catalog_root / "README.md").write_text(root_readme)

    root_agents = (
        "# AGENTS.md — 956maps Cameron County Open Data Catalog\n\n"
        "## Overview & Entrypoint\n\n"
        f"- **STAC Root:** `{public_base}/catalog.json`\n"
        f"- **Catalog Index:** `{public_base}/index.json`\n"
        f"- **Data Browser:** `{target_cfg['browser_url']}`\n"
        f"- **Hosting Repository:** `{target_cfg['hosting_url']}`\n"
        "- **Geography:** Cameron County, Texas (FIPS `48061`, WGS84 bbox `[-97.92, 25.82, -97.10, 26.44]`)\n"
        "- **Spec:** Portolan `v0.3.0` / STAC `1.1.0`\n\n"
        "Crawl `catalog.json` -> thematic subcatalog `catalog.json` -> leaf `collection.json`. "
        "Select assets by `roles` (`data`, `visual`, `style`, `default`, `thumbnail`, `source`), never by asset key.\n\n"
        "## Coordinate Reference Systems\n\n"
        "- Local Cameron County and municipal GIS vector layers commonly use **`EPSG:2279`** "
        "(NAD83 / Texas South, **US survey feet**) or **`EPSG:6586`** (NAD83(2011) / Texas South, **US survey feet**), "
        "while statewide and federal sources often ship in **`EPSG:4326`** or **`EPSG:32614`** (UTM Zone 14N, meters).\n"
        "- `ST_Area(geometry)` and `ST_Length(geometry)` on `EPSG:2279` / `EPSG:6586` return **square feet** and **feet** "
        "(divide by `27,878,400` for square miles or `43,560` for acres; divide length by `5,280` for miles).\n"
        "- PMTiles archives are always reprojected to Web Mercator / WGS84 for browser rendering.\n"
        "- Always check a collection's `AGENTS.md` and `DESCRIBE` output before mixing CRS in spatial joins; "
        "transform with `ST_Transform(geometry, 'EPSG:2279', 'EPSG:4326', always_xy := true)` when needed.\n\n"
        "## Cross-Collection Join Keys\n\n"
        "- **County & Municipal Boundaries:** Spatial joins against `civic-and-boundaries` polygons (municipal limits, commissioner precincts, school districts, voting precincts).\n"
        "- **ZIP Codes (Cameron County `785xx`):** `78520`, `78521`, `78526` (Brownsville), `78550`, `78552` (Harlingen), `78586` (San Benito), `78597` (South Padre Island), `78578` (Port Isabel), `78566` (Los Fresnos), `78559` (La Feria).\n"
        "- **Census Tracts / Block Groups:** 11-digit Census tract GEOIDs starting with `48061`.\n"
        "- **Parcels:** Cameron Appraisal District (CAD) Property IDs (`PROP_ID` / `GEO_ID`).\n\n"
        "## Notes on Provenance\n\n"
        "All data in this catalog is mirrored from public Cameron County, municipal, Texas state, and federal endpoints. "
        "Check `updated` in each `collection.json` for the latest sync timestamp and follow `rel: via` for the authoritative upstream source.\n\n"
        "## Upstream Data Bugs & Quirks\n\n"
        "See [UPSTREAM_BUGS.md](UPSTREAM_BUGS.md) for verified upstream portal bugs, CRS defects, and API quirks documented during mirroring.\n"
    )
    (catalog_root / "AGENTS.md").write_text(root_agents)

    return {
        "subcatalogs": len(root_children),
        "collections": total_collections,
        "spatial": total_spatial,
        "raster": total_raster,
        "tabular": total_tabular,
        "logo_present": logo_dest.exists(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Synchronize 956maps subcatalog and root STAC files.")
    parser.add_argument("--plan", type=Path, default=None, help="Optional catalog_plan.json override.")
    parser.add_argument("--catalog-root", type=Path, default=DEFAULT_CATALOG_ROOT)
    parser.add_argument("--logo", type=Path, default=DEFAULT_LOGO)
    parser.add_argument(
        "--include-empty",
        action="store_true",
        help="Create and link empty subcatalog directories even when they contain 0 collections.",
    )
    args = parser.parse_args()

    plan = json.loads(args.plan.read_text()) if args.plan and args.plan.exists() else None
    stats = sync_all(args.catalog_root, plan, args.logo, include_empty=args.include_empty)
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()

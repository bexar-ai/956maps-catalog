# AGENTS.md — 956maps Cameron County Open Data Catalog

## Overview & Entrypoint

- **STAC Root:** `https://data.source.coop/isaaccorley/956maps/catalog.json`
- **Catalog Index:** `https://data.source.coop/isaaccorley/956maps/index.json`
- **Data Browser:** `https://956maps.com/`
- **Hosting Repository:** `https://source.coop/isaaccorley/956maps`
- **Geography:** Cameron County, Texas (FIPS `48061`, WGS84 bbox `[-97.92, 25.82, -97.10, 26.44]`)
- **Spec:** Portolan `v0.3.0` / STAC `1.1.0`

Crawl `catalog.json` -> thematic subcatalog `catalog.json` -> leaf `collection.json`. Select assets by `roles` (`data`, `visual`, `style`, `default`, `thumbnail`, `source`), never by asset key.

## Coordinate Reference Systems

- Local Cameron County and municipal GIS vector layers commonly use **`EPSG:2279`** (NAD83 / Texas South, **US survey feet**) or **`EPSG:6586`** (NAD83(2011) / Texas South, **US survey feet**), while statewide and federal sources often ship in **`EPSG:4326`** or **`EPSG:32614`** (UTM Zone 14N, meters).
- `ST_Area(geometry)` and `ST_Length(geometry)` on `EPSG:2279` / `EPSG:6586` return **square feet** and **feet** (divide by `27,878,400` for square miles or `43,560` for acres; divide length by `5,280` for miles).
- PMTiles archives are always reprojected to Web Mercator / WGS84 for browser rendering.
- Always check a collection's `AGENTS.md` and `DESCRIBE` output before mixing CRS in spatial joins; transform with `ST_Transform(geometry, 'EPSG:2279', 'EPSG:4326', always_xy := true)` when needed.

## Cross-Collection Join Keys

- **County & Municipal Boundaries:** Spatial joins against `civic-and-boundaries` polygons (municipal limits, commissioner precincts, school districts, voting precincts).
- **ZIP Codes (Cameron County `785xx`):** `78520`, `78521`, `78526` (Brownsville), `78550`, `78552` (Harlingen), `78586` (San Benito), `78597` (South Padre Island), `78578` (Port Isabel), `78566` (Los Fresnos), `78559` (La Feria).
- **Census Tracts / Block Groups:** 11-digit Census tract GEOIDs starting with `48061`.
- **Parcels:** Cameron Appraisal District (CAD) Property IDs (`PROP_ID` / `GEO_ID`).

## Notes on Provenance

All data in this catalog is mirrored from public Cameron County, municipal, Texas state, and federal endpoints. Check `updated` in each `collection.json` for the latest sync timestamp and follow `rel: via` for the authoritative upstream source.

## Upstream Data Bugs & Quirks

See [UPSTREAM_BUGS.md](UPSTREAM_BUGS.md) for verified upstream portal bugs, CRS defects, and API quirks documented during mirroring.

# AGENTS.md — City of Starbase, TX Official Census Boundary (TIGERweb BAS 2026)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/census-starbase-boundary-2026/census-starbase-boundary-2026.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/census-starbase-boundary-2026/collection.json`
- **Upstream Source:** https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/Places_CouSub_ConCity_SubMCD/MapServer/4

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Units & Caveats

`AREALAND` and `AREAWATER` are in **square meters** (divide by `2,589,988.11` for square miles or `4,046.856` for acres).

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "AREALAND", "AREAWATER", "BASENAME", "CBSAPCI", "CENTLAT"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/census-starbase-boundary-2026/census-starbase-boundary-2026.parquet')
LIMIT 10;
```

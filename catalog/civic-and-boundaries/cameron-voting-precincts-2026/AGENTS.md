# AGENTS.md — Cameron County Voting Precincts (2026)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-voting-precincts-2026/cameron-voting-precincts-2026.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-voting-precincts-2026/collection.json`
- **Upstream Source:** https://services9.arcgis.com/byXYHjatA0mFFDHk/arcgis/rest/services/2026_Precincts/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "ID", "CC_Electio", "VTD", "VTDs", "Pop_2020"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-voting-precincts-2026/cameron-voting-precincts-2026.parquet')
LIMIT 10;
```

# AGENTS.md — Cameron County Early Voting Polling Places

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-early-voting-locations/cameron-early-voting-locations.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-early-voting-locations/collection.json`
- **Upstream Source:** https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Cameron_County_Early_Voting_Polling_Places_view/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "excel_row_id", "FIELD_NAME_A", "FIELD_NAME_B"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-early-voting-locations/cameron-early-voting-locations.parquet')
LIMIT 10;
```

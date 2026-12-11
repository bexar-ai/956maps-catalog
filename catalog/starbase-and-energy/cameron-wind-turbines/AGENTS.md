# AGENTS.md — Cameron County Wind Turbines

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/cameron-wind-turbines/cameron-wind-turbines.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/cameron-wind-turbines/collection.json`
- **Upstream Source:** https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/WIND_TURBINE/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Address", "addchanged", "Lot_", "Block_", "Subdivisio"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/cameron-wind-turbines/cameron-wind-turbines.parquet')
LIMIT 10;
```

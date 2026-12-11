# AGENTS.md — EIA Interstate & Intrastate Natural Gas and Petroleum Pipelines (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/eia-energy-pipelines/eia-energy-pipelines.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/eia-energy-pipelines/collection.json`
- **Upstream Source:** https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/Natural_Gas_Interstate_and_Intrastate_Pipelines_1/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "FID", "TYPEPIPE", "Operator", "Status", "pipeline_commodity"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/eia-energy-pipelines/eia-energy-pipelines.parquet')
LIMIT 10;
```

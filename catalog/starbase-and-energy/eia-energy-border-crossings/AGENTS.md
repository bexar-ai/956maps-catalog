# AGENTS.md — EIA Cross-Border Energy Liquids Pipeline Crossing (Cameron County / U.S.–Mexico)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/eia-energy-border-crossings/eia-energy-border-crossings.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/eia-energy-border-crossings/collection.json`
- **Upstream Source:** https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/Energy_Liquids_Border_Crossings_in_North_America/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "FID", "FID_1", "Pipeline", "Owner", "Latitude"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/eia-energy-border-crossings/eia-energy-border-crossings.parquet')
LIMIT 10;
```

# AGENTS.md — EIA Utility-Scale Power Plants — Wind, Solar, Gas & Battery Storage (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/eia-power-plants/eia-power-plants.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/eia-power-plants/collection.json`
- **Upstream Source:** https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/Power_Plants_in_the_US/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Units & Caveats

All capacity fields (`Install_MW`, `Total_MW`, `Wind_MW`, `Solar_MW`, `NG_MW`, `Bat_MW`) are in **megawatts (MW)**.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Plant_Code", "Plant_Name", "Utility_ID", "Utility_Na", "sector_nam"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/eia-power-plants/eia-power-plants.parquet')
LIMIT 10;
```

# AGENTS.md — Port of Brownsville LNG Export Terminals (FERC / EIA)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/brownsville-lng-terminals/brownsville-lng-terminals.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/brownsville-lng-terminals/collection.json`
- **Upstream Source:** https://services.arcgis.com/jDGuO8tYggdCCnUJ/arcgis/rest/services/Existing_and_Proposed_North_American_LNG_Import_and_Export_Terminals/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Units & Caveats

`Capacity_B` is peak liquefaction/export capacity in **billion cubic feet per day (Bcf/d)**; `Cost_Billi` is estimated project capital cost in **USD billions**.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "FID", "Type", "Country", "Location", "State"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/brownsville-lng-terminals/brownsville-lng-terminals.parquet')
LIMIT 10;
```

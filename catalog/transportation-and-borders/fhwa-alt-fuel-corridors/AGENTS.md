# AGENTS.md — FHWA Alternative Fuel Corridors (I-69E / US-77 & I-2 — Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/fhwa-alt-fuel-corridors/fhwa-alt-fuel-corridors.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/fhwa-alt-fuel-corridors/collection.json`
- **Upstream Source:** https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_Alternative_Fuel_Corridors/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "LENGTH", "AFC_NUMBER", "ROADTYPE", "NUMBER", "PRIMARY_NA"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/fhwa-alt-fuel-corridors/fhwa-alt-fuel-corridors.parquet')
LIMIT 10;
```

# AGENTS.md — South Padre Island / Port Isabel Island Metro (Wave) Transit Routes

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-island-metro-routes/rgvmpo-island-metro-routes.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-island-metro-routes/collection.json`
- **Upstream Source:** https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Island_Metro_Oct_23/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Id", "Route__", "Metro_Syst", "Route_Name", "Agency"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-island-metro-routes/rgvmpo-island-metro-routes.parquet')
LIMIT 10;
```

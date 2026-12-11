# AGENTS.md — Cameron County Drainage Districts

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-drainage-districts/cameron-drainage-districts.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-drainage-districts/collection.json`
- **Upstream Source:** https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/DRAINAGE_DISTRICTS_CAMERON/FeatureServer/1

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Drain_Dist", "District_N", "Acreage", "Acreage_2", "WEBSITE"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-drainage-districts/cameron-drainage-districts.parquet')
LIMIT 10;
```

# AGENTS.md — Cameron County Unincorporated Subdivision Development Status

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/parcels-and-property/cameron-subdivision-status/cameron-subdivision-status.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/parcels-and-property/cameron-subdivision-status/collection.json`
- **Upstream Source:** https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/SUBDIVISION_PUBLIC_STATUS_VIEW/FeatureServer/1

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Plan_Project", "Parcel_Number", "Plan_Type", "Plan_Status", "Plan_Number"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/cameron-subdivision-status/cameron-subdivision-status.parquet')
LIMIT 10;
```

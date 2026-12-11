# AGENTS.md — FAA UAS (Drone) Facility Map LAANC Altitude Ceiling Grid (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-uas-facility-maps/faa-uas-facility-maps.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-uas-facility-maps/collection.json`
- **Upstream Source:** https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/FAA_UAS_FacilityMap_Data/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Units & Caveats

`CEILING` values are maximum Part 107 LAANC drone authorization altitudes in **feet AGL** (`0` to `400` ft).

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "CEILING", "UNIT", "MAP_EFF", "LAST_EDIT", "LATITUDE"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-uas-facility-maps/faa-uas-facility-maps.parquet')
LIMIT 10;
```

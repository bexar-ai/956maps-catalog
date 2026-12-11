# AGENTS.md — FEMA / ORNL USA Structures Building Footprints (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/parcels-and-property/usa-structures-buildings/usa-structures-buildings.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/parcels-and-property/usa-structures-buildings/collection.json`
- **Upstream Source:** https://gis-fema.hub.arcgis.com/pages/usa-structures

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=2048`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "BUILD_ID", "OCC_CLS", "PRIM_OCC", "PROP_ADDR", "PROP_CITY"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/usa-structures-buildings/usa-structures-buildings.parquet')
LIMIT 10;
```

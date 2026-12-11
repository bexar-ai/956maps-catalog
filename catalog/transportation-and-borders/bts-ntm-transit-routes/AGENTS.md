# AGENTS.md — Cameron County GTFS Transit Routes (BTS National Transit Map: Valley Metro, BMetro, Island Metro, UTRGV)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-ntm-transit-routes/bts-ntm-transit-routes.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-ntm-transit-routes/collection.json`
- **Upstream Source:** https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_National_Transit_Map_Routes/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "ntd_id", "feed_id", "shape_id", "route_id", "agency_id"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-ntm-transit-routes/bts-ntm-transit-routes.parquet')
LIMIT 10;
```

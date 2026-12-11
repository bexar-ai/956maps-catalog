# AGENTS.md — TCEQ Aggregate Production Operations (Sand, Gravel & Caliche Quarries — Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-aggregate-quarries/tceq-aggregate-quarries.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-aggregate-quarries/collection.json`
- **Upstream Source:** https://data.texas.gov/resource/9ixa-7k3m

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "registration", "registration_status", "customer_number", "customer_name", "regulated_number"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-aggregate-quarries/tceq-aggregate-quarries.parquet')
LIMIT 10;
```

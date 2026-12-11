# AGENTS.md — USFWS National Wildlife Refuges — Laguna Atascosa & Lower Rio Grande Valley NWR

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/usfws-wildlife-refuges/usfws-wildlife-refuges.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/usfws-wildlife-refuges/collection.json`
- **Upstream Source:** https://www.fws.gov/refuge/laguna-atascosa

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "CMPXNAME", "ORGCODE", "MGMTCODE", "LIT", "STATUS"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usfws-wildlife-refuges/usfws-wildlife-refuges.parquet')
LIMIT 10;
```

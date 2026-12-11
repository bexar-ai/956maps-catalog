# AGENTS.md — USACE National Levee Database (NLD) — USIBWC Lower Rio Grande Levee Systems

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/usace-nld-levees/usace-nld-levees.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/usace-nld-levees/collection.json`
- **Upstream Source:** https://levees.sec.usace.army.mil/

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "system_id", "system_name", "counties", "states", "people_at_risk"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/usace-nld-levees/usace-nld-levees.parquet')
LIMIT 10;
```

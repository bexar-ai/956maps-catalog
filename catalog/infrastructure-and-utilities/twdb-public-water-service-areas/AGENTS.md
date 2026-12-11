# AGENTS.md — TWDB Public Water System Service Areas (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/twdb-public-water-service-areas/twdb-public-water-service-areas.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/twdb-public-water-service-areas/collection.json`
- **Upstream Source:** https://www.twdb.texas.gov/mapping/gisdata.asp

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "PWSCode", "Source", "SubmitDateTime", "LUpDateTime", "Area"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/twdb-public-water-service-areas/twdb-public-water-service-areas.parquet')
LIMIT 10;
```

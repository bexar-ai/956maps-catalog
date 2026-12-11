# AGENTS.md — TCEQ Water & Irrigation Districts Registry (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/tceq-water-irrigation-districts/tceq-water-irrigation-districts.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/tceq-water-irrigation-districts/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/Water-Districts/hr84-s96f

## Coordinate System & Geography

Non-spatial ZSTD Parquet table (`ROW_GROUP_SIZE=8192`). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "county", "district_number", "district_name", "district_type", "activity_status"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/tceq-water-irrigation-districts/tceq-water-irrigation-districts.parquet')
LIMIT 10;
```

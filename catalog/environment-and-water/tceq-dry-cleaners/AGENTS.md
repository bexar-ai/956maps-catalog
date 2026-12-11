# AGENTS.md — TCEQ Operating & Historical Dry Cleaner Registrations (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-dry-cleaners/tceq-dry-cleaners.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-dry-cleaners/collection.json`
- **Upstream Source:** https://data.texas.gov/resource/qfph-9bnd

## Coordinate System & Geography

Non-spatial ZSTD Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "registration_id", "regulated_entity_number_rn", "regulated_entity_name", "location_type", "expiration_date"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-dry-cleaners/tceq-dry-cleaners.parquet')
LIMIT 10;
```

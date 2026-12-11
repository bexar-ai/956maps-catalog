# AGENTS.md — TCEQ Sanitary Sewer Overflow (SSO) Incidents (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-sanitary-sewer-overflows/tceq-sanitary-sewer-overflows.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-sanitary-sewer-overflows/collection.json`
- **Upstream Source:** https://data.texas.gov/resource/8kc5-95uk

## Coordinate System & Geography

Non-spatial ZSTD Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "incident_number", "regulated_entity_number", "regulated_entity_name", "material_type", "amount"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tceq-sanitary-sewer-overflows/tceq-sanitary-sewer-overflows.parquet')
LIMIT 10;
```

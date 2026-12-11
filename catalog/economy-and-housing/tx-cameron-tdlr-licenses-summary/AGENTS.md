# AGENTS.md — TDLR Occupational & Business Licenses Summary by License Type (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-tdlr-licenses-summary/tx-cameron-tdlr-licenses-summary.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-tdlr-licenses-summary/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/TDLR-All-Licenses/7358-krk7

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `county`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "license_type", "license_subtype", "continuing_education_flag", "active_license_count", "county"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-tdlr-licenses-summary/tx-cameron-tdlr-licenses-summary.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection tx-cameron-tdlr-licenses-summary
```

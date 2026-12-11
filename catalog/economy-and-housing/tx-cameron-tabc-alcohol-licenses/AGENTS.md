# AGENTS.md — TABC Active Alcohol Licenses & Permits (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-tabc-alcohol-licenses/tx-cameron-tabc-alcohol-licenses.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-tabc-alcohol-licenses/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/TABC-License-Information/7hf9-qc9f

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `zip`, `city`, `county`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "master_file_id", "license_type", "license_id", "primary_status", "license_status"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-tabc-alcohol-licenses/tx-cameron-tabc-alcohol-licenses.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection tx-cameron-tabc-alcohol-licenses
```

# AGENTS.md — Texas Comptroller Active Tobacco Retailers (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-tobacco-retailers/tx-cameron-tobacco-retailers.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-tobacco-retailers/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/Active-Tobacco-Retailers/n4rp-ar9b

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `zip`, `city`, `county`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "out_name", "address", "city", "state", "zip"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-tobacco-retailers/tx-cameron-tobacco-retailers.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection tx-cameron-tobacco-retailers
```

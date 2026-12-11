# AGENTS.md — Texas Comptroller Tax-Exempt Nonprofit Organizations (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-nonprofits/tx-cameron-nonprofits.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-nonprofits/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/Exempt-Organizations/8gur-z4cy

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `zip5`, `city`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "name", "address", "city", "state", "county"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-nonprofits/tx-cameron-nonprofits.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection tx-cameron-nonprofits
```

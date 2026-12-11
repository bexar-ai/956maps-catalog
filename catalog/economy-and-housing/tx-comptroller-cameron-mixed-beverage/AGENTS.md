# AGENTS.md — Texas Comptroller Mixed Beverage Gross Receipts (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-comptroller-cameron-mixed-beverage/tx-comptroller-cameron-mixed-beverage.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-comptroller-cameron-mixed-beverage/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/Mixed-Beverage-Gross-Receipts/naix-2893

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `location_zip`, `location_city`, `location_county`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "taxpayer_county", "location_number", "location_name", "location_address", "location_city"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-comptroller-cameron-mixed-beverage/tx-comptroller-cameron-mixed-beverage.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection tx-comptroller-cameron-mixed-beverage
```

# AGENTS.md — Texas Comptroller Active Franchise Tax Entities (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-comptroller-cameron-franchise-tax/tx-comptroller-cameron-franchise-tax.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-comptroller-cameron-franchise-tax/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/Active-Franchise-Tax-Permit-Holders/9cir-efmm

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `entity_zip`, `entity_city`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "entity_name", "entity_city", "entity_state", "entity_zip", "taxpayer_county_code"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-comptroller-cameron-franchise-tax/tx-comptroller-cameron-franchise-tax.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection tx-comptroller-cameron-franchise-tax
```

# AGENTS.md — Texas Comptroller Active Sales Tax Permit Holders (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-comptroller-cameron-sales-tax/tx-comptroller-cameron-sales-tax.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-comptroller-cameron-sales-tax/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/Active-Sales-Tax-Permit-Holders/jrea-zgmq

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `outlet_zip_code`, `outlet_city`, `outlet_naics_code`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "taxpayer_county_code", "taxpayer_organization_type", "outlet_number", "outlet_name", "outlet_address"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-comptroller-cameron-sales-tax/tx-comptroller-cameron-sales-tax.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection tx-comptroller-cameron-sales-tax
```

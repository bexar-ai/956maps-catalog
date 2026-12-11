# Texas Comptroller Active Sales Tax Permit Holders (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/tx-comptroller-cameron-sales-tax/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Active sales and use tax permitted commercial outlets in Cameron County, Texas (county code 031) published by the Texas Comptroller of Public Accounts, with outlet name, street address, city, ZIP, NAICS code, and first sales date. Taxpayer personal identifiers and mailing addresses stripped.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-comptroller-cameron-sales-tax/tx-comptroller-cameron-sales-tax.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `taxpayer_county_code` | `VARCHAR` | 0.0% | Source attribute `taxpayer_county_code` (VARCHAR; publisher has not released a separate field definition). |
| `taxpayer_organization_type` | `VARCHAR` | 0.0% | Source attribute `taxpayer_organization_type` (VARCHAR; publisher has not released a separate field definition). |
| `outlet_number` | `VARCHAR` | 0.0% | Source attribute `outlet_number` (VARCHAR; publisher has not released a separate field definition). |
| `outlet_name` | `VARCHAR` | 0.0% | Source attribute `outlet_name` (VARCHAR; publisher has not released a separate field definition). |
| `outlet_address` | `VARCHAR` | 0.0% | Source attribute `outlet_address` (VARCHAR; publisher has not released a separate field definition). |
| `outlet_city` | `VARCHAR` | 0.0% | Source attribute `outlet_city` (VARCHAR; publisher has not released a separate field definition). |
| `outlet_state` | `VARCHAR` | 0.0% | Source attribute `outlet_state` (VARCHAR; publisher has not released a separate field definition). |
| `outlet_zip_code` | `VARCHAR` | 0.0% | Source attribute `outlet_zip_code` (VARCHAR; publisher has not released a separate field definition). |
| `outlet_county_code` | `VARCHAR` | 0.0% | Source attribute `outlet_county_code` (VARCHAR; publisher has not released a separate field definition). |
| `outlet_naics_code` | `VARCHAR` | 0.0% | Source attribute `outlet_naics_code` (VARCHAR; publisher has not released a separate field definition). |
| `outlet_inside_outside_city_limits_indicator` | `VARCHAR` | 0.0% | Source attribute `outlet_inside_outside_city_limits_indicator` (VARCHAR; publisher has not released a separate field definition). |
| `outlet_permit_issue_date` | `TIMESTAMP` | 0.19% | Source attribute `outlet_permit_issue_date` (TIMESTAMP; publisher has not released a separate field definition). |
| `outlet_first_sales_date` | `TIMESTAMP` | 0.0% | Source attribute `outlet_first_sales_date` (TIMESTAMP; publisher has not released a separate field definition). |


## Known Upstream Notes

- Upstream Comptroller effective dates include future-dated `outlet_first_sales_date` entries extending to `2027-03-01`.

## License & Provenance

- **Producer:** Texas Comptroller of Public Accounts
- **Upstream source:** [https://data.texas.gov/dataset/Active-Sales-Tax-Permit-Holders/jrea-zgmq](https://data.texas.gov/dataset/Active-Sales-Tax-Permit-Holders/jrea-zgmq)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

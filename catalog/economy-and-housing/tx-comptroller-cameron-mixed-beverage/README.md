# Texas Comptroller Mixed Beverage Gross Receipts (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/tx-comptroller-cameron-mixed-beverage/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Monthly mixed beverage gross receipts (liquor, wine, beer, cover charges, and total sales) reported to the Texas Comptroller of Public Accounts for hospitality venues, restaurants, and bars in Cameron County, Texas (county code 031, including Brownsville, Harlingen, and South Padre Island). Taxpayer personal identifiers stripped.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-comptroller-cameron-mixed-beverage/tx-comptroller-cameron-mixed-beverage.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `taxpayer_county` | `VARCHAR` | 0.0% | Source attribute `taxpayer_county` (VARCHAR; publisher has not released a separate field definition). |
| `location_number` | `VARCHAR` | 0.0% | Source attribute `location_number` (VARCHAR; publisher has not released a separate field definition). |
| `location_name` | `VARCHAR` | 0.0% | Source attribute `location_name` (VARCHAR; publisher has not released a separate field definition). |
| `location_address` | `VARCHAR` | 0.0% | Source attribute `location_address` (VARCHAR; publisher has not released a separate field definition). |
| `location_city` | `VARCHAR` | 0.0% | Source attribute `location_city` (VARCHAR; publisher has not released a separate field definition). |
| `location_state` | `VARCHAR` | 0.0% | Source attribute `location_state` (VARCHAR; publisher has not released a separate field definition). |
| `location_zip` | `VARCHAR` | 0.0% | Source attribute `location_zip` (VARCHAR; publisher has not released a separate field definition). |
| `location_county` | `VARCHAR` | 0.0% | Source attribute `location_county` (VARCHAR; publisher has not released a separate field definition). |
| `inside_outside_city_limits_code_y_n` | `VARCHAR` | 0.0% | Source attribute `inside_outside_city_limits_code_y_n` (VARCHAR; publisher has not released a separate field definition). |
| `tabc_permit_number` | `VARCHAR` | 0.0% | Source attribute `tabc_permit_number` (VARCHAR; publisher has not released a separate field definition). |
| `responsibility_begin_date_yyyymmdd` | `TIMESTAMP` | 0.0% | Source attribute `responsibility_begin_date_yyyymmdd` (TIMESTAMP; publisher has not released a separate field definition). |
| `obligation_end_date_yyyymmdd` | `TIMESTAMP` | 0.0% | Source attribute `obligation_end_date_yyyymmdd` (TIMESTAMP; publisher has not released a separate field definition). |
| `liquor_receipts` | `BIGINT` | 0.0% | Source attribute `liquor_receipts` (BIGINT; publisher has not released a separate field definition). |
| `wine_receipts` | `BIGINT` | 0.0% | Source attribute `wine_receipts` (BIGINT; publisher has not released a separate field definition). |
| `beer_receipts` | `BIGINT` | 0.0% | Source attribute `beer_receipts` (BIGINT; publisher has not released a separate field definition). |
| `cover_charge_receipts` | `BIGINT` | 0.0% | Source attribute `cover_charge_receipts` (BIGINT; publisher has not released a separate field definition). |
| `total_receipts` | `BIGINT` | 0.0% | Source attribute `total_receipts` (BIGINT; publisher has not released a separate field definition). |
| `responsibility_end_date_yyyymmdd` | `TIMESTAMP` | 50.25% | Source attribute `responsibility_end_date_yyyymmdd` (TIMESTAMP; publisher has not released a separate field definition). |

## Known Upstream Notes

- Zero-padded `taxpayer_county` and `location_county` to 3-character Texas Comptroller county codes (`'031'` for Cameron County, `'000'` for out-of-state taxpayers) so joins against `tx-comptroller-cameron-sales-tax` match cleanly.

## License & Provenance

- **Producer:** Texas Comptroller of Public Accounts
- **Upstream source:** [https://data.texas.gov/dataset/Mixed-Beverage-Gross-Receipts/naix-2893](https://data.texas.gov/dataset/Mixed-Beverage-Gross-Receipts/naix-2893)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

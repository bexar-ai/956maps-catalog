# TABC Active Alcohol Licenses & Permits (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/tx-cameron-tabc-alcohol-licenses/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Active Texas Alcoholic Beverage Commission (TABC) liquor, beer, and wine licenses and permits in Cameron County, Texas, with trade name, license type, tier, address, city, ZIP, and status. Owner names, mailing addresses, and phone numbers stripped.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-tabc-alcohol-licenses/tx-cameron-tabc-alcohol-licenses.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `master_file_id` | `VARCHAR` | 0.36% | Source attribute `master_file_id` (VARCHAR; publisher has not released a separate field definition). |
| `license_type` | `VARCHAR` | 0.0% | Source attribute `license_type` (VARCHAR; publisher has not released a separate field definition). |
| `license_id` | `VARCHAR` | 0.0% | Source attribute `license_id` (VARCHAR; publisher has not released a separate field definition). |
| `primary_status` | `VARCHAR` | 0.0% | Source attribute `primary_status` (VARCHAR; publisher has not released a separate field definition). |
| `license_status` | `VARCHAR` | 0.0% | Source attribute `license_status` (VARCHAR; publisher has not released a separate field definition). |
| `current_issued_date` | `DATE` | 0.06% | Source attribute `current_issued_date` (VARCHAR; publisher has not released a separate field definition). |
| `status_change_date` | `DATE` | 0.0% | Source attribute `status_change_date` (VARCHAR; publisher has not released a separate field definition). |
| `expiration_date` | `TIMESTAMP` | 0.0% | Source attribute `expiration_date` (TIMESTAMP; publisher has not released a separate field definition). |
| `expiration_year` | `BIGINT` | 0.0% | License expiration year (integer). |
| `expiration_month` | `BIGINT` | 0.0% | License expiration month (1–12, integer). |
| `expiration_day` | `BIGINT` | 0.0% | License expiration day of month (1–31, integer). |
| `trade_name` | `VARCHAR` | 11.15% | Source attribute `trade_name` (VARCHAR; publisher has not released a separate field definition). |
| `gun_sign` | `VARCHAR` | 22.55% | Source attribute `gun_sign` (VARCHAR; publisher has not released a separate field definition). |
| `original_issue_date` | `TIMESTAMP` | 0.0% | Source attribute `original_issue_date` (TIMESTAMP; publisher has not released a separate field definition). |
| `tier` | `VARCHAR` | 0.0% | Source attribute `tier` (VARCHAR; publisher has not released a separate field definition). |
| `address` | `VARCHAR` | 0.0% | Source attribute `address` (VARCHAR; publisher has not released a separate field definition). |
| `city` | `VARCHAR` | 0.0% | Source attribute `city` (VARCHAR; publisher has not released a separate field definition). |
| `state` | `VARCHAR` | 0.0% | Source attribute `state` (VARCHAR; publisher has not released a separate field definition). |
| `zip` | `VARCHAR` | 0.06% | 5-digit USPS ZIP code normalized from upstream 5/9/10-char strings (`NULL` for 1 upstream truncated 4-digit record `'7852'`). |
| `county` | `VARCHAR` | 0.0% | Source attribute `county` (VARCHAR; publisher has not released a separate field definition). |
| `country` | `VARCHAR` | 0.06% | Source attribute `country` (VARCHAR; publisher has not released a separate field definition). |
| `legacy_clp` | `VARCHAR` | 41.33% | Source attribute `legacy_clp` (VARCHAR; publisher has not released a separate field definition). |
| `wine_percent` | `VARCHAR` | 45.39% | Source attribute `wine_percent` (VARCHAR; publisher has not released a separate field definition). |
| `subordinates` | `VARCHAR` | 78.85% | Source attribute `subordinates` (VARCHAR; publisher has not released a separate field definition). |
| `lh` | `VARCHAR` | 85.7% | Source attribute `lh` (VARCHAR; publisher has not released a separate field definition). |
| `address_2` | `VARCHAR` | 94.48% | Source attribute `address_2` (VARCHAR; publisher has not released a separate field definition). |
| `fb` | `VARCHAR` | 89.27% | Source attribute `fb` (VARCHAR; publisher has not released a separate field definition). |
| `secondary_status` | `VARCHAR` | 97.03% | Source attribute `secondary_status` (VARCHAR; publisher has not released a separate field definition). |
| `lp` | `VARCHAR` | 99.27% | Source attribute `lp` (VARCHAR; publisher has not released a separate field definition). |
| `bp` | `VARCHAR` | 99.88% | Source attribute `bp` (VARCHAR; publisher has not released a separate field definition). |
| `e` | `VARCHAR` | 99.82% | Source attribute `e` (VARCHAR; publisher has not released a separate field definition). |
| `zip4` | `VARCHAR` | 48.73% | 4-digit ZIP+4 suffix extracted from 9/10-char upstream TABC ZIP strings (nullable). |

## Known Upstream Notes

- Upstream TABC archive includes expired historical licenses: 797 of 1,650 rows (48.3%) have `expiration_date` in the past (dating back to 2015-10-31). Filter on `license_status` / `expiration_date >= CURRENT_DATE` for currently active permits.
- Normalized 843 unhyphenated 9-digit and 3 hyphenated 10-char ZIP+4 strings into clean 5-digit `zip` + `zip4`, and nulled 1 upstream truncated 4-digit Brownsville ZIP (`'7852'`).

## License & Provenance

- **Producer:** Texas Alcoholic Beverage Commission (TABC)
- **Upstream source:** [https://data.texas.gov/dataset/TABC-License-Information/7hf9-qc9f](https://data.texas.gov/dataset/TABC-License-Information/7hf9-qc9f)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

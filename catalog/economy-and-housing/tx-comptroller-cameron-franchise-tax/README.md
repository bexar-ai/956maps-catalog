# Texas Comptroller Active Franchise Tax Entities (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/tx-comptroller-cameron-franchise-tax/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Active corporate and LLC franchise tax entities registered in Cameron County, Texas (county code 031) from the Texas Comptroller of Public Accounts, with entity type, charter date, organizational status, city, and ZIP. Taxpayer numbers, SOS file numbers, street addresses, and registered agent names stripped.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-comptroller-cameron-franchise-tax/tx-comptroller-cameron-franchise-tax.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `entity_name` | `VARCHAR` | 0.0% | Source attribute `entity_name` (VARCHAR; publisher has not released a separate field definition). |
| `entity_city` | `VARCHAR` | 0.0% | Source attribute `entity_city` (VARCHAR; publisher has not released a separate field definition). |
| `entity_state` | `VARCHAR` | 0.0% | Source attribute `entity_state` (VARCHAR; publisher has not released a separate field definition). |
| `entity_zip` | `VARCHAR` | 0.0% | Source attribute `entity_zip` (VARCHAR; publisher has not released a separate field definition). |
| `taxpayer_county_code` | `VARCHAR` | 0.0% | Source attribute `taxpayer_county_code` (VARCHAR; publisher has not released a separate field definition). |
| `taxpayer_organizational_type` | `VARCHAR` | 0.0% | Source attribute `taxpayer_organizational_type` (VARCHAR; publisher has not released a separate field definition). |
| `record_type_code` | `VARCHAR` | 0.0% | Source attribute `record_type_code` (VARCHAR; publisher has not released a separate field definition). |
| `responsibility_beginning_date` | `DATE` | 0.0% | Source attribute `responsibility_beginning_date` (VARCHAR; publisher has not released a separate field definition). |
| `sos_charter_date` | `TIMESTAMP` | 2.37% | Source attribute `sos_charter_date` (TIMESTAMP; publisher has not released a separate field definition). |
| `sos_status_date` | `DATE` | 2.37% | Source attribute `sos_status_date` (VARCHAR; publisher has not released a separate field definition). |
| `sos_status_code` | `VARCHAR` | 2.37% | Source attribute `sos_status_code` (VARCHAR; publisher has not released a separate field definition). |
| `right_to_transact_business_code` | `VARCHAR` | 0.0% | Source attribute `right_to_transact_business_code` (VARCHAR; publisher has not released a separate field definition). |
| `naics_code` | `VARCHAR` | 85.0% | 6-digit NAICS industry code (renamed from upstream Texas Open Data Portal header bug `_621111`; 85% NULL upstream). |
| `current_exempt_reason_code` | `VARCHAR` | 94.14% | Source attribute `current_exempt_reason_code` (VARCHAR; publisher has not released a separate field definition). |
| `exempt_begin_date` | `DATE` | 94.14% | Source attribute `exempt_begin_date` (VARCHAR; publisher has not released a separate field definition). |

## Known Upstream Notes

- Renamed upstream Texas Open Data Portal Socrata column `_621111` (where a data row value became the column header) to `naics_code`, and parsed `responsibility_beginning_date`, `sos_status_date`, and `exempt_begin_date` to `DATE`.
- Upstream Comptroller effective dates include future-dated `sos_charter_date` filings extending into `2027-01-01`.

## License & Provenance

- **Producer:** Texas Comptroller of Public Accounts
- **Upstream source:** [https://data.texas.gov/dataset/Active-Franchise-Tax-Permit-Holders/9cir-efmm](https://data.texas.gov/dataset/Active-Franchise-Tax-Permit-Holders/9cir-efmm)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

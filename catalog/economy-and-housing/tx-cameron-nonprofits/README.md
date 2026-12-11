# Texas Comptroller Tax-Exempt Nonprofit Organizations (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/tx-cameron-nonprofits/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Active tax-exempt nonprofit, charitable, educational, and religious organizations located in Cameron County, Texas ZIP codes (78520–78597), registered with the Texas Comptroller of Public Accounts for sales, franchise, and hotel tax exemptions. Taxpayer IDs stripped.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-nonprofits/tx-cameron-nonprofits.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `name` | `VARCHAR` | 0.0% | Source attribute `name` (VARCHAR; publisher has not released a separate field definition). |
| `address` | `VARCHAR` | 0.0% | Source attribute `address` (VARCHAR; publisher has not released a separate field definition). |
| `city` | `VARCHAR` | 0.0% | Source attribute `city` (VARCHAR; publisher has not released a separate field definition). |
| `state` | `VARCHAR` | 0.0% | Source attribute `state` (VARCHAR; publisher has not released a separate field definition). |
| `county` | `VARCHAR` | 0.0% | Source attribute `county` (VARCHAR; publisher has not released a separate field definition). |
| `zip` | `VARCHAR` | 0.0% | Source attribute `zip` (VARCHAR; publisher has not released a separate field definition). |
| `sales` | `VARCHAR` | 0.0% | Source attribute `sales` (VARCHAR; publisher has not released a separate field definition). |
| `franchise` | `VARCHAR` | 0.0% | Source attribute `franchise` (VARCHAR; publisher has not released a separate field definition). |
| `hotel` | `VARCHAR` | 0.0% | Source attribute `hotel` (VARCHAR; publisher has not released a separate field definition). |
| `zip5` | `VARCHAR` | 0.0% | Source attribute `zip5` (VARCHAR; publisher has not released a separate field definition). |

## License & Provenance

- **Producer:** Texas Comptroller of Public Accounts
- **Upstream source:** [https://data.texas.gov/dataset/Exempt-Organizations/8gur-z4cy](https://data.texas.gov/dataset/Exempt-Organizations/8gur-z4cy)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

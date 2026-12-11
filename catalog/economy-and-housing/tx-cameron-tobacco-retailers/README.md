# Texas Comptroller Active Tobacco Retailers (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/tx-cameron-tobacco-retailers/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Active cigarette and tobacco retail outlets permitted by the Texas Comptroller of Public Accounts in Cameron County, Texas, with commercial outlet name, street address, city, ZIP, permit type, and begin date. Taxpayer IDs and owner/taxpayer names stripped.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-tobacco-retailers/tx-cameron-tobacco-retailers.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `out_name` | `VARCHAR` | 0.0% | Source attribute `out_name` (VARCHAR; publisher has not released a separate field definition). |
| `address` | `VARCHAR` | 0.0% | Source attribute `address` (VARCHAR; publisher has not released a separate field definition). |
| `city` | `VARCHAR` | 0.0% | Source attribute `city` (VARCHAR; publisher has not released a separate field definition). |
| `state` | `VARCHAR` | 0.0% | Source attribute `state` (VARCHAR; publisher has not released a separate field definition). |
| `zip` | `VARCHAR` | 0.0% | Source attribute `zip` (VARCHAR; publisher has not released a separate field definition). |
| `zip_plus_four` | `VARCHAR` | 11.9% | Source attribute `zip_plus_four` (VARCHAR; publisher has not released a separate field definition). |
| `county` | `VARCHAR` | 0.0% | Source attribute `county` (VARCHAR; publisher has not released a separate field definition). |
| `loc_nr` | `VARCHAR` | 0.0% | Source attribute `loc_nr` (VARCHAR; publisher has not released a separate field definition). |
| `permit_type` | `VARCHAR` | 0.0% | Source attribute `permit_type` (VARCHAR; publisher has not released a separate field definition). |
| `permit_number` | `VARCHAR` | 0.0% | Source attribute `permit_number` (VARCHAR; publisher has not released a separate field definition). |
| `permit_begin_date` | `TIMESTAMP` | 0.0% | Source attribute `permit_begin_date` (TIMESTAMP; publisher has not released a separate field definition). |
## License & Provenance

- **Producer:** Texas Comptroller of Public Accounts
- **Upstream source:** [https://data.texas.gov/dataset/Active-Tobacco-Retailers/n4rp-ar9b](https://data.texas.gov/dataset/Active-Tobacco-Retailers/n4rp-ar9b)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

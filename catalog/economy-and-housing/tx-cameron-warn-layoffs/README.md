# Texas Workforce Commission WARN Act Layoff Notices (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/tx-cameron-warn-layoffs/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Worker Adjustment and Retraining Notification (WARN) Act mass layoff and plant closure notices filed with the Texas Workforce Commission for employers in Cameron County, Texas.

## Quick Start (DuckDB)

```sql
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-warn-layoffs/tx-cameron-warn-layoffs.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `notice_date` | `TIMESTAMP` | 0.0% | Source attribute `notice_date` (TIMESTAMP; publisher has not released a separate field definition). |
| `job_site_name` | `VARCHAR` | 0.0% | Source attribute `job_site_name` (VARCHAR; publisher has not released a separate field definition). |
| `county_name` | `VARCHAR` | 0.0% | Source attribute `county_name` (VARCHAR; publisher has not released a separate field definition). |
| `wda_name` | `VARCHAR` | 0.0% | Source attribute `wda_name` (VARCHAR; publisher has not released a separate field definition). |
| `total_layoff_number` | `BIGINT` | 0.0% | Source attribute `total_layoff_number` (BIGINT; publisher has not released a separate field definition). |
| `layoff_date` | `TIMESTAMP` | 0.0% | Source attribute `layoff_date` (TIMESTAMP; publisher has not released a separate field definition). |
| `wfdd_received_date` | `TIMESTAMP` | 0.0% | Source attribute `wfdd_received_date` (TIMESTAMP; publisher has not released a separate field definition). |
| `city_name` | `VARCHAR` | 0.0% | Source attribute `city_name` (VARCHAR; publisher has not released a separate field definition). |

## License & Provenance

- **Producer:** Texas Workforce Commission (TWC)
- **Upstream source:** [https://data.texas.gov/dataset/Worker-Adjustment-and-Retraining-Notification-WARN-/8w53-c4f6](https://data.texas.gov/dataset/Worker-Adjustment-and-Retraining-Notification-WARN-/8w53-c4f6)
- **License:** `CC0-1.0`
- **Native CRS:** `Non-spatial tabular (Cameron County AOI bbox)`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

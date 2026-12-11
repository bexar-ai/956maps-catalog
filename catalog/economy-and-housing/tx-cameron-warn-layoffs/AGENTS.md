# AGENTS.md — Texas Workforce Commission WARN Act Layoff Notices (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-warn-layoffs/tx-cameron-warn-layoffs.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-warn-layoffs/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/Worker-Adjustment-and-Retraining-Notification-WARN-/8w53-c4f6

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `city_name`, `county_name`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "notice_date", "job_site_name", "county_name", "wda_name", "total_layoff_number"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-cameron-warn-layoffs/tx-cameron-warn-layoffs.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection tx-cameron-warn-layoffs
```

# AGENTS.md — US Census Building Permits Survey (BPS) — Cameron County Residential Housing Starts (2015–2026)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-bps-cameron-permits/census-bps-cameron-permits.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-bps-cameron-permits/collection.json`
- **Upstream Source:** https://www.census.gov/construction/bps/

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County as an informational area of interest.

Potential geographic join columns: `geoid`, `county_fips`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "survey_year", "period_type", "survey_date", "state_fips", "county_fips"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-bps-cameron-permits/census-bps-cameron-permits.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection census-bps-cameron-permits
```

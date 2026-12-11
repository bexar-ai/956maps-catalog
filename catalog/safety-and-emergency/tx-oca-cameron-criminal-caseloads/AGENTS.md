# AGENTS.md — Texas OCA District & County Criminal Court Caseloads — Cameron County (2018–2026)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oca-cameron-criminal-caseloads/tx-oca-cameron-criminal-caseloads.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oca-cameron-criminal-caseloads/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/hp5g-u8vi

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County, Texas (FIPS `48061`) as an informational area of interest.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

SELECT court, year,
       sum(cases_added) AS added,
       sum(cases_disposed) AS disposed,
       round(sum(cases_disposed) * 100.0 / nullif(sum(cases_added), 0), 1) AS clearance_pct
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oca-cameron-criminal-caseloads/tx-oca-cameron-criminal-caseloads.parquet')
GROUP BY 1, 2
ORDER BY court, year;

-- Inspect sample rows
SELECT "period_granularity", "court", "county", "year", "month", "period_start_date"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oca-cameron-criminal-caseloads/tx-oca-cameron-criminal-caseloads.parquet')
LIMIT 10;
```

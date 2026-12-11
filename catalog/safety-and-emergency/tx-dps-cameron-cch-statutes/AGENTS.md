# AGENTS.md — Texas DPS Computerized Criminal History (CCH) Arrests & Convictions by Statute — Cameron County (2023–2025)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-cameron-cch-statutes/tx-dps-cameron-cch-statutes.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-cameron-cch-statutes/collection.json`
- **Upstream Source:** https://www.dps.texas.gov/section/crime-records/criminal-history-statistics

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County, Texas (FIPS `48061`) as an informational area of interest.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

SELECT record_type, statute, citation, offense_description, total_2023, total_2024, total_2025, total_3yr
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-cameron-cch-statutes/tx-dps-cameron-cch-statutes.parquet')
WHERE record_type = 'arrest'
ORDER BY total_3yr DESC
LIMIT 20;

-- Inspect sample rows
SELECT "record_type", "county", "year", "statute", "citation", "offense_code"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-cameron-cch-statutes/tx-dps-cameron-cch-statutes.parquet')
LIMIT 10;
```

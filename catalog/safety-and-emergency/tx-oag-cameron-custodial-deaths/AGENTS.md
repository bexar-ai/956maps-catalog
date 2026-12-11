# AGENTS.md — Texas OAG Custodial Deaths Report — Cameron County (2005–2025)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oag-cameron-custodial-deaths/tx-oag-cameron-custodial-deaths.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oag-cameron-custodial-deaths/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/ypvi-69jj

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County, Texas (FIPS `48061`) as an informational area of interest.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, manner_of_death, count(*) AS deaths
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oag-cameron-custodial-deaths/tx-oag-cameron-custodial-deaths.parquet')
GROUP BY 1, 2
ORDER BY deaths DESC;

-- Inspect sample rows
SELECT "record_id", "ori", "agency_name", "county", "death_date", "year"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-oag-cameron-custodial-deaths/tx-oag-cameron-custodial-deaths.parquet')
LIMIT 10;
```

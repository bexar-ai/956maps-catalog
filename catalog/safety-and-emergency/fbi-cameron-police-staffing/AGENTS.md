# AGENTS.md — FBI Police Employee Staffing (LEOKA/LEE) — Cameron County Agencies (1960–2025)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-police-staffing/fbi-cameron-police-staffing.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-police-staffing/collection.json`
- **Upstream Source:** https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County, Texas (FIPS `48061`) as an informational area of interest.

Join on `ori` + `year` to `fbi-nibrs-cameron-incidents`, `fbi-nibrs-cameron-arrests`, and `tx-dps-cameron-crime-by-agency`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, year, population, officer_ct, civilian_ct, officers_per_1k
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-police-staffing/fbi-cameron-police-staffing.parquet')
WHERE year >= 2020
ORDER BY year DESC, officer_ct DESC
LIMIT 20;

-- Inspect sample rows
SELECT "ori", "agency_name", "agency_type", "municipality", "counties", "county"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-police-staffing/fbi-cameron-police-staffing.parquet')
LIMIT 10;
```

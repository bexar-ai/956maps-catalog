# AGENTS.md — FBI NIBRS Arrests (Group A & Group B) — All Cameron County Agencies (2018–2025)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-nibrs-cameron-arrests/fbi-nibrs-cameron-arrests.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-nibrs-cameron-arrests/collection.json`
- **Upstream Source:** https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County, Texas (FIPS `48061`) as an informational area of interest.

Join Group A rows on `(ori, incident_id)` to `fbi-nibrs-cameron-incidents`.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, arrest_group, offense_name, count(*) AS arrests
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-nibrs-cameron-arrests/fbi-nibrs-cameron-arrests.parquet')
WHERE year = 2025
GROUP BY 1, 2, 3
ORDER BY arrests DESC
LIMIT 20;

-- Inspect sample rows
SELECT "ori", "agency_name", "agency_type", "municipality", "counties", "county"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-nibrs-cameron-arrests/fbi-nibrs-cameron-arrests.parquet')
LIMIT 10;
```

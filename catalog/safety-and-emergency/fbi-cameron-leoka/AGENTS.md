# AGENTS.md — FBI Law Enforcement Officers Killed and Assaulted (LEOKA) — Cameron County (1995–2025)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-leoka/fbi-cameron-leoka.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-leoka/collection.json`
- **Upstream Source:** https://cde.ucr.cjis.gov/LATEST/webapp/#/pages/downloads

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County, Texas (FIPS `48061`) as an informational area of interest.

Join on `ori` + `year` to `fbi-cameron-police-staffing` to calculate officer assault rates per 100 sworn officers.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

SELECT agency_name, year, sum(total_assaults_by_weapon) AS assaults, sum(weapon_firearm) AS firearm_assaults
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-leoka/fbi-cameron-leoka.parquet')
WHERE year >= 2020
GROUP BY 1, 2
ORDER BY year DESC, assaults DESC;

-- Inspect sample rows
SELECT "ori", "agency_name", "agency_type", "municipality", "counties", "county"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/fbi-cameron-leoka/fbi-cameron-leoka.parquet')
LIMIT 10;
```

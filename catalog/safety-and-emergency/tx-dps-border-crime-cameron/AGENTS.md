# AGENTS.md — Texas DPS Border & Peer County Crime Summary (Cameron County Benchmark)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-border-crime-cameron/tx-dps-border-crime-cameron.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-border-crime-cameron/collection.json`
- **Upstream Source:** https://data.texas.gov/dataset/2pv3-q62s

## Coordinate System & Geography

Non-spatial Parquet table (no geometry column). `extent.spatial.bbox` covers Cameron County, Texas (FIPS `48061`) as an informational area of interest.

## Tested DuckDB Recipes

```sql
INSTALL httpfs; LOAD httpfs;

SELECT year, county, is_cameron, totals_by_county
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-border-crime-cameron/tx-dps-border-crime-cameron.parquet')
ORDER BY totals_by_county DESC;

-- Inspect sample rows
SELECT "year", "county", "is_cameron", "totals_by_county"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/tx-dps-border-crime-cameron/tx-dps-border-crime-cameron.parquet')
LIMIT 10;
```

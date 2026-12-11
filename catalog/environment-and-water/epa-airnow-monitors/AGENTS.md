# AGENTS.md — EPA AirNow Ozone & PM2.5 Air Quality Monitoring Stations (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-airnow-monitors/epa-airnow-monitors.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-airnow-monitors/collection.json`
- **Upstream Source:** https://www.airnow.gov/

## Coordinate System & Geography

Native CRS is `EPSG:3857`. Check CRS units before distance/area calculations.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "AQSID", "DataSource", "Latitude", "LocalTimeString", "Longitude"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-airnow-monitors/epa-airnow-monitors.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection epa-airnow-monitors
```

# AGENTS.md — EPA National Walkability Index by Block Group (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/epa-walkability-cameron/epa-walkability-cameron.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/epa-walkability-cameron/collection.json`
- **Upstream Source:** https://www.epa.gov/smartgrowth/smart-location-mapping

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `GEOID10`, `GEOID20`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "GEOID10", "GEOID20", "STATEFP", "COUNTYFP", "TRACTCE"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/epa-walkability-cameron/epa-walkability-cameron.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection epa-walkability-cameron
```

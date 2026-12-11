# AGENTS.md — US Census LEHD LODES8 Workplace Employment by Census Block (2023, Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-lodes8-cameron-wac-2023/census-lodes8-cameron-wac-2023.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-lodes8-cameron-wac-2023/collection.json`
- **Upstream Source:** https://lehd.ces.census.gov/data/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `w_geocode`, `tract_geoid`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "w_geocode", "TRACT", "BLOCK", "AREALAND", "C000"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/census-lodes8-cameron-wac-2023/census-lodes8-cameron-wac-2023.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection census-lodes8-cameron-wac-2023
```

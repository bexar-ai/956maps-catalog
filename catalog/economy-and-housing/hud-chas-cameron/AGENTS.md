# AGENTS.md — HUD CHAS Housing Cost Burden Estimates by Census Tract (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-chas-cameron/hud-chas-cameron.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-chas-cameron/collection.json`
- **Upstream Source:** https://www.huduser.gov/portal/datasets/cp.html

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `GEOID`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "GEOID", "STATE", "STUSAB", "NAME", "COUNTY"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-chas-cameron/hud-chas-cameron.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection hud-chas-cameron
```

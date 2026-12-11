# AGENTS.md — HUD FY2026 Small Area Fair Market Rents (SAFMR) by ZIP — Brownsville-Harlingen MSA

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-safmr-cameron-2026/hud-safmr-cameron-2026.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-safmr-cameron-2026/collection.json`
- **Upstream Source:** https://www.huduser.gov/portal/datasets/fmr/smallarea/index.html

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `zip_code`, `GEOID`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "zip_code", "GEOID", "AREALAND", "AREAWATER", "hud_area_code"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-safmr-cameron-2026/hud-safmr-cameron-2026.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection hud-safmr-cameron-2026
```

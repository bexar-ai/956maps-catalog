# AGENTS.md — HUD Qualified Opportunity Zones (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-opportunity-zones-cameron/hud-opportunity-zones-cameron.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-opportunity-zones-cameron/collection.json`
- **Upstream Source:** https://opportunityzones.hud.gov/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `GEOID10`, `TRACT`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "GEOID10", "STATE", "COUNTY", "TRACT", "STUSAB"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-opportunity-zones-cameron/hud-opportunity-zones-cameron.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection hud-opportunity-zones-cameron
```

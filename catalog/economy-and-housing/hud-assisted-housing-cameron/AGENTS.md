# AGENTS.md — HUD Assisted Multifamily, Insured Multifamily, Public Housing & PHAs (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-assisted-housing-cameron/hud-assisted-housing-cameron.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-assisted-housing-cameron/collection.json`
- **Upstream Source:** https://hudgis-hud.opendata.arcgis.com/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `property_id`, `zip_code`, `hud_program`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "hud_program", "property_id", "property_name", "address", "city"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-assisted-housing-cameron/hud-assisted-housing-cameron.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection hud-assisted-housing-cameron
```

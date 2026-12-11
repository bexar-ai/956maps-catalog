# AGENTS.md — HUD Housing Choice Vouchers (Section 8) by Census Tract (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-hcv-tracts-cameron/hud-hcv-tracts-cameron.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-hcv-tracts-cameron/collection.json`
- **Upstream Source:** https://hudgis-hud.opendata.arcgis.com/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `GEOID`, `TRACT`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "GEOID", "STATE", "COUNTY", "TRACT", "HCV_PUBLIC"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-hcv-tracts-cameron/hud-hcv-tracts-cameron.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection hud-hcv-tracts-cameron
```

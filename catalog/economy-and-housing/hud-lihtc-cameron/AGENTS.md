# AGENTS.md — HUD Low-Income Housing Tax Credit (LIHTC) Properties (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-lihtc-cameron/hud-lihtc-cameron.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-lihtc-cameron/collection.json`
- **Upstream Source:** https://www.huduser.gov/portal/datasets/lihtc.html

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `HUD_ID`, `FIPS2020`, `PROJ_ZIP`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "HUD_ID", "PROJECT", "PROJ_ADD", "PROJ_CTY", "PROJ_ST"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-lihtc-cameron/hud-lihtc-cameron.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection hud-lihtc-cameron
```

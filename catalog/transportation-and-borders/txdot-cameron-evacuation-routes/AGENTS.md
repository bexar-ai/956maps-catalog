# AGENTS.md — TxDOT Designated Hurricane Evacuation Routes (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-evacuation-routes/txdot-cameron-evacuation-routes.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-evacuation-routes/collection.json`
- **Upstream Source:** https://gis-txdot.opendata.arcgis.com/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `RTE_RB_NM`, `RTE_PRFX`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "RTE_RB_NM", "ROUTE_TYPE", "MAP_LABEL", "RTE_PRFX"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-evacuation-routes/txdot-cameron-evacuation-routes.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection txdot-cameron-evacuation-routes
```

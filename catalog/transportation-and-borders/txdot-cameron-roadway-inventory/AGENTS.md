# AGENTS.md — TxDOT Roadway Inventory Network (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-roadway-inventory/txdot-cameron-roadway-inventory.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-roadway-inventory/collection.json`
- **Upstream Source:** https://gis-txdot.opendata.arcgis.com/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `RIA_RTE_ID`, `RTE_NM`, `HWY`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "REC", "RIA_RTE_ID", "RTE_GRID", "GID", "FRM_DFO"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-roadway-inventory/txdot-cameron-roadway-inventory.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection txdot-cameron-roadway-inventory
```

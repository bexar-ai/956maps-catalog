# AGENTS.md — TxDOT Annual Average Daily Traffic (AADT) Counts (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-aadt-traffic/txdot-cameron-aadt-traffic.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-aadt-traffic/collection.json`
- **Upstream Source:** https://gis-txdot.opendata.arcgis.com/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `TRK_ID`, `T_FLAG`, `CNTY_NM`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "DIST_NBR", "DIST_NM", "CNTY_NBR", "CNTY_NM", "TRFC_STATN_ID"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-aadt-traffic/txdot-cameron-aadt-traffic.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection txdot-cameron-aadt-traffic
```

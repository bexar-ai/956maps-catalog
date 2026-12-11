# AGENTS.md — TxDOT National Bridge Inventory — SNBI (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-bridges-snbi/txdot-cameron-bridges-snbi.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-bridges-snbi/collection.json`
- **Upstream Source:** https://gis-txdot.opendata.arcgis.com/

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `BRIDGE_ID`, `TXDOT_CNTY_DESC`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "ID01_BRDG_NBR", "ID02_BRDG_NM", "ID03_PREV_BRDG_NBR", "FACLTY_CARRD_BY_STRUC", "FEAT_CROSSED"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-bridges-snbi/txdot-cameron-bridges-snbi.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection txdot-cameron-bridges-snbi
```

## Units & Date Notes

- All 14 inspection/rating/posting date columns are UTC `TIMESTAMPTZ` (sentinels nulled).
- SNBI geometry dimensions (`G02_TOT_BRDG_LNGTH`, `G05_BRDG_WDTH_OUT_OUT`, `G13_MAX_BRDG_HGHT`) are in **feet** (`999.0` width and `99.0` height represent SNBI max-code caps).

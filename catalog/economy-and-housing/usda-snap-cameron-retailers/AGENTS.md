# AGENTS.md — USDA FNS SNAP-Authorized Food Retailers (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/usda-snap-cameron-retailers/usda-snap-cameron-retailers.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/usda-snap-cameron-retailers/collection.json`
- **Upstream Source:** https://www.fns.usda.gov/snap/retailer-locator

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `Record_ID`, `Zip5`, `City`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Record_ID", "Store_Name", "Store_Street_Address", "Additonal_Address", "City"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/usda-snap-cameron-retailers/usda-snap-cameron-retailers.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection usda-snap-cameron-retailers
```

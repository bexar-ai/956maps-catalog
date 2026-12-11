# AGENTS.md — Texas OAG / TWDB Colonias Boundaries & Infrastructure Classification (2020, Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-oag-colonias-2020/tx-oag-colonias-2020.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-oag-colonias-2020/collection.json`
- **Upstream Source:** https://www.texasattorneygeneral.gov/divisions/colonias-prevention

## Coordinate System & Geography

Native CRS is `EPSG:4326`. Units are decimal degrees (reproject to `EPSG:2279` or `EPSG:32614` before computing areas or distances).

Potential geographic join columns: `TWDB_ID`, `NAME`, `COLOR_CLAS`.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "AREA", "PERIMETER", "COL_ALL2_", "COL_ALL2_I", "MNUMBER"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/tx-oag-colonias-2020/tx-oag-colonias-2020.parquet')
LIMIT 10;
```

## Production Command

```bash
uv run --python 3.13 tools/ingest_one.py --collection tx-oag-colonias-2020
```

# AGENTS.md — EPA EJScreen v2.32 Environmental Justice Indicators by Block Group (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-ejscreen-v232/epa-ejscreen-v232.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-ejscreen-v232/collection.json`
- **Upstream Source:** https://services2.arcgis.com/w4yiQqB14ZaAGzJq/arcgis/rest/services/EJScreen_US_Percentiles_Block_Group_gdb_V_2.32_(Parent)_view/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "ID", "STATE_NAME", "ST_ABBREV", "CNTY_NAME", "REGION"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-ejscreen-v232/epa-ejscreen-v232.parquet')
LIMIT 10;
```

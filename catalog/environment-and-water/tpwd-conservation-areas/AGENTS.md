# AGENTS.md — TPWD Conservation Opportunity Areas (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tpwd-conservation-areas/tpwd-conservation-areas.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/tpwd-conservation-areas/collection.json`
- **Upstream Source:** https://tpwd.texas.gov/gis/

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Veg_ID", "Descriptive_Landcover", "Habitat_Name", "HUC12", "Restoration_Intensity"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/tpwd-conservation-areas/tpwd-conservation-areas.parquet')
LIMIT 10;
```

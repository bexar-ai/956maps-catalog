# AGENTS.md — USGS PAD-US Protected Areas Database (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-padus-protected-areas/usgs-padus-protected-areas.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-padus-protected-areas/collection.json`
- **Upstream Source:** https://www.usgs.gov/programs/gap-analysis-project/science/pad-us-data-overview

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Category", "FeatClass", "Unit_Nm", "Pub_Access", "GAP_Sts"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-padus-protected-areas/usgs-padus-protected-areas.parquet')
LIMIT 10;
```

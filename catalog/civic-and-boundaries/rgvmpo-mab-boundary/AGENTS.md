# AGENTS.md — RGVMPO Metropolitan Area Boundary (MAB)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/rgvmpo-mab-boundary/rgvmpo-mab-boundary.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/rgvmpo-mab-boundary/collection.json`
- **Upstream Source:** https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/RGV_MAB/FeatureServer/13

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Id", "ETL_JOB_ID", "MPO_NBR", "MPO_NM", "Sq_mi"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/rgvmpo-mab-boundary/rgvmpo-mab-boundary.parquet')
LIMIT 10;
```

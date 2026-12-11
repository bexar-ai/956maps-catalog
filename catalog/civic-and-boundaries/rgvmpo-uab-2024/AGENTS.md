# AGENTS.md — RGVMPO 2024 Adjusted Urbanized Area Boundaries (UAB)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/rgvmpo-uab-2024/rgvmpo-uab-2024.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/rgvmpo-uab-2024/collection.json`
- **Upstream Source:** https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/2024_RGV_UAB/FeatureServer/27

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "UZA_NM", "UZA_NBR", "FIPS_UZA_C", "UZA_TYPE", "POP2020"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/rgvmpo-uab-2024/rgvmpo-uab-2024.parquet')
LIMIT 10;
```

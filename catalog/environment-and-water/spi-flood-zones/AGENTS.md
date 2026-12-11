# AGENTS.md — City of South Padre Island Coastal FEMA Flood Hazard Zones

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/spi-flood-zones/spi-flood-zones.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/spi-flood-zones/collection.json`
- **Upstream Source:** https://services6.arcgis.com/TA3XSF3CMBs0MVja/arcgis/rest/services/Map10_15_2_WFL1/FeatureServer/10

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "DFIRM_ID", "FLD_ZONE", "V_DATUM"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/spi-flood-zones/spi-flood-zones.parquet')
LIMIT 10;
```

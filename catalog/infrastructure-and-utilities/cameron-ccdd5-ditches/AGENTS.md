# AGENTS.md — Cameron County Drainage District No. 5 (CCDD5) Drain Ditches

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-ccdd5-ditches/cameron-ccdd5-ditches.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-ccdd5-ditches/collection.json`
- **Upstream Source:** https://services5.arcgis.com/5A9HH2gIluoS4N59/arcgis/rest/services/CCDD5_District_Map_WFL1/FeatureServer/2

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Id", "Entities", "Name", "Length"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-ccdd5-ditches/cameron-ccdd5-ditches.parquet')
LIMIT 10;
```

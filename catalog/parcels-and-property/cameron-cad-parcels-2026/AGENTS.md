# AGENTS.md — Cameron County Appraisal District (CCAD) Parcels (Sept 2026)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/parcels-and-property/cameron-cad-parcels-2026/cameron-cad-parcels-2026.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/parcels-and-property/cameron-cad-parcels-2026/collection.json`
- **Upstream Source:** https://cobgis.brownsvilletx.gov/arcgis/rest/services/Hosted/CameronCAD_Parcels_Sep2026/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "multown", "lndhs", "pid", "subcode", "situsno"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/cameron-cad-parcels-2026/cameron-cad-parcels-2026.parquet')
LIMIT 10;
```

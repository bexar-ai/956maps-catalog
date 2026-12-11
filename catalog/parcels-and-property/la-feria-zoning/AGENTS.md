# AGENTS.md — City of La Feria Official Zoning Districts

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/parcels-and-property/la-feria-zoning/la-feria-zoning.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/parcels-and-property/la-feria-zoning/collection.json`
- **Upstream Source:** https://services3.arcgis.com/xPqNkiqiM7mnZAQv/arcgis/rest/services/LA_FERIA_ZONING_DISTRICTS_VIEW/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "ZONE", "DISTRICT", "GEO_ID", "PROP_ID", "pYear"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/la-feria-zoning/la-feria-zoning.parquet')
LIMIT 10;
```

# AGENTS.md — City of La Feria 1-Mile Extraterritorial Jurisdiction (ETJ)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/la-feria-etj/la-feria-etj.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/la-feria-etj/collection.json`
- **Upstream Source:** https://services3.arcgis.com/xPqNkiqiM7mnZAQv/arcgis/rest/services/LA_FERIA_ETJ_1_MILE_VIEW/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "CITY", "BUFF_DIST", "ORIG_FID"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/la-feria-etj/la-feria-etj.parquet')
LIMIT 10;
```

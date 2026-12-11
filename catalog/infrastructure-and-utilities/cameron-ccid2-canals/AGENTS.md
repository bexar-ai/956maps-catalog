# AGENTS.md — Cameron County Irrigation District No. 2 (CCID2) Canal Infrastructure

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-ccid2-canals/cameron-ccid2-canals.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-ccid2-canals/collection.json`
- **Upstream Source:** https://services1.arcgis.com/Po4Ovr1TE8RGH4jw/arcgis/rest/services/CCID2_Infrastructure_May_2023/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "FID", "DIAM_IN", "DISTRICT", "NAME", "TYPE"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-ccid2-canals/cameron-ccid2-canals.parquet')
LIMIT 10;
```

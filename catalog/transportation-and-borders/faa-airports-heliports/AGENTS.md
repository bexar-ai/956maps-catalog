# AGENTS.md — FAA Airports & Heliports (BRO, HRL, PIL, USCG SPI & Medical Heliports — Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/faa-airports-heliports/faa-airports-heliports.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/faa-airports-heliports/collection.json`
- **Upstream Source:** https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/US_Airport/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Units & Caveats

`ELEVATION` is airfield elevation in **feet above mean sea level (ft MSL)**.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "GLOBAL_ID", "IDENT", "NAME", "LATITUDE", "LONGITUDE"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/faa-airports-heliports/faa-airports-heliports.parquet')
LIMIT 10;
```

# AGENTS.md — EPA FRS All Regulated Facilities — Air, NPDES, TRI, RCRA, Superfund & Brownfields (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-frs-regulated-facilities/epa-frs-regulated-facilities.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-frs-regulated-facilities/collection.json`
- **Upstream Source:** https://geodata.epa.gov/arcgis/rest/services/OEI/FRS_INTERESTS/MapServer/8

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "REGISTRY_ID", "PRIMARY_NAME", "LOCATION_ADDRESS", "CITY_NAME", "COUNTY_NAME"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-frs-regulated-facilities/epa-frs-regulated-facilities.parquet')
LIMIT 10;
```

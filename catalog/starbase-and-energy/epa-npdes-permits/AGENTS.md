# AGENTS.md — EPA FRS NPDES Wastewater Permits & Outfalls — Starbase, SpaceX, LNG & Port of Brownsville

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/epa-npdes-permits/epa-npdes-permits.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/epa-npdes-permits/collection.json`
- **Upstream Source:** https://geodata.epa.gov/arcgis/rest/services/OEI/FRS_INTERESTS/MapServer/11

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "REGISTRY_ID", "PRIMARY_NAME", "LOCATION_ADDRESS", "CITY_NAME", "COUNTY_NAME"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/epa-npdes-permits/epa-npdes-permits.parquet')
LIMIT 10;
```

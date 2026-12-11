# AGENTS.md — Texas RRC Oil & Gas Wells (Cameron County — with Orphan & Injection Flags)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/rrc-oil-gas-wells/rrc-oil-gas-wells.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/rrc-oil-gas-wells/collection.json`
- **Upstream Source:** https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/1

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "UNIQID", "API", "GIS_API5", "GIS_WELL_NUMBER", "SYMNUM"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/rrc-oil-gas-wells/rrc-oil-gas-wells.parquet')
LIMIT 10;
```

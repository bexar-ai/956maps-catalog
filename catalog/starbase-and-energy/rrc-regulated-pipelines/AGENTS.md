# AGENTS.md — Texas RRC Regulated Oil & Gas Pipelines (Cameron County — Valley Crossing & Whistler)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/rrc-regulated-pipelines/rrc-regulated-pipelines.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/starbase-and-energy/rrc-regulated-pipelines/collection.json`
- **Upstream Source:** https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/12

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Units & Caveats

`DIAMETER` is nominal pipe diameter in **inches**; `T4PERMIT_MILES` is permitted pipeline length in **miles**.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "OPERATOR", "COMMODITY_DESCRIPTION", "SYSTEM_NAME", "SUBSYSTEM_NAME", "DIAMETER"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/rrc-regulated-pipelines/rrc-regulated-pipelines.parquet')
LIMIT 10;
```

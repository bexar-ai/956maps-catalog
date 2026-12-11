# AGENTS.md — BTS NTAD North American Rail Network (Union Pacific, CPKC & Port of Brownsville BRG)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-rail-network/bts-rail-network.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-rail-network/collection.json`
- **Upstream Source:** https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_North_American_Rail_Network_Lines/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Units & Caveats

`MILES` is segment track length in **miles**.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "FRAARCID", "FRFRANODE", "TOFRANODE", "STFIPS", "CNTYFIPS"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-rail-network/bts-rail-network.parquet')
LIMIT 10;
```

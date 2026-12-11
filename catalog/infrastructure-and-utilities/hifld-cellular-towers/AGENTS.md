# AGENTS.md — HIFLD / FCC Cellular Communications Towers (Cameron County)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/hifld-cellular-towers/hifld-cellular-towers.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/hifld-cellular-towers/collection.json`
- **Upstream Source:** https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/Cellular_Towers_in_the_United_States/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "UniqSysID", "Licensee", "Callsign", "LocNum", "LatDeg"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/hifld-cellular-towers/hifld-cellular-towers.parquet')
LIMIT 10;
```

## Units & Coverage Notes

- `SupStruc` and `AllStruc` structure heights are in **meters** (FCC ASR).
- 7 of 45 towers fall in adjacent Willacy/Hidalgo counties.

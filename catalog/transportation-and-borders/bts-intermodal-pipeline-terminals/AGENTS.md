# AGENTS.md — BTS NTAD Intermodal Pipeline Terminals (Cameron County Energy Logistics)

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-intermodal-pipeline-terminals/bts-intermodal-pipeline-terminals.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-intermodal-pipeline-terminals/collection.json`
- **Upstream Source:** https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_Intermodal_Freight_Facilities_Pipeline_Terminals/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "TERM_ID", "IRS_ID", "HIFLD_ID", "COMP_NAME", "TERM_NAME"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-intermodal-pipeline-terminals/bts-intermodal-pipeline-terminals.parquet')
LIMIT 10;
```

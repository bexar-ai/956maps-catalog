# AGENTS.md — South Padre Island Tax Increment Reinvestment Zone (TIRZ) Parcels

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/spi-tirz/spi-tirz.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/economy-and-housing/spi-tirz/collection.json`
- **Upstream Source:** https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/SPI_TIRZ_MASTER_WFL1/FeatureServer/0

## Coordinate System & Geography

Stored in `EPSG:4326` (WGS84 decimal degrees) with GeoParquet 1.1 `bbox` covering struct and Hilbert spatial ordering. Reproject to `EPSG:2279` (NAD83 / Texas South US survey feet) or `EPSG:32614` (UTM 14N meters) before computing areas or distances.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Join_Count", "TARGET_FID", "GEO_ID", "PROP_ID", "pYear"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/spi-tirz/spi-tirz.parquet')
LIMIT 10;
```

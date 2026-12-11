# AGENTS.md — Brownsville PUB Resaca Water Quality Monitoring Samples

## Access

- **Data URL:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/bpub-resaca-water-quality/bpub-resaca-water-quality.parquet`
- **STAC Collection:** `https://data.source.coop/isaaccorley/956maps/environment-and-water/bpub-resaca-water-quality/collection.json`
- **Upstream Source:** https://services1.arcgis.com/RCeKzom3YjVSzLle/arcgis/rest/services/Resaca_Water_Quality_Samples_Final/FeatureServer/0

## Coordinate System & Geography

Stored in WGS84 (`EPSG:4326`, decimal degrees) with Hilbert spatial ordering and GeoParquet 1.1 `bbox` covering column (`ROW_GROUP_SIZE=8192`). Reproject to `EPSG:2279` (NAD83 / Texas South, US survey feet) or `EPSG:32614` (UTM Zone 14N, meters) before computing areas or distances.

Inspect `table:columns` in `collection.json` for join keys with sibling collections.

## CRITICAL: Upstream BPUB Column-Header Shift

Do **NOT** trust raw water-quality column names blindly — BPUB's upstream ArcGIS layer has a shapefile header-truncation column shift:

- `Secchi_Dep` = **Specific Conductance (µS/cm)** (`2400–3821`), NOT Secchi depth; actual **Secchi depth (cm)** is in `Secchi_D_1` (`32.5–52.5`).
- `E_Coli__MP` = **Nitrate/Ammonia (mg/L)** (`<0.290`), NOT E. coli; actual **E. coli (MPN/100 mL)** is in `E_Coli___1` (`1986.3`, `>2419.6`).
- `DO` = dissolved oxygen (mg/L), `DO_1` = dissolved oxygen (% saturation).
- `VSS__mg_L_` = actual **TSS (mg/L)**, `VSS__mg_L1` = actual **VSS (mg/L)** (`TSS__mg_L_` holds ~0.66).
- `Alkalinity` = **Total Hardness**, `Alkalini_1` = actual **Alkalinity**.
- `Date` = month name (e.g., `"March"`), `Field5` = day of month, `Year` = `2016`–`2018` (250 samples across 10 sites).
- Values in string water-quality columns include left/right-censored tokens (`<0.290`, `>2419.6`); strip `<`/`>` or track censor flags before casting to numeric.

## Tested DuckDB Recipes

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect sample records
SELECT "Location", "Site_Name", "Sample_ID", "Date", "Field5"
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/bpub-resaca-water-quality/bpub-resaca-water-quality.parquet')
LIMIT 10;
```

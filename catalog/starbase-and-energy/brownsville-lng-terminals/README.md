# Port of Brownsville LNG Export Terminals (FERC / EIA)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/brownsville-lng-terminals/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

All three FERC-approved Brownsville Ship Channel liquefied natural gas (LNG) export terminal sites in Cameron County: Rio Grande LNG (NextDecade, 3.6 Bcf/d, $15B active Phase 1 construction), Texas LNG Brownsville (0.55 Bcf/d), and Annova LNG Brownsville (0.9 Bcf/d, paused/cancelled).

## Units & Domain Notes

`Capacity_B` is peak liquefaction/export capacity in **billion cubic feet per day (Bcf/d)**; `Cost_Billi` is estimated project capital cost in **USD billions**.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/brownsville-lng-terminals/brownsville-lng-terminals.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Type` | `VARCHAR` | 0.0% | Source attribute `Type` (VARCHAR; publisher has not released a separate field definition). |
| `Country` | `VARCHAR` | 0.0% | Source attribute `Country` (VARCHAR; publisher has not released a separate field definition). |
| `Location` | `VARCHAR` | 0.0% | Source attribute `Location` (VARCHAR; publisher has not released a separate field definition). |
| `State` | `VARCHAR` | 0.0% | Source attribute `State` (VARCHAR; publisher has not released a separate field definition). |
| `Capacity_B` | `DOUBLE` | 0.0% | Export capacity in **billion cubic feet per day (Bcf/d)**. |
| `Operator` | `VARCHAR` | 0.0% | LNG project developer / operator company. |
| `Trains` | `INTEGER` | 100.0% | Source attribute `Trains` (VARCHAR; publisher has not released a separate field definition). |
| `Status` | `VARCHAR` | 0.0% | Source attribute `Status` (VARCHAR; publisher has not released a separate field definition). |
| `Cost_Billi` | `BIGINT` | 0.0% | Estimated project capital cost in **USD billions**. |
| `Dollars_To` | `DOUBLE` | 0.0% | Source attribute `Dollars_To` (DOUBLE; publisher has not released a separate field definition). |
| `Latitude` | `DOUBLE` | 0.0% | Source attribute `Latitude` (DOUBLE; publisher has not released a separate field definition). |
| `Longitude` | `DOUBLE` | 0.0% | Source attribute `Longitude` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream EIA/FERC North American LNG snapshot misspelled `Operator` as `'Rio Grand LNG - NextDecade'` (corrected to `'Rio Grande LNG - NextDecade'`) and carried stale project `Status` strings (aligned to current verified status: Rio Grande LNG under Phase 1 construction, Texas LNG approved/pre-FID, Annova LNG paused/canceled in March 2021).
- Upstream `Cost_Billi = 0` and `Dollars_To = 0.0` on Texas LNG Brownsville reflect unreported cost estimates in the source EIA layer.

## License & Provenance

- **Producer:** FERC / EIA (North American LNG Terminals)
- **Upstream source:** [https://services.arcgis.com/jDGuO8tYggdCCnUJ/arcgis/rest/services/Existing_and_Proposed_North_American_LNG_Import_and_Export_Terminals/FeatureServer/0](https://services.arcgis.com/jDGuO8tYggdCCnUJ/arcgis/rest/services/Existing_and_Proposed_North_American_LNG_Import_and_Export_Terminals/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `3`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

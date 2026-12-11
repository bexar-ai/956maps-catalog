# Cameron County Wind Turbines

**[Open in data browser](https://956maps.com/#/starbase-and-energy/cameron-wind-turbines/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

260 wind turbine point locations across Cameron County (Los Vientos, San Roman, Magic Valley, Cameron Wind, Palmas Altas areas).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/cameron-wind-turbines/cameron-wind-turbines.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Address` | `VARCHAR` | 8.08% | Source attribute `Address` (VARCHAR; publisher has not released a separate field definition). |
| `addchanged` | `VARCHAR` | 80.0% | Source attribute `addchanged` (VARCHAR; publisher has not released a separate field definition). |
| `Alt_Addres` | `INTEGER` | 100.0% | Source attribute `Alt_Addres` (VARCHAR; publisher has not released a separate field definition). |
| `Lot_` | `VARCHAR` | 56.15% | Source attribute `Lot_` (VARCHAR; publisher has not released a separate field definition). |
| `Block_` | `VARCHAR` | 16.15% | Source attribute `Block_` (VARCHAR; publisher has not released a separate field definition). |
| `Subdivisio` | `VARCHAR` | 16.15% | Source attribute `Subdivisio` (VARCHAR; publisher has not released a separate field definition). |
| `Comment` | `VARCHAR` | 21.15% | Source attribute `Comment` (VARCHAR; publisher has not released a separate field definition). |
| `HouseDescr` | `VARCHAR` | 99.62% | Source attribute `HouseDescr` (VARCHAR; publisher has not released a separate field definition). |
| `City_Post_` | `VARCHAR` | 8.08% | Source attribute `City_Post_` (VARCHAR; publisher has not released a separate field definition). |
| `Zipcode` | `VARCHAR` | 8.08% | Source attribute `Zipcode` (BIGINT; publisher has not released a separate field definition). |
| `TAXID` | `VARCHAR` | 12.31% | Source attribute `TAXID` (VARCHAR; publisher has not released a separate field definition). |
| `LONGITUDE_` | `DOUBLE` | 0.0% | Source attribute `LONGITUDE_` (DOUBLE; publisher has not released a separate field definition). |
| `LATITUDE_Y` | `DOUBLE` | 0.0% | Source attribute `LATITUDE_Y` (DOUBLE; publisher has not released a separate field definition). |
| `Struc_type` | `VARCHAR` | 8.08% | Source attribute `Struc_type` (VARCHAR; publisher has not released a separate field definition). |
| `COMMUNITY` | `VARCHAR` | 8.08% | Source attribute `COMMUNITY` (VARCHAR; publisher has not released a separate field definition). |
| `ST_NUM` | `VARCHAR` | 8.08% | Source attribute `ST_NUM` (VARCHAR; publisher has not released a separate field definition). |
| `NEWSTNAME` | `VARCHAR` | 8.08% | Source attribute `NEWSTNAME` (VARCHAR; publisher has not released a separate field definition). |
| `NEWSTTYPE` | `VARCHAR` | 49.62% | Source attribute `NEWSTTYPE` (VARCHAR; publisher has not released a separate field definition). |
| `PREDIR` | `VARCHAR` | 97.31% | Source attribute `PREDIR` (VARCHAR; publisher has not released a separate field definition). |
| `SUF_DIR` | `INTEGER` | 100.0% | Source attribute `SUF_DIR` (VARCHAR; publisher has not released a separate field definition). |
| `UNIT` | `VARCHAR` | 43.08% | Source attribute `UNIT` (VARCHAR; publisher has not released a separate field definition). |
| `GOOGLE_LIN` | `VARCHAR` | 8.08% | Source attribute `GOOGLE_LIN` (VARCHAR; publisher has not released a separate field definition). |
| `created_da` | `DOUBLE` | 100.0% | Source attribute `created_da` (INTEGER; publisher has not released a separate field definition). |
| `last_edi_1` | `DOUBLE` | 100.0% | Source attribute `last_edi_1` (INTEGER; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- `Zipcode` was converted from integer to 5-character `VARCHAR` with `0` placeholders (21 rows) mapped to `NULL`, and internal staff username columns (`created_us`/`last_edite`) were dropped.

## License & Provenance

- **Producer:** Cameron County CCDOT GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/WIND_TURBINE/FeatureServer/0](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/WIND_TURBINE/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `260`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

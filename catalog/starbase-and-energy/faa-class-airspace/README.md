# FAA Class Airspace Boundaries (Cameron County — BRO & HRL Controlled Airspace)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/faa-class-airspace/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

FAA controlled Class Airspace polygons covering Brownsville/South Padre Island International Airport (BRO Class D/E) and Valley International Airport Harlingen (HRL Class C/E) over Cameron County. Note: FAA Special Use Airspace contains 0 permanent static polygons in Cameron County because SpaceX Starbase launch closures are issued dynamically as FAA TFRs/NOTAMs.

## Units & Domain Notes

`LOWER_VAL` and `UPPER_VAL` altitude floors/ceilings are reported in **feet** (`LOWER_UOM`/`UPPER_UOM`, typically MSL or SFC).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-class-airspace/faa-class-airspace.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `GLOBAL_ID` | `VARCHAR` | 0.0% | Source attribute `GLOBAL_ID` (VARCHAR; publisher has not released a separate field definition). |
| `IDENT` | `VARCHAR` | 35.29% | Source attribute `IDENT` (VARCHAR; publisher has not released a separate field definition). |
| `ICAO_ID` | `VARCHAR` | 47.06% | Source attribute `ICAO_ID` (VARCHAR; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `UPPER_DESC` | `VARCHAR` | 0.0% | Source attribute `UPPER_DESC` (VARCHAR; publisher has not released a separate field definition). |
| `UPPER_VAL` | `BIGINT` | 41.18% | Airspace ceiling altitude value (`NULL` = FAA `-9998` up to overlying airspace; check `UPPER_UOM`: `FT` feet or `FL` flight levels, e.g., `600 FL` = 60,000 ft). |
| `UPPER_UOM` | `VARCHAR` | 41.18% | Source attribute `UPPER_UOM` (VARCHAR; publisher has not released a separate field definition). |
| `UPPER_CODE` | `VARCHAR` | 41.18% | Source attribute `UPPER_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `LOWER_DESC` | `DOUBLE` | 100.0% | Source attribute `LOWER_DESC` (INTEGER; publisher has not released a separate field definition). |
| `LOWER_VAL` | `BIGINT` | 0.0% | Airspace floor altitude value (check `LOWER_UOM`: typically `FT` feet). |
| `LOWER_UOM` | `VARCHAR` | 0.0% | Source attribute `LOWER_UOM` (VARCHAR; publisher has not released a separate field definition). |
| `LOWER_CODE` | `VARCHAR` | 0.0% | Source attribute `LOWER_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `TYPE_CODE` | `VARCHAR` | 0.0% | Source attribute `TYPE_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `LOCAL_TYPE` | `VARCHAR` | 17.65% | Source attribute `LOCAL_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `CLASS` | `VARCHAR` | 5.88% | Source attribute `CLASS` (VARCHAR; publisher has not released a separate field definition). |
| `MIL_CODE` | `VARCHAR` | 0.0% | Source attribute `MIL_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `COMM_NAME` | `VARCHAR` | 88.24% | Source attribute `COMM_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `LEVEL_` | `VARCHAR` | 0.0% | LEVEL (source field `LEVEL_`). |
| `SECTOR` | `VARCHAR` | 88.24% | Source attribute `SECTOR` (VARCHAR; publisher has not released a separate field definition). |
| `ONSHORE` | `VARCHAR` | 17.65% | Source attribute `ONSHORE` (VARCHAR; publisher has not released a separate field definition). |
| `EXCLUSION` | `VARCHAR` | 11.76% | Source attribute `EXCLUSION` (VARCHAR; publisher has not released a separate field definition). |
| `WKHR_CODE` | `VARCHAR` | 0.0% | Source attribute `WKHR_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `WKHR_RMK` | `VARCHAR` | 35.29% | Source attribute `WKHR_RMK` (VARCHAR; publisher has not released a separate field definition). |
| `DST` | `DOUBLE` | 100.0% | Source attribute `DST` (INTEGER; publisher has not released a separate field definition). |
| `GMTOFFSET` | `DOUBLE` | 100.0% | Source attribute `GMTOFFSET` (INTEGER; publisher has not released a separate field definition). |
| `CONT_AGENT` | `VARCHAR` | 82.35% | Source attribute `CONT_AGENT` (VARCHAR; publisher has not released a separate field definition). |
| `CITY` | `VARCHAR` | 23.53% | Source attribute `CITY` (VARCHAR; publisher has not released a separate field definition). |
| `STATE` | `VARCHAR` | 23.53% | Source attribute `STATE` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTRY` | `DOUBLE` | 100.0% | Source attribute `COUNTRY` (INTEGER; publisher has not released a separate field definition). |
| `ADHP_ID` | `VARCHAR` | 35.29% | Source attribute `ADHP_ID` (VARCHAR; publisher has not released a separate field definition). |
| `US_HIGH` | `BIGINT` | 0.0% | Source attribute `US_HIGH` (BIGINT; publisher has not released a separate field definition). |
| `AK_HIGH` | `BIGINT` | 0.0% | Source attribute `AK_HIGH` (BIGINT; publisher has not released a separate field definition). |
| `AK_LOW` | `BIGINT` | 0.0% | Source attribute `AK_LOW` (BIGINT; publisher has not released a separate field definition). |
| `US_LOW` | `BIGINT` | 0.0% | Source attribute `US_LOW` (BIGINT; publisher has not released a separate field definition). |
| `US_AREA` | `BIGINT` | 0.0% | Source attribute `US_AREA` (BIGINT; publisher has not released a separate field definition). |
| `PACIFIC` | `BIGINT` | 0.0% | Source attribute `PACIFIC` (BIGINT; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Stringified `'nan'` values across 15 columns were converted to `NULL`, and FAA `-9998` sentinel values in `UPPER_VAL` (7 of 17 rows, indicating *up to but not including overlying airspace*) were converted to `NULL`.
- **Vertical unit note:** `LOWER_VAL` and `UPPER_VAL` are in **feet** (`FT`) for Class C/D/E rows, EXCEPT Contiguous U.S. Class A where `UPPER_VAL = 600` is in **Flight Levels** (`UPPER_UOM = 'FL'`, equivalent to `60,000 ft`) alongside `LOWER_VAL = 18000` ft. Always check `LOWER_UOM` and `UPPER_UOM`.

## License & Provenance

- **Producer:** Federal Aviation Administration (FAA ADDS)
- **Upstream source:** [https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/Class_Airspace/FeatureServer/0](https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/Class_Airspace/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `17`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

# HIFLD Electric Power Substations (Cameron County ERCOT Grid Nodes)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/hifld-substations/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Electric power transmission and distribution substations across Cameron County for ERCOT grid interconnection, utility reliability, and industrial/data center power siting analysis.

## Units & Domain Notes

`MAX_VOLT` and `MIN_VOLT` are substation voltages in **kilovolts (kV)** (`-999999` = unknown upstream).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/hifld-substations/hifld-substations.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `ID` | `VARCHAR` | 0.0% | Source attribute `ID` (VARCHAR; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `CITY` | `VARCHAR` | 0.0% | Source attribute `CITY` (VARCHAR; publisher has not released a separate field definition). |
| `STATE` | `VARCHAR` | 0.0% | Source attribute `STATE` (VARCHAR; publisher has not released a separate field definition). |
| `ZIP` | `VARCHAR` | 0.0% | Source attribute `ZIP` (VARCHAR; publisher has not released a separate field definition). |
| `TYPE` | `VARCHAR` | 0.0% | Source attribute `TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `STATUS` | `VARCHAR` | 0.0% | Source attribute `STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTY` | `VARCHAR` | 0.0% | Source attribute `COUNTY` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTYFIPS` | `VARCHAR` | 0.0% | Source attribute `COUNTYFIPS` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTRY` | `VARCHAR` | 0.0% | Source attribute `COUNTRY` (VARCHAR; publisher has not released a separate field definition). |
| `LATITUDE` | `DOUBLE` | 0.0% | Source attribute `LATITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `LONGITUDE` | `DOUBLE` | 0.0% | Source attribute `LONGITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `NAICS_CODE` | `VARCHAR` | 0.0% | Source attribute `NAICS_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `NAICS_DESC` | `VARCHAR` | 0.0% | Source attribute `NAICS_DESC` (VARCHAR; publisher has not released a separate field definition). |
| `SOURCE` | `VARCHAR` | 0.0% | Source attribute `SOURCE` (VARCHAR; publisher has not released a separate field definition). |
| `SOURCEDATE` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `SOURCEDATE` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `VAL_METHOD` | `VARCHAR` | 0.0% | Source attribute `VAL_METHOD` (VARCHAR; publisher has not released a separate field definition). |
| `VAL_DATE` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `VAL_DATE` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `LINES` | `BIGINT` | 0.0% | Source attribute `LINES` (BIGINT; publisher has not released a separate field definition). |
| `MAX_VOLT` | `BIGINT` | 1.72% | Source attribute `MAX_VOLT` (BIGINT; publisher has not released a separate field definition). |
| `MIN_VOLT` | `BIGINT` | 5.17% | Source attribute `MIN_VOLT` (BIGINT; publisher has not released a separate field definition). |
| `MAX_INFER` | `VARCHAR` | 0.0% | Source attribute `MAX_INFER` (VARCHAR; publisher has not released a separate field definition). |
| `MIN_INFER` | `VARCHAR` | 0.0% | Source attribute `MIN_INFER` (VARCHAR; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- HIFLD `-999999` unknown-voltage sentinels in `MIN_VOLT` (3 rows) and `MAX_VOLT` (1 row) were converted to `NULL`.
- One upstream substation (`UNKNOWN308200`) carries inverted voltage bounds (`MIN_VOLT = 138 > MAX_VOLT = 69`). Upstream HIFLD `SOURCEDATE` vintage is 2017–2019, and 9 of 58 substations fall just outside Cameron County.

## License & Provenance

- **Producer:** DHS HIFLD (Public Open Data Mirror)
- **Upstream source:** [https://services6.arcgis.com/OO2s4OoyCZkYJ6oE/arcgis/rest/services/Substations/FeatureServer/0](https://services6.arcgis.com/OO2s4OoyCZkYJ6oE/arcgis/rest/services/Substations/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `58`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

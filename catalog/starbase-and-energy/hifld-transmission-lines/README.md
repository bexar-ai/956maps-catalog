# HIFLD / ORNL Electric Power Transmission Lines (ERCOT Grid — Cameron County)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/hifld-transmission-lines/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

High-voltage electric power transmission lines (69 kV to 345 kV) across Cameron County connecting ERCOT wind/solar farms, Silas Ray plant, Brownsville Public Utilities Board, AEP Texas, Harlingen, and Port of Brownsville/LNG industrial corridors.

## Units & Domain Notes

`VOLTAGE` is operating voltage in **kilovolts (kV)** (`-999999` indicates unknown/not reported upstream).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/hifld-transmission-lines/hifld-transmission-lines.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID_1` | `BIGINT` | 0.0% | System Object Identifier (Internal) (source field `OBJECTID_1`). |
| `OBJECTID` | `BIGINT` | 0.0% | Object ID (source field `OBJECTID`). |
| `ID` | `VARCHAR` | 0.0% | Transmission Line Unique Identifier (source field `ID`). |
| `TYPE` | `VARCHAR` | 0.0% | Line Type (source field `TYPE`). |
| `STATUS` | `VARCHAR` | 0.0% | Operational Status of Line (source field `STATUS`). |
| `NAICS_CODE` | `VARCHAR` | 0.0% | North American Industry Classification System (NAICS) Code (source field `NAICS_CODE`). |
| `NAICS_DESC` | `VARCHAR` | 0.0% | North American Industry Classification System (NAICS) Description (source field `NAICS_DESC`). |
| `SOURCE` | `VARCHAR` | 0.0% | Data Source Reference (source field `SOURCE`). |
| `SOURCEDATE` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Data Source Publication Date (source field `SOURCEDATE`). |
| `VAL_METHOD` | `VARCHAR` | 0.0% | Validation Method (source field `VAL_METHOD`). |
| `VAL_DATE` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Validation Date (source field `VAL_DATE`). |
| `OWNER` | `VARCHAR` | 0.0% | Operating electric utility or transmission service provider (corporate entity). |
| `VOLTAGE` | `BIGINT` | 0.0% | Operating transmission line voltage in **kilovolts (kV)** (`-999999` = unknown). |
| `VOLT_CLASS` | `VARCHAR` | 0.0% | Voltage Class (source field `VOLT_CLASS`). |
| `INFERRED` | `VARCHAR` | 0.0% | Attribute Inference Indicator (source field `INFERRED`). |
| `SUB_1` | `VARCHAR` | 0.0% | Originating substation name. |
| `SUB_2` | `VARCHAR` | 0.0% | Terminating substation name. |
| `Shape__Len` | `DOUBLE` | 0.0% | Shape Length (source field `Shape__Len`). |
| `Shape__Length` | `DOUBLE` | 0.0% | Shape Length (source field `Shape__Length`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream HIFLD transmission line vintage (`SOURCEDATE`) is primarily 2017–2019, and 8 of 81 line segments fall outside Cameron County boundaries.

## License & Provenance

- **Producer:** DHS HIFLD / Oak Ridge National Laboratory (ORNL)
- **Upstream source:** [https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/US_Electric_Power_Transmission_Lines/FeatureServer/0](https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/US_Electric_Power_Transmission_Lines/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `81`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

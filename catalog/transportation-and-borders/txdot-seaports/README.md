# TxDOT Commercial Seaports (Port of Brownsville & Port Isabel)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/txdot-seaports/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

37 statewide seaport facility points (4 in Cameron County covering Port of Brownsville / Brownsville Navigation District and Port Isabel-San Benito Navigation District).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-seaports/txdot-seaports.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `PORT_NM` | `VARCHAR` | 0.0% | Source attribute `PORT_NM` (VARCHAR; publisher has not released a separate field definition). |
| `PORT_TYPE` | `VARCHAR` | 0.0% | Source attribute `PORT_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `MRD_Facilities` | `VARCHAR` | 0.0% | Maritime Facilities (source field `MRD_Facilities`). |
| `Current_Channel_Depth` | `DOUBLE` | 25.0% | Current Channel Minimum Depth (source field `Current_Channel_Depth`). |
| `Authorized_Channel_Depth` | `DOUBLE` | 25.0% | Authorized Channel Minimum Depth (source field `Authorized_Channel_Depth`). |
| `Channel_Depth_UOM` | `VARCHAR` | 25.0% | Channel Depth Unit off Measure (source field `Channel_Depth_UOM`). |
| `Current_Channel_Depth_Max` | `DOUBLE` | 25.0% | Current Channel Maximum Depth (source field `Current_Channel_Depth_Max`). |
| `Authorized_Channel_Depth_Max` | `DOUBLE` | 25.0% | Authorized Channel Maximum Depth (source field `Authorized_Channel_Depth_Max`). |
| `Port_Profiles` | `VARCHAR` | 25.0% | Port Profiles (source field `Port_Profiles`). |
| `Is_Break_Bulk_Port` | `VARCHAR` | 25.0% | Break Bulk Port (source field `Is_Break_Bulk_Port`). |
| `Is_Bulk_Port` | `VARCHAR` | 25.0% | Bulk Port (source field `Is_Bulk_Port`). |
| `Is_Container_Port` | `VARCHAR` | 25.0% | Container Port (source field `Is_Container_Port`). |
| `Has_Cruise_Terminals` | `VARCHAR` | 25.0% | Cruise Terminals (source field `Has_Cruise_Terminals`). |
| `Is_Energy_Port` | `VARCHAR` | 25.0% | Energy Port (source field `Is_Energy_Port`). |
| `Is_Fishing_Port` | `VARCHAR` | 25.0% | Fishing Port (source field `Is_Fishing_Port`). |
| `Is_RoRo_Port` | `VARCHAR` | 25.0% | Roll-on/Roll-off Port (source field `Is_RoRo_Port`). |
| `Primary_Port_Function` | `VARCHAR` | 25.0% | Primary Port Function (source field `Primary_Port_Function`). |
| `LAT_DD` | `DOUBLE` | 25.0% | Latitude (source field `LAT_DD`). |
| `LONG_DD` | `DOUBLE` | 25.0% | Longitude (source field `LONG_DD`). |
| `Google_Maps_URL` | `VARCHAR` | 25.0% | Google Maps (source field `Google_Maps_URL`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Department of Transportation Maritime Division
- **Upstream source:** [https://services.arcgis.com/KTcxiTD9dsQw4r7Z/arcgis/rest/services/TxDOT_Seaports/FeatureServer/0](https://services.arcgis.com/KTcxiTD9dsQw4r7Z/arcgis/rest/services/TxDOT_Seaports/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `4`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

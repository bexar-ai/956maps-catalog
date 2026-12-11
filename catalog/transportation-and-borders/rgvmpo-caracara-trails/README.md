# Lower Rio Grande Valley Caracara Trails Network

**[Open in data browser](https://956maps.com/#/transportation-and-borders/rgvmpo-caracara-trails/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

85 segments of Cameron County's flagship 428-mile regional paddling, hiking, and biking trail network.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-caracara-trails/rgvmpo-caracara-trails.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Miles` | `DOUBLE` | 15.29% | Miles_ORGDATA (source field `Miles`). |
| `MilesDec` | `VARCHAR` | 7.06% | MilesDec_ORGDATA (source field `MilesDec`). |
| `SOURCE_ID` | `VARCHAR` | 8.24% | Source attribute `SOURCE_ID` (VARCHAR; publisher has not released a separate field definition). |
| `SOURCETYPE` | `VARCHAR` | 8.24% | Source attribute `SOURCETYPE` (VARCHAR; publisher has not released a separate field definition). |
| `Route_Type` | `VARCHAR` | 4.71% | Route_Type_ORGDATA (source field `Route_Type`). |
| `Status` | `VARCHAR` | 4.71% | STATUS (source field `Status`). |
| `TrailLocation` | `VARCHAR` | 35.29% | TrailLocation_ORGDATA (source field `TrailLocation`). |
| `TRAIL_NAME` | `VARCHAR` | 0.0% | TRAIL NAME (source field `TRAIL_NAME`). |
| `SURFACE` | `VARCHAR` | 38.82% | Source attribute `SURFACE` (VARCHAR; publisher has not released a separate field definition). |
| `LGCY_TRAIL` | `VARCHAR` | 7.06% | LEGACY TRAIL (source field `LGCY_TRAIL`). |
| `CAT_PROJ` | `VARCHAR` | 8.24% | CATALYST PROJECT (source field `CAT_PROJ`). |
| `DESCRIP` | `VARCHAR` | 11.76% | DESCRIPTION (source field `DESCRIP`). |
| `ON_STREET` | `VARCHAR` | 7.06% | ON-STREET (source field `ON_STREET`). |
| `CONDITION` | `VARCHAR` | 24.71% | Source attribute `CONDITION` (VARCHAR; publisher has not released a separate field definition). |
| `PRG_FUND_TYPE` | `VARCHAR` | 12.94% | PROGRAM FUNDING TYPE (source field `PRG_FUND_TYPE`). |
| `PRG_FUND` | `VARCHAR` | 90.59% | PROGRAM FUND (source field `PRG_FUND`). |
| `COR_TYPE` | `VARCHAR` | 8.24% | CORRIDOR TYPE (source field `COR_TYPE`). |
| `URL` | `VARCHAR` | 8.24% | Source attribute `URL` (VARCHAR; publisher has not released a separate field definition). |
| `PLAN_REFER` | `VARCHAR` | 7.06% | PLAN REFER (source field `PLAN_REFER`). |
| `FACILITY_TYPE` | `VARCHAR` | 7.06% | FACILITY TYPE (source field `FACILITY_TYPE`). |
| `ALTERNATE` | `VARCHAR` | 8.24% | Source attribute `ALTERNATE` (VARCHAR; publisher has not released a separate field definition). |
| `FACILITY_WIDTH` | `VARCHAR` | 23.53% | Source attribute `FACILITY_WIDTH` (VARCHAR; publisher has not released a separate field definition). |
| `TRAIL_MANAGER` | `VARCHAR` | 28.24% | TRAIL MANAGER (source field `TRAIL_MANAGER`). |
| `NETWORK_AUTH_TYPE` | `VARCHAR` | 18.82% | NETWORK AUTHORITY TYPE (source field `NETWORK_AUTH_TYPE`). |
| `NETWORK_AUTH` | `VARCHAR` | 30.59% | NETWORK AUTHORITIES (source field `NETWORK_AUTH`). |
| `FUNDED` | `VARCHAR` | 12.94% | Source attribute `FUNDED` (VARCHAR; publisher has not released a separate field definition). |
| `FAC_DESIGN` | `VARCHAR` | 12.94% | FACILITY DESIGN (source field `FAC_DESIGN`). |
| `LRGV_STATUS` | `VARCHAR` | 4.71% | LRGV STATUS (source field `LRGV_STATUS`). |
| `CreationDate` | `TIMESTAMP WITH TIME ZONE` | 7.06% | Source attribute `CreationDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `EditDate` | `TIMESTAMP WITH TIME ZONE` | 4.71% | Source attribute `EditDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `MilesDec_ORGDATA_All` | `DOUBLE` | 9.41% | Source attribute `MilesDec_ORGDATA_All` (DOUBLE; publisher has not released a separate field definition). |
| `RTC_ID` | `DOUBLE` | 97.65% | RTC ID (source field `RTC_ID`). |
| `Description` | `VARCHAR` | 98.82% | DescriptionNew (source field `Description`). |
| `LearnMoreButton` | `VARCHAR` | 4.71% | Source attribute `LearnMoreButton` (VARCHAR; publisher has not released a separate field definition). |
| `Take_Action` | `VARCHAR` | 4.71% | Source attribute `Take_Action` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `Field` | `DOUBLE` | 100.0% | Source attribute `Field` (INTEGER; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** RGVMPO / Cameron County Caracara Trails
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Caracara_Trails_Map/FeatureServer/0](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Caracara_Trails_Map/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `85`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

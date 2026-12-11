# TxDOT Railroads (incl. Port of Brownsville BRG Shortline, UP, BNSF)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/txdot-railroads/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

7,554 statewide rail segments (142 regional segments (126 in Cameron County) covering Brownsville & Rio Grande International Railway at Port of Brownsville, Union Pacific, and BNSF).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-railroads/txdot-railroads.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `FRA_ARCID` | `BIGINT` | 0.0% | Source attribute `FRA_ARCID` (BIGINT; publisher has not released a separate field definition). |
| `FROM_FRA_NODE` | `BIGINT` | 0.0% | Source attribute `FROM_FRA_NODE` (BIGINT; publisher has not released a separate field definition). |
| `TO_FRA_NODE` | `BIGINT` | 0.0% | Source attribute `TO_FRA_NODE` (BIGINT; publisher has not released a separate field definition). |
| `STATE_FIPS_CD` | `VARCHAR` | 0.7% | Source attribute `STATE_FIPS_CD` (VARCHAR; publisher has not released a separate field definition). |
| `STATE_FIPS` | `VARCHAR` | 0.7% | Source attribute `STATE_FIPS` (VARCHAR; publisher has not released a separate field definition). |
| `CNTY_FIPS` | `VARCHAR` | 0.7% | Source attribute `CNTY_FIPS` (VARCHAR; publisher has not released a separate field definition). |
| `STATE_CNTY_FIPS` | `VARCHAR` | 0.7% | Source attribute `STATE_CNTY_FIPS` (VARCHAR; publisher has not released a separate field definition). |
| `STATE_ABRVN` | `VARCHAR` | 0.0% | Source attribute `STATE_ABRVN` (VARCHAR; publisher has not released a separate field definition). |
| `FRA_DIST_CD` | `BIGINT` | 0.0% | Source attribute `FRA_DIST_CD` (BIGINT; publisher has not released a separate field definition). |
| `FRA_DIST` | `VARCHAR` | 0.0% | Source attribute `FRA_DIST` (VARCHAR; publisher has not released a separate field definition). |
| `RR_OWNR_1` | `VARCHAR` | 0.0% | Source attribute `RR_OWNR_1` (VARCHAR; publisher has not released a separate field definition). |
| `RR_OWNR_2` | `DOUBLE` | 100.0% | Source attribute `RR_OWNR_2` (INTEGER; publisher has not released a separate field definition). |
| `RR_OWNR_3` | `DOUBLE` | 100.0% | Source attribute `RR_OWNR_3` (INTEGER; publisher has not released a separate field definition). |
| `TRACK_RIGHTS_1` | `VARCHAR` | 16.2% | Source attribute `TRACK_RIGHTS_1` (VARCHAR; publisher has not released a separate field definition). |
| `TRACK_RIGHTS_2` | `VARCHAR` | 83.1% | Source attribute `TRACK_RIGHTS_2` (VARCHAR; publisher has not released a separate field definition). |
| `TRACK_RIGHTS_3` | `VARCHAR` | 98.59% | Source attribute `TRACK_RIGHTS_3` (VARCHAR; publisher has not released a separate field definition). |
| `TRACK_RIGHTS_4` | `DOUBLE` | 100.0% | Source attribute `TRACK_RIGHTS_4` (INTEGER; publisher has not released a separate field definition). |
| `TRACK_RIGHTS_5` | `DOUBLE` | 100.0% | Source attribute `TRACK_RIGHTS_5` (INTEGER; publisher has not released a separate field definition). |
| `TRACK_RIGHTS_6` | `DOUBLE` | 100.0% | Source attribute `TRACK_RIGHTS_6` (INTEGER; publisher has not released a separate field definition). |
| `TRACK_RIGHTS_7` | `DOUBLE` | 100.0% | Source attribute `TRACK_RIGHTS_7` (INTEGER; publisher has not released a separate field definition). |
| `TRACK_RIGHTS_8` | `DOUBLE` | 100.0% | Source attribute `TRACK_RIGHTS_8` (INTEGER; publisher has not released a separate field definition). |
| `TRACK_RIGHTS_9` | `DOUBLE` | 100.0% | Source attribute `TRACK_RIGHTS_9` (INTEGER; publisher has not released a separate field definition). |
| `DIV` | `VARCHAR` | 29.58% | Source attribute `DIV` (VARCHAR; publisher has not released a separate field definition). |
| `SUBDIV` | `VARCHAR` | 16.9% | Source attribute `SUBDIV` (VARCHAR; publisher has not released a separate field definition). |
| `BRNCH` | `VARCHAR` | 29.58% | Source attribute `BRNCH` (VARCHAR; publisher has not released a separate field definition). |
| `YARDNAME` | `VARCHAR` | 93.66% | Source attribute `YARDNAME` (VARCHAR; publisher has not released a separate field definition). |
| `PASSGR_CD` | `DOUBLE` | 100.0% | Source attribute `PASSGR_CD` (INTEGER; publisher has not released a separate field definition). |
| `PASSGR` | `DOUBLE` | 100.0% | Source attribute `PASSGR` (INTEGER; publisher has not released a separate field definition). |
| `STRTGC_NTWK_CD` | `DOUBLE` | 100.0% | Source attribute `STRTGC_NTWK_CD` (INTEGER; publisher has not released a separate field definition). |
| `STRTGC_NTWK` | `DOUBLE` | 100.0% | Source attribute `STRTGC_NTWK` (INTEGER; publisher has not released a separate field definition). |
| `TRACKS` | `BIGINT` | 0.0% | Source attribute `TRACKS` (BIGINT; publisher has not released a separate field definition). |
| `NET_CD` | `VARCHAR` | 0.0% | Source attribute `NET_CD` (VARCHAR; publisher has not released a separate field definition). |
| `RR_TYPE` | `VARCHAR` | 0.0% | Source attribute `RR_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `MILES` | `DOUBLE` | 0.0% | Source attribute `MILES` (DOUBLE; publisher has not released a separate field definition). |
| `KM` | `DOUBLE` | 0.0% | Source attribute `KM` (DOUBLE; publisher has not released a separate field definition). |
| `RR_STATUS` | `VARCHAR` | 0.0% | Source attribute `RR_STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `RR_COMPANY` | `VARCHAR` | 0.7% | Source attribute `RR_COMPANY` (VARCHAR; publisher has not released a separate field definition). |
| `RR_NBR` | `VARCHAR` | 0.7% | Source attribute `RR_NBR` (VARCHAR; publisher has not released a separate field definition). |
| `RR_ABRVN` | `VARCHAR` | 0.7% | Source attribute `RR_ABRVN` (VARCHAR; publisher has not released a separate field definition). |
| `RR_CLASSIFICATION` | `VARCHAR` | 0.0% | Source attribute `RR_CLASSIFICATION` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Regional corridor extract contains `142` TxDOT rail segments (`126` with `CNTY_FIPS = '061'` inside Cameron County).

## License & Provenance

- **Producer:** Texas Department of Transportation Rail Division
- **Upstream source:** [https://services.arcgis.com/KTcxiTD9dsQw4r7Z/arcgis/rest/services/Texas_Railroads/FeatureServer/0](https://services.arcgis.com/KTcxiTD9dsQw4r7Z/arcgis/rest/services/Texas_Railroads/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `142`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

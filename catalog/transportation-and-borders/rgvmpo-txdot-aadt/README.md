# RGVMPO / TxDOT Historical AADT Traffic Counts (2003–2022)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/rgvmpo-txdot-aadt/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

1,472 regional traffic count stations (719 regional stations (628 in Cameron County), layer 20) with 20-year historical AADT time series (2003-2022).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-txdot-aadt/rgvmpo-txdot-aadt.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `ID` | `BIGINT` | 0.0% | Source attribute `ID` (BIGINT; publisher has not released a separate field definition). |
| `DIST_NM` | `VARCHAR` | 0.0% | Source attribute `DIST_NM` (VARCHAR; publisher has not released a separate field definition). |
| `CNTY_NM` | `VARCHAR` | 0.0% | Source attribute `CNTY_NM` (VARCHAR; publisher has not released a separate field definition). |
| `T_FLAG` | `VARCHAR` | 0.0% | Source attribute `T_FLAG` (VARCHAR; publisher has not released a separate field definition). |
| `AADT_2022` | `BIGINT` | 0.0% | Source attribute `AADT_2022` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2021` | `BIGINT` | 0.0% | Source attribute `AADT_2021` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2020` | `BIGINT` | 0.0% | Source attribute `AADT_2020` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2019` | `BIGINT` | 0.0% | Source attribute `AADT_2019` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2018` | `BIGINT` | 0.0% | Source attribute `AADT_2018` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2017` | `BIGINT` | 0.0% | Source attribute `AADT_2017` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2016` | `BIGINT` | 0.0% | Source attribute `AADT_2016` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2015` | `BIGINT` | 0.0% | Source attribute `AADT_2015` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2014` | `BIGINT` | 0.0% | Source attribute `AADT_2014` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2013` | `BIGINT` | 0.0% | Source attribute `AADT_2013` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2012` | `BIGINT` | 0.0% | Source attribute `AADT_2012` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2011` | `BIGINT` | 0.0% | Source attribute `AADT_2011` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2010` | `BIGINT` | 0.0% | Source attribute `AADT_2010` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2009` | `BIGINT` | 0.0% | Source attribute `AADT_2009` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2008` | `BIGINT` | 0.0% | Source attribute `AADT_2008` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2007` | `BIGINT` | 0.0% | Source attribute `AADT_2007` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2006` | `BIGINT` | 0.0% | Source attribute `AADT_2006` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2005` | `BIGINT` | 0.0% | Source attribute `AADT_2005` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2004` | `BIGINT` | 0.0% | Source attribute `AADT_2004` (BIGINT; publisher has not released a separate field definition). |
| `AADT_2003` | `BIGINT` | 0.0% | Source attribute `AADT_2003` (BIGINT; publisher has not released a separate field definition). |
| `ZLEVEL` | `BIGINT` | 0.0% | Source attribute `ZLEVEL` (BIGINT; publisher has not released a separate field definition). |
| `DIST_NBR` | `BIGINT` | 0.0% | Source attribute `DIST_NBR` (BIGINT; publisher has not released a separate field definition). |
| `CNTY_NBR` | `BIGINT` | 0.0% | Source attribute `CNTY_NBR` (BIGINT; publisher has not released a separate field definition). |
| `MAP_LBL` | `VARCHAR` | 0.0% | Source attribute `MAP_LBL` (VARCHAR; publisher has not released a separate field definition). |
| `ON_ROAD` | `VARCHAR` | 2.09% | Source attribute `ON_ROAD` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Latest traffic year in this RGVMPO mirror is `AADT_2022` (and 91 of 719 stations fall in Hidalgo/Willacy counties). Prefer `txdot-cameron-aadt-traffic` for current 2025 TxDOT counts.

## License & Provenance

- **Producer:** RGVMPO / TxDOT
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/TXDOT_AADT/FeatureServer/20](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/TXDOT_AADT/FeatureServer/20)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `719`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

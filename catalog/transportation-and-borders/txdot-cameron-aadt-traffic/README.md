# TxDOT Annual Average Daily Traffic (AADT) Counts (Cameron County)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/txdot-cameron-aadt-traffic/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official Texas Department of Transportation (TxDOT) multi-year Annual Average Daily Traffic (AADT) count stations across Cameron County, Texas (638 stations covering I-69E/US 77, I-2/US 83, SH 100 Queen Isabella Causeway, SH 4 Boca Chica Blvd to Starbase, and SH 48).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/txdot-cameron-aadt-traffic/txdot-cameron-aadt-traffic.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `DIST_NBR` | `INTEGER` | 0.0% | Source attribute `DIST_NBR` (INTEGER; publisher has not released a separate field definition). |
| `DIST_NM` | `VARCHAR` | 0.0% | Source attribute `DIST_NM` (VARCHAR; publisher has not released a separate field definition). |
| `CNTY_NBR` | `INTEGER` | 0.0% | Source attribute `CNTY_NBR` (INTEGER; publisher has not released a separate field definition). |
| `CNTY_NM` | `VARCHAR` | 0.0% | Source attribute `CNTY_NM` (VARCHAR; publisher has not released a separate field definition). |
| `TRFC_STATN_ID` | `VARCHAR` | 0.0% | Source attribute `TRFC_STATN_ID` (VARCHAR; publisher has not released a separate field definition). |
| `CATEGORY` | `VARCHAR` | 0.0% | Source attribute `CATEGORY` (VARCHAR; publisher has not released a separate field definition). |
| `ACTIVE` | `INTEGER` | 0.0% | Source attribute `ACTIVE` (INTEGER; publisher has not released a separate field definition). |
| `AADT_RPT_YEAR` | `INTEGER` | 0.0% | Source attribute `AADT_RPT_YEAR` (INTEGER; publisher has not released a separate field definition). |
| `AADT_RPT_QTY` | `INTEGER` | 0.0% | AADT 2025 (source field `AADT_RPT_QTY`). |
| `AADT_RPT_HIST_01_QTY` | `DOUBLE` | 0.47% | AADT 2024 (source field `AADT_RPT_HIST_01_QTY`). |
| `AADT_RPT_HIST_02_QTY` | `DOUBLE` | 1.57% | AADT 2023 (source field `AADT_RPT_HIST_02_QTY`). |
| `AADT_RPT_HIST_03_QTY` | `DOUBLE` | 2.35% | AADT 2022 (source field `AADT_RPT_HIST_03_QTY`). |
| `AADT_RPT_HIST_04_QTY` | `DOUBLE` | 4.08% | AADT 2021 (source field `AADT_RPT_HIST_04_QTY`). |
| `AADT_RPT_HIST_05_QTY` | `DOUBLE` | 10.97% | AADT 2020 (source field `AADT_RPT_HIST_05_QTY`). |
| `AADT_RPT_HIST_06_QTY` | `DOUBLE` | 10.34% | AADT 2019 (source field `AADT_RPT_HIST_06_QTY`). |
| `AADT_RPT_HIST_07_QTY` | `DOUBLE` | 18.03% | AADT 2018 (source field `AADT_RPT_HIST_07_QTY`). |
| `AADT_RPT_HIST_08_QTY` | `DOUBLE` | 28.37% | AADT 2017 (source field `AADT_RPT_HIST_08_QTY`). |
| `AADT_RPT_HIST_09_QTY` | `DOUBLE` | 29.78% | AADT 2016 (source field `AADT_RPT_HIST_09_QTY`). |
| `AADT_RPT_HIST_10_QTY` | `DOUBLE` | 24.61% | AADT 2015 (source field `AADT_RPT_HIST_10_QTY`). |
| `AADT_RPT_HIST_11_QTY` | `DOUBLE` | 20.22% | AADT 2014 (source field `AADT_RPT_HIST_11_QTY`). |
| `AADT_RPT_HIST_12_QTY` | `DOUBLE` | 31.35% | AADT 2013 (source field `AADT_RPT_HIST_12_QTY`). |
| `AADT_RPT_HIST_13_QTY` | `DOUBLE` | 45.92% | AADT 2012 (source field `AADT_RPT_HIST_13_QTY`). |
| `AADT_RPT_HIST_14_QTY` | `DOUBLE` | 48.75% | AADT 2011 (source field `AADT_RPT_HIST_14_QTY`). |
| `AADT_RPT_HIST_15_QTY` | `DOUBLE` | 48.75% | AADT 2010 (source field `AADT_RPT_HIST_15_QTY`). |
| `AADT_RPT_HIST_16_QTY` | `DOUBLE` | 39.18% | AADT 2009 (source field `AADT_RPT_HIST_16_QTY`). |
| `AADT_RPT_HIST_17_QTY` | `DOUBLE` | 48.59% | AADT 2008 (source field `AADT_RPT_HIST_17_QTY`). |
| `AADT_RPT_HIST_18_QTY` | `DOUBLE` | 48.9% | AADT 2007 (source field `AADT_RPT_HIST_18_QTY`). |
| `AADT_RPT_HIST_19_QTY` | `DOUBLE` | 48.9% | AADT 2006 (source field `AADT_RPT_HIST_19_QTY`). |
| `ON_ROAD` | `VARCHAR` | 0.0% | Source attribute `ON_ROAD` (VARCHAR; publisher has not released a separate field definition). |
| `COUNT_CYCLE` | `INTEGER` | 0.0% | Source attribute `COUNT_CYCLE` (INTEGER; publisher has not released a separate field definition). |
| `LATITUDE` | `DOUBLE` | 0.0% | Source attribute `LATITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `LONGITUDE` | `DOUBLE` | 0.0% | Source attribute `LONGITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `OBJECTID_1` | `INTEGER` | 0.0% | OBJECTID (source field `OBJECTID_1`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Department of Transportation (TxDOT)
- **Upstream source:** [https://gis-txdot.opendata.arcgis.com/](https://gis-txdot.opendata.arcgis.com/)
- **License:** `other` ([Terms of Use](https://www.txdot.gov/))
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

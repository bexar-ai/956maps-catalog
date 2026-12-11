# FEMA NFHL General Flood Control Structures & Levees (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/fema-nfhl-levees/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

FEMA National Flood Hazard Layer (NFHL) mapped flood control structures and levee alignments for Cameron County (DFIRM 48061C), complementing USACE National Levee Database (NLD) routes.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/fema-nfhl-levees/fema-nfhl-levees.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `DFIRM_ID` | `VARCHAR` | 0.0% | Source attribute `DFIRM_ID` (VARCHAR; publisher has not released a separate field definition). |
| `VERSION_ID` | `VARCHAR` | 0.0% | Source attribute `VERSION_ID` (VARCHAR; publisher has not released a separate field definition). |
| `LEVEE_ID` | `VARCHAR` | 0.0% | Source attribute `LEVEE_ID` (VARCHAR; publisher has not released a separate field definition). |
| `FC_SYS_ID` | `VARCHAR` | 0.0% | Source attribute `FC_SYS_ID` (VARCHAR; publisher has not released a separate field definition). |
| `LEVEE_NM` | `VARCHAR` | 0.0% | Source attribute `LEVEE_NM` (VARCHAR; publisher has not released a separate field definition). |
| `LEVEE_TYP` | `VARCHAR` | 0.0% | Source attribute `LEVEE_TYP` (VARCHAR; publisher has not released a separate field definition). |
| `WTR_NM` | `VARCHAR` | 0.0% | Source attribute `WTR_NM` (VARCHAR; publisher has not released a separate field definition). |
| `BANK_LOC` | `VARCHAR` | 0.0% | Source attribute `BANK_LOC` (VARCHAR; publisher has not released a separate field definition). |
| `USACE_LEV` | `VARCHAR` | 0.0% | Source attribute `USACE_LEV` (VARCHAR; publisher has not released a separate field definition). |
| `DISTRICT` | `INTEGER` | 100.0% | Source attribute `DISTRICT` (INTEGER; publisher has not released a separate field definition). |
| `PL84_99TF` | `VARCHAR` | 0.0% | Source attribute `PL84_99TF` (VARCHAR; publisher has not released a separate field definition). |
| `CONST_DATE` | `TIMESTAMP WITH TIME ZONE` | 100.0% | Source attribute `CONST_DATE` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `DGN_FREQ` | `VARCHAR` | 0.0% | Source attribute `DGN_FREQ` (VARCHAR; publisher has not released a separate field definition). |
| `FREEBOARD` | `BIGINT` | 0.0% | Source attribute `FREEBOARD` (BIGINT; publisher has not released a separate field definition). |
| `LEVEE_STAT` | `VARCHAR` | 0.0% | Source attribute `LEVEE_STAT` (VARCHAR; publisher has not released a separate field definition). |
| `PAL_DATE` | `TIMESTAMP WITH TIME ZONE` | 100.0% | Source attribute `PAL_DATE` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `LEV_AN_TYP` | `VARCHAR` | 0.0% | Source attribute `LEV_AN_TYP` (VARCHAR; publisher has not released a separate field definition). |
| `FC_SEG_ID` | `INTEGER` | 100.0% | Source attribute `FC_SEG_ID` (INTEGER; publisher has not released a separate field definition). |
| `OWNER` | `VARCHAR` | 0.0% | Source attribute `OWNER` (VARCHAR; publisher has not released a separate field definition). |
| `LEN_UNIT` | `VARCHAR` | 0.0% | Source attribute `LEN_UNIT` (VARCHAR; publisher has not released a separate field definition). |
| `SOURCE_CIT` | `VARCHAR` | 0.0% | Source attribute `SOURCE_CIT` (VARCHAR; publisher has not released a separate field definition). |
| `SHAPE.STLength()` | `DOUBLE` | 0.0% | Source attribute `SHAPE.STLength()` (DOUBLE; publisher has not released a separate field definition). |
| `GFID` | `VARCHAR` | 0.0% | Source attribute `GFID` (VARCHAR; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Federal Emergency Management Agency (FEMA)
- **Upstream source:** [https://msc.fema.gov/portal/home](https://msc.fema.gov/portal/home)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 22
- **PMTiles zoom range:** z8–z11
- **Mirror sync timestamp:** See `updated` in `collection.json`.

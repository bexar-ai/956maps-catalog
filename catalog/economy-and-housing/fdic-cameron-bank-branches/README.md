# FDIC Insured Retail Bank Branches (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/fdic-cameron-bank-branches/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Active FDIC-insured commercial bank and savings institution branch locations in Cameron County, Texas, with institution certificate numbers, main-office flags, charter class, and street addresses.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/fdic-cameron-bank-branches/fdic-cameron-bank-branches.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `ZIP` | `VARCHAR` | 0.0% | Source attribute `ZIP` (VARCHAR; publisher has not released a separate field definition). |
| `CBSA_NO` | `VARCHAR` | 0.0% | Source attribute `CBSA_NO` (VARCHAR; publisher has not released a separate field definition). |
| `ACQDATE` | `VARCHAR` | 56.16% | Source attribute `ACQDATE` (VARCHAR; publisher has not released a separate field definition). |
| `CBSA_METRO_NAME` | `VARCHAR` | 0.0% | Source attribute `CBSA_METRO_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `BKCLASS` | `VARCHAR` | 0.0% | Source attribute `BKCLASS` (VARCHAR; publisher has not released a separate field definition). |
| `FI_UNINUM` | `BIGINT` | 0.0% | Source attribute `FI_UNINUM` (BIGINT; publisher has not released a separate field definition). |
| `LONGITUDE` | `DOUBLE` | 0.0% | Source attribute `LONGITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `STNAME` | `VARCHAR` | 0.0% | Source attribute `STNAME` (VARCHAR; publisher has not released a separate field definition). |
| `MDI_STATUS_CODE` | `VARCHAR` | 68.49% | Source attribute `MDI_STATUS_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `CSA` | `VARCHAR` | 0.0% | Source attribute `CSA` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTY` | `VARCHAR` | 0.0% | Source attribute `COUNTY` (VARCHAR; publisher has not released a separate field definition). |
| `ADDRESS2` | `VARCHAR` | 95.89% | Source attribute `ADDRESS2` (VARCHAR; publisher has not released a separate field definition). |
| `MAINOFF` | `BIGINT` | 0.0% | Source attribute `MAINOFF` (BIGINT; publisher has not released a separate field definition). |
| `OFFNAME` | `VARCHAR` | 0.0% | Source attribute `OFFNAME` (VARCHAR; publisher has not released a separate field definition). |
| `CBSA_METRO_FLG` | `VARCHAR` | 0.0% | Source attribute `CBSA_METRO_FLG` (VARCHAR; publisher has not released a separate field definition). |
| `CBSA_MICRO_FLG` | `VARCHAR` | 0.0% | Source attribute `CBSA_MICRO_FLG` (VARCHAR; publisher has not released a separate field definition). |
| `CSA_NO` | `VARCHAR` | 0.0% | Source attribute `CSA_NO` (VARCHAR; publisher has not released a separate field definition). |
| `CBSA_METRO` | `VARCHAR` | 0.0% | Source attribute `CBSA_METRO` (VARCHAR; publisher has not released a separate field definition). |
| `CBSA_DIV_NO` | `VARCHAR` | 100.0% | Source attribute `CBSA_DIV_NO` (VARCHAR; publisher has not released a separate field definition). |
| `RUNDATE` | `VARCHAR` | 0.0% | Source attribute `RUNDATE` (VARCHAR; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `UNINUM` | `BIGINT` | 0.0% | Source attribute `UNINUM` (BIGINT; publisher has not released a separate field definition). |
| `SERVTYPE` | `BIGINT` | 0.0% | Source attribute `SERVTYPE` (BIGINT; publisher has not released a separate field definition). |
| `CSA_FLG` | `VARCHAR` | 0.0% | Source attribute `CSA_FLG` (VARCHAR; publisher has not released a separate field definition). |
| `STCNTY` | `VARCHAR` | 0.0% | Source attribute `STCNTY` (VARCHAR; publisher has not released a separate field definition). |
| `SERVTYPE_DESC` | `VARCHAR` | 0.0% | Source attribute `SERVTYPE_DESC` (VARCHAR; publisher has not released a separate field definition). |
| `CBSA` | `VARCHAR` | 0.0% | Source attribute `CBSA` (VARCHAR; publisher has not released a separate field definition). |
| `MDI_STATUS_DESC` | `VARCHAR` | 0.0% | Source attribute `MDI_STATUS_DESC` (VARCHAR; publisher has not released a separate field definition). |
| `CBSA_DIV` | `VARCHAR` | 100.0% | Source attribute `CBSA_DIV` (VARCHAR; publisher has not released a separate field definition). |
| `CBSA_DIV_FLG` | `VARCHAR` | 0.0% | Source attribute `CBSA_DIV_FLG` (VARCHAR; publisher has not released a separate field definition). |
| `CITY` | `VARCHAR` | 0.0% | Source attribute `CITY` (VARCHAR; publisher has not released a separate field definition). |
| `ADDRESS` | `VARCHAR` | 0.0% | Source attribute `ADDRESS` (VARCHAR; publisher has not released a separate field definition). |
| `CERT` | `VARCHAR` | 0.0% | Source attribute `CERT` (VARCHAR; publisher has not released a separate field definition). |
| `STALP` | `VARCHAR` | 0.0% | Source attribute `STALP` (VARCHAR; publisher has not released a separate field definition). |
| `LATITUDE` | `DOUBLE` | 0.0% | Source attribute `LATITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `OFFNUM` | `BIGINT` | 0.0% | Source attribute `OFFNUM` (BIGINT; publisher has not released a separate field definition). |
| `ESTYMD` | `VARCHAR` | 0.0% | Source attribute `ESTYMD` (VARCHAR; publisher has not released a separate field definition). |
| `ID` | `VARCHAR` | 0.0% | Source attribute `ID` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |
## License & Provenance

- **Producer:** Federal Deposit Insurance Corporation (FDIC)
- **Upstream source:** [https://banks.data.fdic.gov/docs/](https://banks.data.fdic.gov/docs/)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

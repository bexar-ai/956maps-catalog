# Texas RRC LP-Gas (Propane / Liquefied Petroleum Gas) Installations (Cameron County)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/rrc-lpgas-sites/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Railroad Commission of Texas (RRC) registered Liquefied Petroleum Gas (LP-Gas / propane) bulk storage, dispenser, and commercial installation sites across the Cameron County corridor. Contact names and phone numbers have been stripped.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/rrc-lpgas-sites/rrc-lpgas-sites.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `INSTALL_ID` | `VARCHAR` | 0.0% | Source attribute `INSTALL_ID` (VARCHAR; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `DESCR` | `VARCHAR` | 0.0% | Source attribute `DESCR` (VARCHAR; publisher has not released a separate field definition). |
| `NEAR_CITY` | `VARCHAR` | 0.42% | Source attribute `NEAR_CITY` (VARCHAR; publisher has not released a separate field definition). |
| `LOCATION` | `VARCHAR` | 0.0% | Source attribute `LOCATION` (VARCHAR; publisher has not released a separate field definition). |
| `ZIPCODE` | `VARCHAR` | 2.38% | Source attribute `ZIPCODE` (VARCHAR; publisher has not released a separate field definition). |
| `CITY_FLAG` | `VARCHAR` | 35.65% | Source attribute `CITY_FLAG` (VARCHAR; publisher has not released a separate field definition). |
| `NEWLONG` | `DOUBLE` | 0.0% | Source attribute `NEWLONG` (DOUBLE; publisher has not released a separate field definition). |
| `NEWLAT` | `DOUBLE` | 0.0% | Source attribute `NEWLAT` (DOUBLE; publisher has not released a separate field definition). |
| `INSP_STATUS` | `DOUBLE` | 100.0% | Source attribute `INSP_STATUS` (INTEGER; publisher has not released a separate field definition). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Malformed 4-digit upstream `ZIPCODE` (`'7856'` on 1 record) was nulled. Raw upstream `LONGITUDE`/`LATITUDE` string columns (which omitted the western hemisphere minus sign on 1,143 rows and used DMS-like text on 35 rows) were dropped; `NEWLONG`, `NEWLAT`, and feature `geometry` are clean and authoritative.
- Regional bounding-box extract includes ~140 LP-Gas sites just west of the county line in Hidalgo County (e.g., Mercedes, Weslaco).

## License & Provenance

- **Producer:** Railroad Commission of Texas (RRC)
- **Upstream source:** [https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/11](https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/11)
- **License:** `other` ([Terms of Use](https://www.rrc.texas.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `1,178`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

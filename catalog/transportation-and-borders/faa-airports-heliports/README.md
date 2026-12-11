# FAA Airports & Heliports (BRO, HRL, PIL, USCG SPI & Medical Heliports — Cameron County)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/faa-airports-heliports/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

FAA official landing facilities across Cameron County including Brownsville/South Padre Island International (BRO), Valley International Harlingen (HRL), Port Isabel-Cameron County (PIL), USCG Station Port Isabel Heliport (TX57), hospital medical heliports, and private airfields.

## Units & Domain Notes

`ELEVATION` is airfield elevation in **feet above mean sea level (ft MSL)**.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/faa-airports-heliports/faa-airports-heliports.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `GLOBAL_ID` | `VARCHAR` | 0.0% | Source attribute `GLOBAL_ID` (VARCHAR; publisher has not released a separate field definition). |
| `IDENT` | `VARCHAR` | 0.0% | Source attribute `IDENT` (VARCHAR; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `LATITUDE` | `VARCHAR` | 0.0% | Source attribute `LATITUDE` (VARCHAR; publisher has not released a separate field definition). |
| `LONGITUDE` | `VARCHAR` | 0.0% | Source attribute `LONGITUDE` (VARCHAR; publisher has not released a separate field definition). |
| `ELEVATION` | `DOUBLE` | 0.0% | Source attribute `ELEVATION` (DOUBLE; publisher has not released a separate field definition). |
| `ICAO_ID` | `VARCHAR` | 85.71% | Source attribute `ICAO_ID` (VARCHAR; publisher has not released a separate field definition). |
| `TYPE_CODE` | `VARCHAR` | 0.0% | Source attribute `TYPE_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `SERVCITY` | `VARCHAR` | 0.0% | Source attribute `SERVCITY` (VARCHAR; publisher has not released a separate field definition). |
| `STATE` | `VARCHAR` | 0.0% | Source attribute `STATE` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTRY` | `VARCHAR` | 0.0% | Source attribute `COUNTRY` (VARCHAR; publisher has not released a separate field definition). |
| `OPERSTATUS` | `VARCHAR` | 0.0% | Source attribute `OPERSTATUS` (VARCHAR; publisher has not released a separate field definition). |
| `PRIVATEUSE` | `BIGINT` | 0.0% | Source attribute `PRIVATEUSE` (BIGINT; publisher has not released a separate field definition). |
| `IAPEXISTS` | `BIGINT` | 0.0% | Source attribute `IAPEXISTS` (BIGINT; publisher has not released a separate field definition). |
| `DODHIFLIP` | `BIGINT` | 0.0% | Source attribute `DODHIFLIP` (BIGINT; publisher has not released a separate field definition). |
| `FAR91` | `BIGINT` | 0.0% | Source attribute `FAR91` (BIGINT; publisher has not released a separate field definition). |
| `FAR93` | `BIGINT` | 0.0% | Source attribute `FAR93` (BIGINT; publisher has not released a separate field definition). |
| `MIL_CODE` | `VARCHAR` | 0.0% | Source attribute `MIL_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `AIRANAL` | `VARCHAR` | 0.0% | Source attribute `AIRANAL` (VARCHAR; publisher has not released a separate field definition). |
| `US_HIGH` | `BIGINT` | 0.0% | Source attribute `US_HIGH` (BIGINT; publisher has not released a separate field definition). |
| `US_LOW` | `BIGINT` | 0.0% | Source attribute `US_LOW` (BIGINT; publisher has not released a separate field definition). |
| `AK_HIGH` | `BIGINT` | 0.0% | Source attribute `AK_HIGH` (BIGINT; publisher has not released a separate field definition). |
| `AK_LOW` | `BIGINT` | 0.0% | Source attribute `AK_LOW` (BIGINT; publisher has not released a separate field definition). |
| `US_AREA` | `BIGINT` | 0.0% | Source attribute `US_AREA` (BIGINT; publisher has not released a separate field definition). |
| `PACIFIC` | `BIGINT` | 0.0% | Source attribute `PACIFIC` (BIGINT; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Stringified `'nan'` values in `ICAO_ID` (18 of 21 rows) were converted to `NULL`.
- Valley Baptist Medical Center heliport is duplicated upstream under two identifiers (`49TX` and `TS68`) at the same coordinates, and 5 of 21 facilities lie outside Cameron County (Mercedes, Edcouch, Raymondville).

## License & Provenance

- **Producer:** Federal Aviation Administration (FAA ADDS)
- **Upstream source:** [https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/US_Airport/FeatureServer/0](https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/US_Airport/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `21`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

# TWDB Public Water System Service Areas (Cameron County)

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/twdb-public-water-service-areas/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

TWDB Public Water System (PWS) retail water service area boundaries intersecting Cameron County (Brownsville PUB, Harlingen Water Works System, Laguna Madre Water District, East Rio Hondo WSC, Military Highway WSC, and municipal utilities).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/twdb-public-water-service-areas/twdb-public-water-service-areas.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `ObjectID` | `BIGINT` | 0.0% | Source attribute `ObjectID` (BIGINT; publisher has not released a separate field definition). |
| `PWSCode` | `BIGINT` | 0.0% | Source attribute `PWSCode` (BIGINT; publisher has not released a separate field definition). |
| `Source` | `VARCHAR` | 0.0% | Source attribute `Source` (VARCHAR; publisher has not released a separate field definition). |
| `ExRemarks` | `INTEGER` | 100.0% | Source attribute `ExRemarks` (INTEGER; publisher has not released a separate field definition). |
| `InRemarks` | `INTEGER` | 100.0% | Source attribute `InRemarks` (INTEGER; publisher has not released a separate field definition). |
| `SubmitDateTime` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `SubmitDateTime` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `LUpDateTime` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `LUpDateTime` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Area` | `DOUBLE` | 0.0% | Source attribute `Area` (DOUBLE; publisher has not released a separate field definition). |
| `PWSName` | `VARCHAR` | 0.0% | Source attribute `PWSName` (VARCHAR; publisher has not released a separate field definition). |
| `PWSId` | `VARCHAR` | 0.0% | Source attribute `PWSId` (VARCHAR; publisher has not released a separate field definition). |
| `Active` | `BIGINT` | 0.0% | Source attribute `Active` (BIGINT; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Water Development Board (TWDB)
- **Upstream source:** [https://www.twdb.texas.gov/mapping/gisdata.asp](https://www.twdb.texas.gov/mapping/gisdata.asp)
- **License:** `other` ([Terms of Use](https://www.twdb.texas.gov/mapping/gisdata.asp))
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 31
- **PMTiles zoom range:** z8–z12
- **Mirror sync timestamp:** See `updated` in `collection.json`.

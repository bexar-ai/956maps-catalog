# USACE Port Statistical Areas (Brownsville, Port Isabel & Harlingen)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/usace-port-statistical-areas/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

USACE official Port Statistical Area boundary polygons encompassing maritime commercial facilities in Cameron County.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-port-statistical-areas/usace-port-statistical-areas.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `FEATUREDESCRIPTION` | `VARCHAR` | 0.0% | Source attribute `FEATUREDESCRIPTION` (VARCHAR; publisher has not released a separate field definition). |
| `FEATURENAME` | `VARCHAR` | 0.0% | Source attribute `FEATURENAME` (VARCHAR; publisher has not released a separate field definition). |
| `INSTALLATIONID` | `INTEGER` | 100.0% | Source attribute `INSTALLATIONID` (INTEGER; publisher has not released a separate field definition). |
| `MEDIAID` | `VARCHAR` | 0.0% | Source attribute `MEDIAID` (VARCHAR; publisher has not released a separate field definition). |
| `METADATAID` | `VARCHAR` | 0.0% | Source attribute `METADATAID` (VARCHAR; publisher has not released a separate field definition). |
| `PORTIDPK` | `VARCHAR` | 0.0% | Source attribute `PORTIDPK` (VARCHAR; publisher has not released a separate field definition). |
| `SDSID` | `INTEGER` | 100.0% | Source attribute `SDSID` (INTEGER; publisher has not released a separate field definition). |
| `DATA_YEAR` | `BIGINT` | 0.0% | Source attribute `DATA_YEAR` (BIGINT; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream USACE port statistical areas snapshot carries `DATA_YEAR = 2019`; raw `Shape__Area`/`Shape__Length` are in square degrees / degrees.

## License & Provenance

- **Producer:** U.S. Army Corps of Engineers (USACE)
- **Upstream source:** [https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/Port_Statistical_Area/FeatureServer/0](https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/Port_Statistical_Area/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `3`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

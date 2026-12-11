# BTS / EIA Petroleum Ports (Port of Brownsville)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/bts-petroleum-ports/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Federal petroleum port designation for the Port of Brownsville energy terminal corridor in Cameron County.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-petroleum-ports/bts-petroleum-ports.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Name (source field `NAME`). |
| `STATE` | `VARCHAR` | 0.0% | State (source field `STATE`). |
| `TYPE` | `VARCHAR` | 0.0% | Type (source field `TYPE`). |
| `STATUS` | `VARCHAR` | 0.0% | Status (source field `STATUS`). |
| `COUNTY` | `VARCHAR` | 0.0% | County (source field `COUNTY`). |
| `LATITUDE` | `DOUBLE` | 0.0% | Latitude (source field `LATITUDE`). |
| `LONGITUDE` | `DOUBLE` | 0.0% | Longitude (source field `LONGITUDE`). |
| `SOURCE` | `VARCHAR` | 0.0% | Source (source field `SOURCE`). |
| `SOURCEDATE` | `VARCHAR` | 0.0% | Source Date (source field `SOURCEDATE`). |
| `WEBSITE` | `VARCHAR` | 0.0% | Website (source field `WEBSITE`). |
| `OPERATOR` | `VARCHAR` | 0.0% | Operator (source field `OPERATOR`). |
| `SymbolID` | `INTEGER` | 100.0% | Source attribute `SymbolID` (INTEGER; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream BTS petroleum ports snapshot carries `SOURCEDATE = 2012-01-01`.

## License & Provenance

- **Producer:** USDOT BTS / EIA
- **Upstream source:** [https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/Petroleum_Ports/FeatureServer/0](https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/Petroleum_Ports/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `1`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

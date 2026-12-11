# City of La Feria 1-Mile Extraterritorial Jurisdiction (ETJ)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/la-feria-etj/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official City of La Feria 1-mile ETJ polygon (updated Jan 2026).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/la-feria-etj/la-feria-etj.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `CITY` | `VARCHAR` | 0.0% | Source attribute `CITY` (VARCHAR; publisher has not released a separate field definition). |
| `BUFF_DIST` | `BIGINT` | 0.0% | Source attribute `BUFF_DIST` (BIGINT; publisher has not released a separate field definition). |
| `ORIG_FID` | `BIGINT` | 0.0% | Source attribute `ORIG_FID` (BIGINT; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of La Feria GIS
- **Upstream source:** [https://services3.arcgis.com/xPqNkiqiM7mnZAQv/arcgis/rest/services/LA_FERIA_ETJ_1_MILE_VIEW/FeatureServer/0](https://services3.arcgis.com/xPqNkiqiM7mnZAQv/arcgis/rest/services/LA_FERIA_ETJ_1_MILE_VIEW/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `1`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

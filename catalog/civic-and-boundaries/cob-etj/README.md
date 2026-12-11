# City of Brownsville Extraterritorial Jurisdiction (ETJ)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cob-etj/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official City of Brownsville ETJ boundary (updated Sept 2026).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cob-etj/cob-etj.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `AREA` | `BIGINT` | 0.0% | Source attribute `AREA` (BIGINT; publisher has not released a separate field definition). |
| `PERIMETER` | `BIGINT` | 0.0% | Source attribute `PERIMETER` (BIGINT; publisher has not released a separate field definition). |
| `CITYETJ_` | `BIGINT` | 0.0% | Source attribute `CITYETJ_` (BIGINT; publisher has not released a separate field definition). |
| `CITYETJ_ID` | `BIGINT` | 0.0% | Source attribute `CITYETJ_ID` (BIGINT; publisher has not released a separate field definition). |
| `TYPE` | `BIGINT` | 0.0% | Source attribute `TYPE` (BIGINT; publisher has not released a separate field definition). |
| `SQMI` | `DOUBLE` | 0.0% | Source attribute `SQMI` (DOUBLE; publisher has not released a separate field definition). |
| `ACRES` | `DOUBLE` | 0.0% | Source attribute `ACRES` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Brownsville_ETJ_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Brownsville_ETJ_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 1
- **PMTiles zoom range:** z8–z9
- **Mirror sync timestamp:** See `updated` in `collection.json`.

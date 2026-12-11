# City of Brownsville Specific Use Permits (SUP)

**[Open in data browser](https://956maps.com/#/parcels-and-property/cob-zoning-sup/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Approved Specific Use Permit zoning overlay polygons with ordinance numbers and approved use descriptions.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/cob-zoning-sup/cob-zoning-sup.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `ID` | `INTEGER` | 100.0% | Source attribute `ID` (INTEGER; publisher has not released a separate field definition). |
| `AREA` | `INTEGER` | 100.0% | Source attribute `AREA` (INTEGER; publisher has not released a separate field definition). |
| `PLANNING_D` | `DOUBLE` | 97.14% | Source attribute `PLANNING_D` (DOUBLE; publisher has not released a separate field definition). |
| `ORDINANCE_` | `VARCHAR` | 11.43% | Source attribute `ORDINANCE_` (VARCHAR; publisher has not released a separate field definition). |
| `SPECIFIC_U` | `VARCHAR` | 11.43% | Source attribute `SPECIFIC_U` (VARCHAR; publisher has not released a separate field definition). |
| `COMMENTS` | `VARCHAR` | 68.57% | Source attribute `COMMENTS` (VARCHAR; publisher has not released a separate field definition). |
| `WORD_FILE` | `INTEGER` | 100.0% | Source attribute `WORD_FILE` (INTEGER; publisher has not released a separate field definition). |
| `NOTES` | `VARCHAR` | 62.86% | Source attribute `NOTES` (VARCHAR; publisher has not released a separate field definition). |
| `STATUS` | `VARCHAR` | 48.57% | Source attribute `STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `LABEL` | `VARCHAR` | 48.57% | Source attribute `LABEL` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Zoning_SUP_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Zoning_SUP_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 35
- **PMTiles zoom range:** z8–z11
- **Mirror sync timestamp:** See `updated` in `collection.json`.

# City of Brownsville City Commission Electoral Districts

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cob-electoral-districts/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

4 City Commission single-member electoral districts (updated Feb 2026).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cob-electoral-districts/cob-electoral-districts.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `ID` | `BIGINT` | 0.0% | Source attribute `ID` (BIGINT; publisher has not released a separate field definition). |
| `AREA` | `DOUBLE` | 25.0% | Source attribute `AREA` (DOUBLE; publisher has not released a separate field definition). |
| `DISTRICT` | `VARCHAR` | 0.0% | Source attribute `DISTRICT` (VARCHAR; publisher has not released a separate field definition). |
| `MEMBERS` | `BIGINT` | 0.0% | Source attribute `MEMBERS` (BIGINT; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Brownsville_Electoral_Districts_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Brownsville_Electoral_Districts_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 4
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.

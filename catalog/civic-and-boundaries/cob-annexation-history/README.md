# City of Brownsville Annexation History

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cob-annexation-history/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

170 historical annexation polygons showing Brownsville's spatial growth over time (updated May 2026).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cob-annexation-history/cob-annexation-history.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Id` | `DOUBLE` | 20.0% | Source attribute `Id` (DOUBLE; publisher has not released a separate field definition). |
| `Year_Annex` | `VARCHAR` | 0.0% | Source attribute `Year_Annex` (VARCHAR; publisher has not released a separate field definition). |
| `De_Annex` | `VARCHAR` | 95.88% | Source attribute `De_Annex` (VARCHAR; publisher has not released a separate field definition). |
| `Comments` | `VARCHAR` | 92.94% | Source attribute `Comments` (VARCHAR; publisher has not released a separate field definition). |
| `Ordinance_` | `VARCHAR` | 31.18% | Source attribute `Ordinance_` (VARCHAR; publisher has not released a separate field definition). |
| `Acreage` | `DOUBLE` | 0.0% | Source attribute `Acreage` (DOUBLE; publisher has not released a separate field definition). |
| `SquareMiles` | `DOUBLE` | 1.18% | Source attribute `SquareMiles` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |
## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/COB_Annexation_History_view/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/COB_Annexation_History_view/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 170
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.

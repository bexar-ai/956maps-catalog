# City of Brownsville Municipal Facilities & Department Buildings

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cob-city-facilities/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

251 city-owned departmental buildings and civic facilities.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cob-city-facilities/cob-city-facilities.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID` | `DOUBLE` | 0.4% | Source attribute `OBJECTID` (DOUBLE; publisher has not released a separate field definition). |
| `Type` | `DOUBLE` | 0.4% | Source attribute `Type` (DOUBLE; publisher has not released a separate field definition). |
| `Occupied` | `VARCHAR` | 100.0% | Source attribute `Occupied` (VARCHAR; publisher has not released a separate field definition). |
| `Use_type` | `VARCHAR` | 99.2% | Source attribute `Use_type` (VARCHAR; publisher has not released a separate field definition). |
| `Name` | `VARCHAR` | 91.2% | Source attribute `Name` (VARCHAR; publisher has not released a separate field definition). |
| `SHAPE_Leng` | `DOUBLE` | 0.4% | Source attribute `SHAPE_Leng` (DOUBLE; publisher has not released a separate field definition). |
| `SHAPE_Area` | `DOUBLE` | 0.4% | Source attribute `SHAPE_Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `Description` | `VARCHAR` | 95.2% | Source attribute `Description` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |
## License & Provenance

- **Producer:** City of Brownsville GIS
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/city_dept_bldgs/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/city_dept_bldgs/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 250
- **PMTiles zoom range:** z8–z15
- **Mirror sync timestamp:** See `updated` in `collection.json`.

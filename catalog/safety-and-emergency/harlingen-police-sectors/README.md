# City of Harlingen Police Sectors

**[Open in data browser](https://956maps.com/#/safety-and-emergency/harlingen-police-sectors/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

14 Harlingen Police Department patrol sectors.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/safety-and-emergency/harlingen-police-sectors/harlingen-police-sectors.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID_1` | `BIGINT` | 0.0% | Source attribute `OBJECTID_1` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `ID` | `BIGINT` | 0.0% | Source attribute `ID` (BIGINT; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `FULLNAME` | `VARCHAR` | 7.14% | Source attribute `FULLNAME` (VARCHAR; publisher has not released a separate field definition). |
| `AGENCY` | `VARCHAR` | 7.14% | Source attribute `AGENCY` (VARCHAR; publisher has not released a separate field definition). |
| `ACTION` | `VARCHAR` | 35.71% | Source attribute `ACTION` (VARCHAR; publisher has not released a separate field definition). |
| `MESSAGE` | `BIGINT` | 0.0% | Source attribute `MESSAGE` (BIGINT; publisher has not released a separate field definition). |
| `RESPONSE` | `VARCHAR` | 71.43% | Source attribute `RESPONSE` (VARCHAR; publisher has not released a separate field definition). |
| `LABEL_ANGL` | `BIGINT` | 0.0% | Source attribute `LABEL_ANGL` (BIGINT; publisher has not released a separate field definition). |
| `LABEL_X` | `DOUBLE` | 0.0% | Source attribute `LABEL_X` (DOUBLE; publisher has not released a separate field definition). |
| `LABEL_Y` | `DOUBLE` | 0.0% | Source attribute `LABEL_Y` (DOUBLE; publisher has not released a separate field definition). |
| `EDITOR` | `VARCHAR` | 7.14% | Source attribute `EDITOR` (VARCHAR; publisher has not released a separate field definition). |
| `LAST_EDIT` | `TIMESTAMP WITH TIME ZONE` | 35.71% | Source attribute `LAST_EDIT` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `COORD_KEY` | `VARCHAR` | 100.0% | Source attribute `COORD_KEY` (VARCHAR; publisher has not released a separate field definition). |
| `STYLE_ID` | `VARCHAR` | 100.0% | Source attribute `STYLE_ID` (VARCHAR; publisher has not released a separate field definition). |
| `FONT_ID` | `VARCHAR` | 100.0% | Source attribute `FONT_ID` (VARCHAR; publisher has not released a separate field definition). |
| `LENGTH` | `BIGINT` | 0.0% | Source attribute `LENGTH` (BIGINT; publisher has not released a separate field definition). |
| `N_POINTS` | `BIGINT` | 0.0% | Source attribute `N_POINTS` (BIGINT; publisher has not released a separate field definition). |
| `AREA_` | `BIGINT` | 0.0% | Source attribute `AREA_` (BIGINT; publisher has not released a separate field definition). |
| `N_RINGS` | `BIGINT` | 0.0% | Source attribute `N_RINGS` (BIGINT; publisher has not released a separate field definition). |
| `Shape_area` | `DOUBLE` | 0.0% | Source attribute `Shape_area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape_len` | `DOUBLE` | 0.0% | Source attribute `Shape_len` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |
## License & Provenance

- **Producer:** City of Harlingen Police Department / GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Police_Sectors/FeatureServer/0](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Police_Sectors/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 14
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.

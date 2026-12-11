# City of Harlingen Storm Sewer Lines

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/harlingen-storm-sewer/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

6,965 storm sewer pipe segments with pipe material, diameter/size, length, and install year (Storm_Drain layer 7; layers 1, 2, 4, 6, 9 provide inlets, manholes, outfalls, ditches, detention ponds).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/harlingen-storm-sewer/harlingen-storm-sewer.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `PIPE_ID` | `BIGINT` | 0.0% | Source attribute `PIPE_ID` (BIGINT; publisher has not released a separate field definition). |
| `LINK` | `BIGINT` | 0.0% | Source attribute `LINK` (BIGINT; publisher has not released a separate field definition). |
| `INLET_NODE` | `BIGINT` | 0.0% | Source attribute `INLET_NODE` (BIGINT; publisher has not released a separate field definition). |
| `OUTLET_NOD` | `BIGINT` | 0.0% | Source attribute `OUTLET_NOD` (BIGINT; publisher has not released a separate field definition). |
| `SHAPE_1` | `VARCHAR` | 64.01% | Source attribute `SHAPE_1` (VARCHAR; publisher has not released a separate field definition). |
| `GEOM1` | `BIGINT` | 0.0% | Source attribute `GEOM1` (BIGINT; publisher has not released a separate field definition). |
| `GEOM2` | `BIGINT` | 0.0% | Source attribute `GEOM2` (BIGINT; publisher has not released a separate field definition). |
| `BARRELS` | `BIGINT` | 0.0% | Source attribute `BARRELS` (BIGINT; publisher has not released a separate field definition). |
| `MATERIAL` | `VARCHAR` | 42.64% | Source attribute `MATERIAL` (VARCHAR; publisher has not released a separate field definition). |
| `LENGTH` | `BIGINT` | 0.0% | Source attribute `LENGTH` (BIGINT; publisher has not released a separate field definition). |
| `SIZE` | `VARCHAR` | 2.01% | Source attribute `SIZE` (VARCHAR; publisher has not released a separate field definition). |
| `Revised` | `VARCHAR` | 0.01% | Source attribute `Revised` (VARCHAR; publisher has not released a separate field definition). |
| `Easement` | `VARCHAR` | 99.97% | Source attribute `Easement` (VARCHAR; publisher has not released a separate field definition). |
| `Abanddoned` | `VARCHAR` | 99.91% | Source attribute `Abanddoned` (VARCHAR; publisher has not released a separate field definition). |
| `Owner` | `VARCHAR` | 98.72% | Source attribute `Owner` (VARCHAR; publisher has not released a separate field definition). |
| `Yr_Install` | `VARCHAR` | 95.71% | Source attribute `Yr_Install` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream attribute quirks preserved in source fields include the column name spelling `Abanddoned`, `SHAPE_1 = 'CRICULAR'` on 4 segments, mixed case in `Owner` (`City` vs `city`), and mixed unit formats in `SIZE` (pipe diameter inches alongside box culvert dimensions such as `6X4`).
- Seven upstream features had null/invalid geometries and were omitted during conversion (`6,965` valid features retained from `6,972` upstream records).

## License & Provenance

- **Producer:** City of Harlingen Engineering / GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Storm_Drain/FeatureServer/7](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Storm_Drain/FeatureServer/7)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 6,965
- **PMTiles zoom range:** z8–z12
- **Mirror sync timestamp:** See `updated` in `collection.json`.

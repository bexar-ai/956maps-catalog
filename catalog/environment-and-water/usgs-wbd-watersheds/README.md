# USGS Watershed Boundary Dataset (WBD) HUC-12 Subwatersheds (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/usgs-wbd-watersheds/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

USGS Watershed Boundary Dataset (WBD) 12-digit Hydrologic Unit Code (HUC-12) subwatershed boundaries intersecting and clipped to Cameron County, Texas.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-wbd-watersheds/usgs-wbd-watersheds.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `objectid` | `BIGINT` | 0.0% | ObjectID (source field `objectid`). |
| `tnmid` | `VARCHAR` | 0.0% | TNMID (source field `tnmid`). |
| `metasourceid` | `VARCHAR` | 0.0% | MetaSourceID (source field `metasourceid`). |
| `sourcedatadesc` | `VARCHAR` | 17.65% | SourceDataDesc (source field `sourcedatadesc`). |
| `sourceoriginator` | `VARCHAR` | 17.65% | SourceOriginator (source field `sourceoriginator`). |
| `sourcefeatureid` | `INTEGER` | 100.0% | SourceFeatureID (source field `sourcefeatureid`). |
| `loaddate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | LoadDate (source field `loaddate`). |
| `referencegnis_ids` | `VARCHAR` | 17.65% | ReferenceGNIS_IDs (source field `referencegnis_ids`). |
| `areaacres` | `DOUBLE` | 0.0% | AreaAcres (source field `areaacres`). |
| `areasqkm` | `DOUBLE` | 0.0% | AreaSqKm (source field `areasqkm`). |
| `states` | `VARCHAR` | 0.0% | States (source field `states`). |
| `huc12` | `VARCHAR` | 0.0% | HUC12 (source field `huc12`). |
| `name` | `VARCHAR` | 0.0% | Name (source field `name`). |
| `hutype` | `VARCHAR` | 0.0% | HUType (source field `hutype`). |
| `humod` | `VARCHAR` | 0.0% | HUMod (source field `humod`). |
| `tohuc` | `VARCHAR` | 0.0% | ToHUC (source field `tohuc`). |
| `noncontributingareaacres` | `DOUBLE` | 5.88% | NonContributingAreaAcres (source field `noncontributingareaacres`). |
| `noncontributingareasqkm` | `DOUBLE` | 5.88% | NonContributingAreaSqKm (source field `noncontributingareasqkm`). |
| `globalid` | `VARCHAR` | 0.0% | Source attribute `globalid` (VARCHAR; publisher has not released a separate field definition). |
| `shape_Length` | `DOUBLE` | 0.0% | Source attribute `shape_Length` (DOUBLE; publisher has not released a separate field definition). |
| `shape_Area` | `DOUBLE` | 0.0% | Source attribute `shape_Area` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Geological Survey (USGS National Map)
- **Upstream source:** [https://www.usgs.gov/national-hydrography/watershed-boundary-dataset](https://www.usgs.gov/national-hydrography/watershed-boundary-dataset)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 17
- **PMTiles zoom range:** z8–z9
- **Mirror sync timestamp:** See `updated` in `collection.json`.

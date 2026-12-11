# City of Harlingen Official Zoning Districts

**[Open in data browser](https://956maps.com/#/parcels-and-property/harlingen-zoning/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

25,450 parcel-level zoning polygons (Zone, SUP, Rezone attributes) from Zoning_Map_WFL1 layer 3.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/harlingen-zoning/harlingen-zoning.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Zone` | `VARCHAR` | 0.0% | Source attribute `Zone` (VARCHAR; publisher has not released a separate field definition). |
| `SUP` | `VARCHAR` | 99.99% | Source attribute `SUP` (VARCHAR; publisher has not released a separate field definition). |
| `Rezone` | `VARCHAR` | 99.99% | Source attribute `Rezone` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- 17 upstream records had null/invalid geometries (`25,450` valid polygons retained from `25,467` upstream records). Whitespace-only cells and a local network drive path (`Z:\P&Z\...`) in `SUP` were nulled.

## License & Provenance

- **Producer:** City of Harlingen Planning & Development / GIS
- **Upstream source:** [https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Zoning_Map_WFL1/FeatureServer/3](https://services3.arcgis.com/gSCPzHZGMdbiljnH/arcgis/rest/services/Zoning_Map_WFL1/FeatureServer/3)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 25,450
- **PMTiles zoom range:** z8–z13
- **Mirror sync timestamp:** See `updated` in `collection.json`.

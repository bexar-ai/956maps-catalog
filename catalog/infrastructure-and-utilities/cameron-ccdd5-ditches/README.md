# Cameron County Drainage District No. 5 (CCDD5) Drain Ditches

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/cameron-ccdd5-ditches/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

383 detailed drainage ditch segments maintained by CCDD5 around Harlingen/Combes/Primera (layer 2 of 23-layer CCDD5 service).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/cameron-ccdd5-ditches/cameron-ccdd5-ditches.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Id` | `DOUBLE` | 0.26% | Source attribute `Id` (DOUBLE; publisher has not released a separate field definition). |
| `Entities` | `VARCHAR` | 0.0% | Source attribute `Entities` (VARCHAR; publisher has not released a separate field definition). |
| `Name` | `VARCHAR` | 66.84% | Source attribute `Name` (VARCHAR; publisher has not released a separate field definition). |
| `Length` | `DOUBLE` | 0.0% | Source attribute `Length` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- One upstream feature had null/invalid geometry and was omitted during conversion (`383` valid features retained from `384` upstream records).

## License & Provenance

- **Producer:** Cameron County Drainage District No. 5
- **Upstream source:** [https://services5.arcgis.com/5A9HH2gIluoS4N59/arcgis/rest/services/CCDD5_District_Map_WFL1/FeatureServer/2](https://services5.arcgis.com/5A9HH2gIluoS4N59/arcgis/rest/services/CCDD5_District_Map_WFL1/FeatureServer/2)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `383`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

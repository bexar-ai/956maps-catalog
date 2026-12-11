# RGVMPO Highway Freight & Intermodal Network

**[Open in data browser](https://956maps.com/#/transportation-and-borders/rgvmpo-freight-network/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

85 RGV Highway Freight Network corridors (40 in Cameron County; sibling layers 0, 1, 4 cover Seaports, Border Crossings, Railroads).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-freight-network/rgvmpo-freight-network.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `RTE_NM` | `VARCHAR` | 0.0% | Source attribute `RTE_NM` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Rio Grande Valley Metropolitan Planning Organization
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/2024_Freight_and_Intermodal_Planning/FeatureServer/3](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/2024_Freight_and_Intermodal_Planning/FeatureServer/3)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `44`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

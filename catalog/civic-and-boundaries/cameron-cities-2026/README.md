# Cameron County Incorporated Municipalities (All 19 Cities incl. Starbase TX)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cameron-cities-2026/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Authoritative countywide municipal boundary polygons for all 19 incorporated Cameron County cities: Brownsville, Harlingen, San Benito, Los Fresnos, La Feria, Primera, Port Isabel, Laguna Vista, Combes, Rancho Viejo, Santa Rosa, South Padre Island, Rio Hondo, Palm Valley, Los Indios, Indian Lake, Bayview, Rangerville, and Starbase (inc. May 2025).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-cities-2026/cameron-cities-2026.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `CITY` | `VARCHAR` | 0.0% | Source attribute `CITY` (VARCHAR; publisher has not released a separate field definition). |
| `POPULATION` | `BIGINT` | 0.0% | Source attribute `POPULATION` (BIGINT; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Cameron County CCDOT GIS
- **Upstream source:** [https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/Cities/FeatureServer/0](https://services5.arcgis.com/p65BQlkv8na0Y5l9/arcgis/rest/services/Cities/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `19`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

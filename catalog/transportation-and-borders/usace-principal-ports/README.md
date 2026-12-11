# USACE Principal Ports — Port of Brownsville (#41) & Port of Harlingen (#123)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/usace-principal-ports/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

USACE Waterborne Commerce Principal Port polygons and freight tonnage rankings for Cameron County: Port of Brownsville (Rank #41 U.S. port, 11.26M short tons — 7.76M foreign / 3.50M domestic) and Port of Harlingen Authority (Rank #123, 1.99M short tons).

## Units & Domain Notes

Cargo throughput columns (`TOTAL`, `DOMESTIC`, `FOREIGN_`, `IMPORTS`, `EXPORTS`) are in **short tons** (2,000 lbs).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/usace-principal-ports/usace-principal-ports.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `RANK` | `BIGINT` | 0.0% | U.S. national Principal Port tonnage rank. |
| `PORT` | `BIGINT` | 0.0% | Source attribute `PORT` (BIGINT; publisher has not released a separate field definition). |
| `TYPE` | `VARCHAR` | 0.0% | Source attribute `TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `PORTNAME` | `VARCHAR` | 0.0% | Source attribute `PORTNAME` (VARCHAR; publisher has not released a separate field definition). |
| `TOTAL` | `BIGINT` | 0.0% | Total annual waterborne commerce in **short tons**. |
| `DOMESTIC` | `BIGINT` | 0.0% | Domestic annual commerce in **short tons**. |
| `FOREIGN_` | `BIGINT` | 0.0% | Foreign annual commerce in **short tons**. |
| `IMPORTS` | `BIGINT` | 0.0% | Source attribute `IMPORTS` (BIGINT; publisher has not released a separate field definition). |
| `EXPORTS` | `BIGINT` | 0.0% | Source attribute `EXPORTS` (BIGINT; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** USACE Waterborne Commerce Statistics Center
- **Upstream source:** [https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/Principal_Ports/FeatureServer/0](https://services7.arcgis.com/n1YM8pTrFmm7L4hs/arcgis/rest/services/Principal_Ports/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `2`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

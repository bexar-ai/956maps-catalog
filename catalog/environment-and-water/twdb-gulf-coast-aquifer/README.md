# TWDB Major Aquifers — Gulf Coast Aquifer (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/twdb-gulf-coast-aquifer/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Texas Water Development Board (TWDB) Major Aquifer boundary for the Gulf Coast Aquifer system clipped to Cameron County.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/twdb-gulf-coast-aquifer/twdb-gulf-coast-aquifer.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `AquiferName` | `VARCHAR` | 0.0% | Source attribute `AquiferName` (VARCHAR; publisher has not released a separate field definition). |
| `MajorAquiferId` | `BIGINT` | 0.0% | Source attribute `MajorAquiferId` (BIGINT; publisher has not released a separate field definition). |
| `AquiferNumName` | `VARCHAR` | 0.0% | Source attribute `AquiferNumName` (VARCHAR; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** Texas Water Development Board (TWDB)
- **Upstream source:** [https://www.twdb.texas.gov/mapping/gisdata.asp](https://www.twdb.texas.gov/mapping/gisdata.asp)
- **License:** `other` ([Terms of Use](https://www.twdb.texas.gov/mapping/gisdata.asp))
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 1
- **PMTiles zoom range:** z8–z9
- **Mirror sync timestamp:** See `updated` in `collection.json`.

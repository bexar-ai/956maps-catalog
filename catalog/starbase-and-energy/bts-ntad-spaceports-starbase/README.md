# FAA / USDOT Commercial Spaceports — SpaceX Boca Chica (Starbase TX)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/bts-ntad-spaceports-starbase/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official USDOT Bureau of Transportation Statistics (NTAD) and FAA Office of Commercial Space Transportation (AST) commercial spaceport location for SpaceX Starbase (`Boca Chica | SpaceX`, Private Exclusive Use launch site).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/bts-ntad-spaceports-starbase/bts-ntad-spaceports-starbase.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Name` | `VARCHAR` | 0.0% | Source attribute `Name` (VARCHAR; publisher has not released a separate field definition). |
| `Address` | `VARCHAR` | 0.0% | Source attribute `Address` (VARCHAR; publisher has not released a separate field definition). |
| `State` | `VARCHAR` | 0.0% | Source attribute `State` (VARCHAR; publisher has not released a separate field definition). |
| `License` | `VARCHAR` | 0.0% | Source attribute `License` (VARCHAR; publisher has not released a separate field definition). |
| `Launch_Type` | `VARCHAR` | 0.0% | Source attribute `Launch_Type` (VARCHAR; publisher has not released a separate field definition). |
| `X` | `DOUBLE` | 0.0% | Source attribute `X` (DOUBLE; publisher has not released a separate field definition). |
| `Y` | `DOUBLE` | 0.0% | Source attribute `Y` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** USDOT Bureau of Transportation Statistics (NTAD) / FAA AST
- **Upstream source:** [https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_Spaceports/FeatureServer/0](https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_Spaceports/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `1`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

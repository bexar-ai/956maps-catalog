# HUD / Texas Border Colonias Communities

**[Open in data browser](https://956maps.com/#/economy-and-housing/hud-colonias-points/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

174 HUD / Texas Border Colonias community point locations strictly inside Cameron County, Texas.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-colonias-points/hud-colonias-points.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `STUSAB` | `VARCHAR` | 0.0% | Source attribute `STUSAB` (VARCHAR; publisher has not released a separate field definition). |
| `NAME` | `VARCHAR` | 0.0% | Source attribute `NAME` (VARCHAR; publisher has not released a separate field definition). |
| `ID` | `VARCHAR` | 0.0% | Source attribute `ID` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Clipped strictly to the Cameron County boundary polygon (removed 75 Hidalgo/Willacy spillover points from the original 249-row bbox extract; 174 Cameron County points retained) and updated collection description row counts accordingly.

## License & Provenance

- **Producer:** U.S. Department of Housing and Urban Development
- **Upstream source:** [https://services.arcgis.com/VTyQ9soqVukalItT/arcgis/rest/services/COLONIAS_COMMUNITIES/FeatureServer/2](https://services.arcgis.com/VTyQ9soqVukalItT/arcgis/rest/services/COLONIAS_COMMUNITIES/FeatureServer/2)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `249`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

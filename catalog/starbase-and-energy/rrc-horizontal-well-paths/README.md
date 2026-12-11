# Texas RRC Horizontal & Directional Oil/Gas Well Paths (Cameron County)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/rrc-horizontal-well-paths/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Railroad Commission of Texas (RRC) subsurface horizontal and directional wellbore trajectory lines in the Cameron County area.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/rrc-horizontal-well-paths/rrc-horizontal-well-paths.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `QUADNUM` | `INTEGER` | 100.0% | Source attribute `QUADNUM` (INTEGER; publisher has not released a separate field definition). |
| `SHAPE.LEN` | `DOUBLE` | 0.0% | Source attribute `SHAPE.LEN` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Railroad Commission of Texas (RRC)
- **Upstream source:** [https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/10](https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/10)
- **License:** `other` ([Terms of Use](https://www.rrc.texas.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `102`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

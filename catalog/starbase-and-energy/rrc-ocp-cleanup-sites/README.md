# Texas RRC Operator Cleanup Program (OCP) Remediation Sites (Cameron County)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/rrc-ocp-cleanup-sites/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Railroad Commission of Texas (RRC) Operator Cleanup Program (OCP) oilfield environmental assessment and remediation sites in Cameron County.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/rrc-ocp-cleanup-sites/rrc-ocp-cleanup-sites.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `SITE_NAME` | `VARCHAR` | 0.0% | Source attribute `SITE_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `LATITUDE` | `DOUBLE` | 0.0% | Source attribute `LATITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `LONGITUDE` | `DOUBLE` | 0.0% | Source attribute `LONGITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `COUNTY` | `VARCHAR` | 0.0% | Source attribute `COUNTY` (VARCHAR; publisher has not released a separate field definition). |
| `DISTRICT` | `VARCHAR` | 0.0% | Source attribute `DISTRICT` (VARCHAR; publisher has not released a separate field definition). |
| `STATUS` | `VARCHAR` | 0.0% | Source attribute `STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `OCP_ID` | `BIGINT` | 0.0% | Source attribute `OCP_ID` (BIGINT; publisher has not released a separate field definition). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Railroad Commission of Texas (RRC)
- **Upstream source:** [https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/33](https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/33)
- **License:** `other` ([Terms of Use](https://www.rrc.texas.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `3`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

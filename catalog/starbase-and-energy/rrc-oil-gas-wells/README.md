# Texas RRC Oil & Gas Wells (Cameron County — with Orphan & Injection Flags)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/rrc-oil-gas-wells/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Railroad Commission of Texas (RRC) oil and gas well surface locations strictly in Cameron County (`API LIKE '061%'`), enriched with boolean `is_orphan_well` (RRC Layer 2) and `is_injection_disposal` (RRC Layer 4) regulatory flags.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/rrc-oil-gas-wells/rrc-oil-gas-wells.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `UNIQID` | `BIGINT` | 0.0% | Source attribute `UNIQID` (BIGINT; publisher has not released a separate field definition). |
| `API` | `VARCHAR` | 0.0% | Texas RRC 8-digit county+well API number (`061` prefix = Cameron County). |
| `GIS_API5` | `VARCHAR` | 51.74% | Source attribute `GIS_API5` (VARCHAR; publisher has not released a separate field definition). |
| `GIS_WELL_NUMBER` | `VARCHAR` | 0.87% | Source attribute `GIS_WELL_NUMBER` (VARCHAR; publisher has not released a separate field definition). |
| `SYMNUM` | `BIGINT` | 0.0% | Source attribute `SYMNUM` (BIGINT; publisher has not released a separate field definition). |
| `GIS_SYMBOL_DESCRIPTION` | `VARCHAR` | 0.0% | Well status and type description (Gas Well, Dry Hole, Plugged, Injection, etc.). |
| `RELIAB` | `VARCHAR` | 0.0% | Source attribute `RELIAB` (VARCHAR; publisher has not released a separate field definition). |
| `GIS_LOCATION_SOURCE` | `VARCHAR` | 0.0% | Source attribute `GIS_LOCATION_SOURCE` (VARCHAR; publisher has not released a separate field definition). |
| `GIS_LAT27` | `DOUBLE` | 0.0% | Source attribute `GIS_LAT27` (DOUBLE; publisher has not released a separate field definition). |
| `GIS_LONG27` | `DOUBLE` | 0.0% | Source attribute `GIS_LONG27` (DOUBLE; publisher has not released a separate field definition). |
| `GIS_LAT83` | `DOUBLE` | 0.0% | Source attribute `GIS_LAT83` (DOUBLE; publisher has not released a separate field definition). |
| `GIS_LONG83` | `DOUBLE` | 0.0% | Source attribute `GIS_LONG83` (DOUBLE; publisher has not released a separate field definition). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `is_orphan_well` | `BOOLEAN` | 0.0% | Boolean flag: `true` if well API appears in RRC Orphan Wells (Layer 2). |
| `is_injection_disposal` | `BOOLEAN` | 0.0% | Boolean flag: `true` if well API appears in RRC Injection/Disposal Wells (Layer 4). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream `API` is truncated to the 3-digit county code `'061'` on 238 of 460 wells (51.7%) where `GIS_API5` is also `NULL`; use `UNIQID` as the stable well identifier.

## License & Provenance

- **Producer:** Railroad Commission of Texas (RRC)
- **Upstream source:** [https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/1](https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/1)
- **License:** `other` ([Terms of Use](https://www.rrc.texas.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `460`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

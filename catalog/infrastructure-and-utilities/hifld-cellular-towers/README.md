# HIFLD / FCC Cellular Communications Towers (Cameron County)

**[Open in data browser](https://956maps.com/#/infrastructure-and-utilities/hifld-cellular-towers/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

FCC-licensed cellular communications tower sites across Brownsville, Harlingen, San Benito, South Padre Island, Port Isabel, and Starbase corridors in Cameron County.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/infrastructure-and-utilities/hifld-cellular-towers/hifld-cellular-towers.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | FID (source field `OBJECTID`). |
| `UniqSysID` | `BIGINT` | 0.0% | Source attribute `UniqSysID` (BIGINT; publisher has not released a separate field definition). |
| `Licensee` | `VARCHAR` | 0.0% | Source attribute `Licensee` (VARCHAR; publisher has not released a separate field definition). |
| `Callsign` | `VARCHAR` | 0.0% | Source attribute `Callsign` (VARCHAR; publisher has not released a separate field definition). |
| `LocNum` | `BIGINT` | 0.0% | Source attribute `LocNum` (BIGINT; publisher has not released a separate field definition). |
| `LatDeg` | `BIGINT` | 0.0% | Source attribute `LatDeg` (BIGINT; publisher has not released a separate field definition). |
| `LatMin` | `BIGINT` | 0.0% | Source attribute `LatMin` (BIGINT; publisher has not released a separate field definition). |
| `LatSec` | `DOUBLE` | 0.0% | Source attribute `LatSec` (DOUBLE; publisher has not released a separate field definition). |
| `LatDir` | `VARCHAR` | 0.0% | Source attribute `LatDir` (VARCHAR; publisher has not released a separate field definition). |
| `LonDeg` | `BIGINT` | 0.0% | Source attribute `LonDeg` (BIGINT; publisher has not released a separate field definition). |
| `LonMin` | `BIGINT` | 0.0% | Source attribute `LonMin` (BIGINT; publisher has not released a separate field definition). |
| `LonSec` | `DOUBLE` | 0.0% | Source attribute `LonSec` (DOUBLE; publisher has not released a separate field definition). |
| `LonDir` | `VARCHAR` | 0.0% | Source attribute `LonDir` (VARCHAR; publisher has not released a separate field definition). |
| `LocAdd` | `VARCHAR` | 0.0% | Source attribute `LocAdd` (VARCHAR; publisher has not released a separate field definition). |
| `LocCity` | `VARCHAR` | 0.0% | Source attribute `LocCity` (VARCHAR; publisher has not released a separate field definition). |
| `LocCounty` | `VARCHAR` | 0.0% | Source attribute `LocCounty` (VARCHAR; publisher has not released a separate field definition). |
| `LocState` | `VARCHAR` | 0.0% | Source attribute `LocState` (VARCHAR; publisher has not released a separate field definition). |
| `Nepa` | `VARCHAR` | 0.0% | Source attribute `Nepa` (VARCHAR; publisher has not released a separate field definition). |
| `TowReg` | `BIGINT` | 0.0% | Source attribute `TowReg` (BIGINT; publisher has not released a separate field definition). |
| `SupStruc` | `DOUBLE` | 0.0% | Supporting structure height in **meters** (FCC ASR). |
| `AllStruc` | `DOUBLE` | 0.0% | Overall structure height including antenna in **meters** (FCC ASR). |
| `StrucType` | `VARCHAR` | 0.0% | Source attribute `StrucType` (VARCHAR; publisher has not released a separate field definition). |
| `LicStatus` | `VARCHAR` | 0.0% | Source attribute `LicStatus` (VARCHAR; publisher has not released a separate field definition). |
| `latdec` | `DOUBLE` | 0.0% | Source attribute `latdec` (DOUBLE; publisher has not released a separate field definition). |
| `londec` | `DOUBLE` | 0.0% | Source attribute `londec` (DOUBLE; publisher has not released a separate field definition). |
| `url` | `VARCHAR` | 0.0% | Source attribute `url` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Corrupted upstream `QZone` column (contained a stringified 24,929-row pandas Series representation across all 45 rows) was dropped.
- Structure height fields `SupStruc` and `AllStruc` are reported in **meters** per FCC Antenna Structure Registration (ASR) specifications.
- Seven towers fall outside Cameron County boundaries (4 in Willacy County, 3 in Hidalgo County), including one `LocCity='LAFERIA'` record labeled `LocCounty='HIDALGO'` upstream.

## License & Provenance

- **Producer:** DHS HIFLD / FCC via Geoplatform
- **Upstream source:** [https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/Cellular_Towers_in_the_United_States/FeatureServer/0](https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/Cellular_Towers_in_the_United_States/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `45`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

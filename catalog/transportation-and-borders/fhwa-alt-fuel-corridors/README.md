# FHWA Alternative Fuel Corridors (I-69E / US-77 & I-2 — Cameron County)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/fhwa-alt-fuel-corridors/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

FHWA designated Alternative Fuel Corridors (EV charging, CNG/LNG, hydrogen readiness) along I-69E / US-77 and I-2 in Cameron County.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/fhwa-alt-fuel-corridors/fhwa-alt-fuel-corridors.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `LENGTH` | `DOUBLE` | 0.0% | Source attribute `LENGTH` (DOUBLE; publisher has not released a separate field definition). |
| `AFC_NUMBER` | `VARCHAR` | 0.0% | Source attribute `AFC_NUMBER` (VARCHAR; publisher has not released a separate field definition). |
| `ROADTYPE` | `VARCHAR` | 0.0% | Source attribute `ROADTYPE` (VARCHAR; publisher has not released a separate field definition). |
| `NUMBER` | `VARCHAR` | 0.0% | Source attribute `NUMBER` (VARCHAR; publisher has not released a separate field definition). |
| `PRIMARY_NA` | `VARCHAR` | 0.0% | Source attribute `PRIMARY_NA` (VARCHAR; publisher has not released a separate field definition). |
| `ALT_NAME_1` | `VARCHAR` | 50.0% | Source attribute `ALT_NAME_1` (VARCHAR; publisher has not released a separate field definition). |
| `ALT_NAME_2` | `VARCHAR` | 50.0% | Source attribute `ALT_NAME_2` (VARCHAR; publisher has not released a separate field definition). |
| `LOCAL_NAME` | `INTEGER` | 100.0% | Source attribute `LOCAL_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `STATE` | `VARCHAR` | 0.0% | Source attribute `STATE` (VARCHAR; publisher has not released a separate field definition). |
| `ALTFUEL_RO` | `BIGINT` | 0.0% | Source attribute `ALTFUEL_RO` (BIGINT; publisher has not released a separate field definition). |
| `EV_ROUND` | `BIGINT` | 0.0% | Source attribute `EV_ROUND` (BIGINT; publisher has not released a separate field definition). |
| `EV` | `BIGINT` | 0.0% | Source attribute `EV` (BIGINT; publisher has not released a separate field definition). |
| `ELECTRICVE` | `VARCHAR` | 0.0% | Source attribute `ELECTRICVE` (VARCHAR; publisher has not released a separate field definition). |
| `CNG_ROUND` | `BIGINT` | 0.0% | Source attribute `CNG_ROUND` (BIGINT; publisher has not released a separate field definition). |
| `CNG` | `BIGINT` | 0.0% | Source attribute `CNG` (BIGINT; publisher has not released a separate field definition). |
| `COMNATURAL` | `VARCHAR` | 0.0% | Source attribute `COMNATURAL` (VARCHAR; publisher has not released a separate field definition). |
| `LNG_ROUND` | `BIGINT` | 0.0% | Source attribute `LNG_ROUND` (BIGINT; publisher has not released a separate field definition). |
| `LNG` | `BIGINT` | 0.0% | Source attribute `LNG` (BIGINT; publisher has not released a separate field definition). |
| `LIQNATURAL` | `VARCHAR` | 0.0% | Source attribute `LIQNATURAL` (VARCHAR; publisher has not released a separate field definition). |
| `LPG_ROUND` | `BIGINT` | 0.0% | Source attribute `LPG_ROUND` (BIGINT; publisher has not released a separate field definition). |
| `LPG` | `BIGINT` | 0.0% | Source attribute `LPG` (BIGINT; publisher has not released a separate field definition). |
| `PROPANE` | `VARCHAR` | 0.0% | Source attribute `PROPANE` (VARCHAR; publisher has not released a separate field definition). |
| `HY_ROUND` | `BIGINT` | 0.0% | Source attribute `HY_ROUND` (BIGINT; publisher has not released a separate field definition). |
| `HY` | `BIGINT` | 0.0% | Source attribute `HY` (BIGINT; publisher has not released a separate field definition). |
| `HYDROGEN` | `VARCHAR` | 50.0% | Source attribute `HYDROGEN` (VARCHAR; publisher has not released a separate field definition). |
| `Len_miles` | `DOUBLE` | 0.0% | Source attribute `Len_miles` (DOUBLE; publisher has not released a separate field definition). |
| `NOT_NHS` | `BIGINT` | 0.0% | Source attribute `NOT_NHS` (BIGINT; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Federal Highway Administration (FHWA) / USDOT BTS NTAD
- **Upstream source:** [https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_Alternative_Fuel_Corridors/FeatureServer/0](https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_Alternative_Fuel_Corridors/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `2`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

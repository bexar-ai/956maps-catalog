# EIA Cross-Border Energy Liquids Pipeline Crossing (Cameron County / U.S.–Mexico)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/eia-energy-border-crossings/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

EIA U.S.–Mexico cross-border energy liquids pipeline border crossing located in Cameron County.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/eia-energy-border-crossings/eia-energy-border-crossings.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Feature ID (source field `FID`). |
| `FID_1` | `BIGINT` | 0.0% | Source attribute `FID_1` (BIGINT; publisher has not released a separate field definition). |
| `Pipeline` | `VARCHAR` | 0.0% | Source attribute `Pipeline` (VARCHAR; publisher has not released a separate field definition). |
| `Owner` | `VARCHAR` | 0.0% | Source attribute `Owner` (VARCHAR; publisher has not released a separate field definition). |
| `Latitude` | `DOUBLE` | 0.0% | Source attribute `Latitude` (DOUBLE; publisher has not released a separate field definition). |
| `Longitude` | `DOUBLE` | 0.0% | Source attribute `Longitude` (DOUBLE; publisher has not released a separate field definition). |
| `City` | `VARCHAR` | 0.0% | Source attribute `City` (VARCHAR; publisher has not released a separate field definition). |
| `County` | `VARCHAR` | 0.0% | Source attribute `County` (VARCHAR; publisher has not released a separate field definition). |
| `State` | `VARCHAR` | 0.0% | Source attribute `State` (VARCHAR; publisher has not released a separate field definition). |
| `FrmState` | `VARCHAR` | 0.0% | From State (source field `FrmState`). |
| `FrmCountry` | `VARCHAR` | 0.0% | From Country (source field `FrmCountry`). |
| `ToState` | `VARCHAR` | 0.0% | To State (source field `ToState`). |
| `ToCountry` | `VARCHAR` | 0.0% | To Country (source field `ToCountry`). |
| `TypeProd` | `VARCHAR` | 0.0% | Product Type (source field `TypeProd`). |
| `Num_Pipes` | `BIGINT` | 0.0% | Number of Pipes (source field `Num_Pipes`). |
| `Diameter` | `VARCHAR` | 0.0% | Diameter of Pipes (source field `Diameter`). |
| `MaxOpPress` | `BIGINT` | 0.0% | Maximum Operating Pressure (source field `MaxOpPress`). |
| `Source` | `VARCHAR` | 0.0% | Source attribute `Source` (VARCHAR; publisher has not released a separate field definition). |
| `Period` | `BIGINT` | 0.0% | Source attribute `Period` (BIGINT; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream EIA energy border crossing snapshot carries `Period = 2017`.

## License & Provenance

- **Producer:** U.S. Energy Information Administration (EIA) via HIFLD Geoplatform
- **Upstream source:** [https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/Energy_Liquids_Border_Crossings_in_North_America/FeatureServer/0](https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/Energy_Liquids_Border_Crossings_in_North_America/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `1`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

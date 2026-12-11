# EIA Utility-Scale Power Plants — Wind, Solar, Gas & Battery Storage (Cameron County)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/eia-power-plants/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

U.S. Energy Information Administration (EIA) utility-scale electric generating plants (>1 MW) in the Cameron County ERCOT corridor (>1,350 MW total), spanning major wind farms (Los Vientos 1A/1B, La Chalupa, Cameron Wind 1, Palmas Wind, San Roman), utility solar (Nebula Solar 135 MW, Vancourt Solar 45 MW), Silas Ray natural gas plant, and grid-scale BESS battery storage sites. Includes `in_cameron_county` flag distinguishing exact Cameron plants from border Willacy/Hidalgo wind farms.

## Units & Domain Notes

All capacity fields (`Install_MW`, `Total_MW`, `Wind_MW`, `Solar_MW`, `NG_MW`, `Bat_MW`) are in **megawatts (MW)**.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/eia-power-plants/eia-power-plants.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Internal Power Plant Feature Identifier (source field `FID`). |
| `OBJECTID` | `BIGINT` | 0.0% | Object ID (source field `OBJECTID`). |
| `Plant_Code` | `BIGINT` | 0.0% | Energy Information Administration (EIA) Power Plant Identification Number (source field `Plant_Code`). |
| `Plant_Name` | `VARCHAR` | 0.0% | Electric Power Plant Name (source field `Plant_Name`). |
| `Utility_ID` | `BIGINT` | 0.0% | Energy Information Administration (EIA) Utility Identifier (source field `Utility_ID`). |
| `Utility_Na` | `VARCHAR` | 0.0% | Operating Utility Name (source field `Utility_Na`). |
| `sector_nam` | `VARCHAR` | 0.0% | Electric Power Sector (source field `sector_nam`). |
| `Street_Add` | `VARCHAR` | 0.0% | Plant Street Address (source field `Street_Add`). |
| `City` | `VARCHAR` | 0.0% | Plant City Location (source field `City`). |
| `County` | `VARCHAR` | 0.0% | Plant County Location (source field `County`). |
| `State` | `VARCHAR` | 0.0% | Plant State Location (source field `State`). |
| `Zip` | `VARCHAR` | 0.0% | Plant ZIP Code (source field `Zip`). |
| `PrimSource` | `VARCHAR` | 0.0% | Primary energy source (`wind`, `solar`, `natural gas`, `batteries`, `petroleum`). |
| `source_des` | `VARCHAR` | 0.0% | Energy Source Description (source field `source_des`). |
| `tech_desc` | `VARCHAR` | 0.0% | Generation Technology Description (source field `tech_desc`). |
| `Install_MW` | `DOUBLE` | 0.0% | Nameplate installed generating capacity in **megawatts (MW)**. |
| `Total_MW` | `DOUBLE` | 0.0% | Net summer generating capacity in **megawatts (MW)**. |
| `Bat_MW` | `DOUBLE` | 0.0% | Battery Storage Capacity (Megawatts) (source field `Bat_MW`). |
| `Bio_MW` | `BIGINT` | 0.0% | Biomass Generation Capacity (Megawatts) (source field `Bio_MW`). |
| `Coal_MW` | `BIGINT` | 0.0% | Coal-Fired Generation Capacity (Megawatts) (source field `Coal_MW`). |
| `Geo_MW` | `BIGINT` | 0.0% | Geothermal Generation Capacity (Megawatts) (source field `Geo_MW`). |
| `Hydro_MW` | `BIGINT` | 0.0% | Hydroelectric Generation Capacity (Megawatts) (source field `Hydro_MW`). |
| `HydroPS_MW` | `BIGINT` | 0.0% | Pumped Storage Hydroelectric Capacity (Megawatts) (source field `HydroPS_MW`). |
| `NG_MW` | `DOUBLE` | 0.0% | Natural Gas Generation Capacity (Megawatts) (source field `NG_MW`). |
| `Nuclear_MW` | `BIGINT` | 0.0% | Nuclear Generation Capacity (Megawatts) (source field `Nuclear_MW`). |
| `Crude_MW` | `DOUBLE` | 0.0% | Petroleum-Fired Generation Capacity (Megawatts) (source field `Crude_MW`). |
| `Solar_MW` | `BIGINT` | 0.0% | Solar Generation Capacity (Megawatts) (source field `Solar_MW`). |
| `Wind_MW` | `DOUBLE` | 0.0% | Wind Generation Capacity (Megawatts) (source field `Wind_MW`). |
| `Other_MW` | `BIGINT` | 0.0% | Other Generation Capacity (Megawatts) (source field `Other_MW`). |
| `Source` | `VARCHAR` | 0.0% | Energy Information Administration (EIA) Data Source Surveys (source field `Source`). |
| `Period` | `VARCHAR` | 0.0% | Data Reporting Period (source field `Period`). |
| `Longitude` | `DOUBLE` | 0.0% | Plant Longitude (source field `Longitude`). |
| `Latitude` | `DOUBLE` | 0.0% | Plant Latitude (source field `Latitude`). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `in_cameron_county` | `BOOLEAN` | 0.0% | Boolean flag: `true` if `County = 'Cameron'`, `false` for adjacent Willacy/Hidalgo border plants in the padded bbox. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- `Zip` was converted from integer to clean 5-character `VARCHAR`.
- `Nebula Solar` (135 MW) and `Vancourt Solar Interconnections` (45 MW) share identical coordinates `(-97.798453, 26.090103)` upstream (co-located interconnection). Six of 21 plants in the regional extract lie in adjacent Willacy/Hidalgo counties.

## License & Provenance

- **Producer:** U.S. Energy Information Administration (EIA) via HIFLD Geoplatform
- **Upstream source:** [https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/Power_Plants_in_the_US/FeatureServer/0](https://services2.arcgis.com/FiaPA4ga0iQKduv3/arcgis/rest/services/Power_Plants_in_the_US/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `21`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

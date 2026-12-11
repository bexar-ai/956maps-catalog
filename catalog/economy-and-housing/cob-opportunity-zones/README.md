# Cameron County Federal Opportunity Zones

**[Open in data browser](https://956maps.com/#/economy-and-housing/cob-opportunity-zones/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

20 designated Opportunity Zone census tracts across Cameron County.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/cob-opportunity-zones/cob-opportunity-zones.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `STATE_ABBR` | `VARCHAR` | 0.0% | State Abbreviation (source field `STATE_ABBR`). |
| `STATE_FIPS` | `VARCHAR` | 0.0% | State FIPS Code (source field `STATE_FIPS`). |
| `COUNTY_FIPS` | `VARCHAR` | 0.0% | County FIPS Code (source field `COUNTY_FIPS`). |
| `STCOFIPS` | `VARCHAR` | 0.0% | State and County FIPS Code (source field `STCOFIPS`). |
| `TRACT_FIPS` | `VARCHAR` | 0.0% | Tract FIPS Code (source field `TRACT_FIPS`). |
| `FIPS` | `VARCHAR` | 0.0% | FIPS Code (source field `FIPS`). |
| `POPULATION` | `BIGINT` | 0.0% | 2023 Total Population (source field `POPULATION`). |
| `POP_SQMI` | `DOUBLE` | 0.0% | Persons per square mile (source field `POP_SQMI`). |
| `SQMI` | `DOUBLE` | 0.0% | Area in square miles (source field `SQMI`). |
| `POPULATION_2020` | `BIGINT` | 0.0% | 2020 Total Population (source field `POPULATION_2020`). |
| `POP20_SQMI` | `DOUBLE` | 0.0% | 2020 Population Density (source field `POP20_SQMI`). |
| `Census_Tract_Number` | `VARCHAR` | 0.0% | Census Tract Number (source field `Census_Tract_Number`). |
| `QOZID` | `VARCHAR` | 0.0% | Source attribute `QOZID` (VARCHAR; publisher has not released a separate field definition). |
| `State_or_Territory` | `VARCHAR` | 0.0% | State or Territory (source field `State_or_Territory`). |
| `County_or_County_Equivalent_Ent` | `VARCHAR` | 0.0% | County or County-Equivalent Entity (source field `County_or_County_Equivalent_Ent`). |
| `Rural_QOZ` | `VARCHAR` | 0.0% | Rural QOZ (source field `Rural_QOZ`). |
| `ObjectID_1` | `BIGINT` | 0.0% | ObjectID (source field `ObjectID_1`). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |


## Known Upstream Notes

- Census tract vintage: these 20 City of Brownsville Opportunity Zone polygons use **2020 Census tract identifiers** (`QOZID` ending `-27`), whereas federal statutory TCJA zones in `hud-opportunity-zones-cameron` (16 tracts) use **2010 Census tracts (`GEOID10`)**. Only 2 tract IDs match directly between the two layers.

## License & Provenance

- **Producer:** City of Brownsville GIS / U.S. Treasury CDFI
- **Upstream source:** [https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Cameron_County_Opportunity_Zones_2/FeatureServer/0](https://services2.arcgis.com/6oaLMZEZlktbQpyi/arcgis/rest/services/Cameron_County_Opportunity_Zones_2/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326` (WGS84 decimal degrees)
- **Rows:** 20
- **PMTiles zoom range:** z8–z11
- **Mirror sync timestamp:** See `updated` in `collection.json`.

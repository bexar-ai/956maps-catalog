# HUD Qualified Opportunity Zones (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/hud-opportunity-zones-cameron/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Official federal US HUD Qualified Opportunity Zone census tracts in Cameron County, Texas (16 tracts across Brownsville, Harlingen, San Benito, and the Port of Brownsville corridor).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/hud-opportunity-zones-cameron/hud-opportunity-zones-cameron.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `INTEGER` | 0.0% | Source attribute `OBJECTID` (INTEGER; publisher has not released a separate field definition). |
| `GEOID10` | `VARCHAR` | 0.0% | Source attribute `GEOID10` (VARCHAR; publisher has not released a separate field definition). |
| `STATE` | `VARCHAR` | 0.0% | Source attribute `STATE` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTY` | `VARCHAR` | 0.0% | Source attribute `COUNTY` (VARCHAR; publisher has not released a separate field definition). |
| `TRACT` | `VARCHAR` | 0.0% | Source attribute `TRACT` (VARCHAR; publisher has not released a separate field definition). |
| `STUSAB` | `VARCHAR` | 0.0% | Source attribute `STUSAB` (VARCHAR; publisher has not released a separate field definition). |
| `STATE_NAME` | `VARCHAR` | 0.0% | Source attribute `STATE_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `Rural` | `VARCHAR` | 0.0% | Source attribute `Rural` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |


## Known Upstream Notes

- Census tract vintage: these 16 statutory 2018 TCJA Opportunity Zones use **2010 Census tracts (`GEOID10`)**. Do not inner-join directly on 2020 tract `GEOID`s without a 2010→2020 crosswalk or spatial join.
- Compare with `cob-opportunity-zones` (20 Brownsville-area polygons using 2020 Census tracts / local QOZ 2.0 identifiers ending `-27`; only 2 GEOIDs match directly between the two files).

## License & Provenance

- **Producer:** US Department of Housing and Urban Development (HUD)
- **Upstream source:** [https://opportunityzones.hud.gov/](https://opportunityzones.hud.gov/)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

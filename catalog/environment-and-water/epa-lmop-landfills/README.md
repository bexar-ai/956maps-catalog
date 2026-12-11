# EPA LMOP Municipal Solid Waste Landfills (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/epa-lmop-landfills/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

U.S. EPA Landfill Methane Outreach Program (LMOP) municipal solid waste landfill inventory for Cameron County (City of Brownsville Municipal Landfill) with waste-in-place tonnage and landfill gas attributes.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-lmop-landfills/epa-lmop-landfills.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `category` | `VARCHAR` | 0.0% | Source attribute `category` (VARCHAR; publisher has not released a separate field definition). |
| `ghgrp_id` | `BIGINT` | 0.0% | Source attribute `ghgrp_id` (BIGINT; publisher has not released a separate field definition). |
| `landfill_name` | `VARCHAR` | 0.0% | Source attribute `landfill_name` (VARCHAR; publisher has not released a separate field definition). |
| `county_state` | `VARCHAR` | 0.0% | Source attribute `county_state` (VARCHAR; publisher has not released a separate field definition). |
| `landfill_owner_org` | `VARCHAR` | 0.0% | Source attribute `landfill_owner_org` (VARCHAR; publisher has not released a separate field definition). |
| `year_landfill_opened` | `BIGINT` | 0.0% | Source attribute `year_landfill_opened` (BIGINT; publisher has not released a separate field definition). |
| `landfill_closure_year` | `BIGINT` | 0.0% | Source attribute `landfill_closure_year` (BIGINT; publisher has not released a separate field definition). |
| `current_landfill_status` | `VARCHAR` | 0.0% | Source attribute `current_landfill_status` (VARCHAR; publisher has not released a separate field definition). |
| `landfill_design_cap` | `BIGINT` | 0.0% | Source attribute `landfill_design_cap` (BIGINT; publisher has not released a separate field definition). |
| `waste_in_place_tons` | `BIGINT` | 0.0% | Source attribute `waste_in_place_tons` (BIGINT; publisher has not released a separate field definition). |
| `waste_in_place_year` | `BIGINT` | 0.0% | Source attribute `waste_in_place_year` (BIGINT; publisher has not released a separate field definition). |
| `lfg_collection_system` | `VARCHAR` | 0.0% | Source attribute `lfg_collection_system` (VARCHAR; publisher has not released a separate field definition). |
| `lfg_collected_mmscfd` | `DOUBLE` | 0.0% | Source attribute `lfg_collected_mmscfd` (DOUBLE; publisher has not released a separate field definition). |
| `lfg_collected_year` | `BIGINT` | 0.0% | Source attribute `lfg_collected_year` (BIGINT; publisher has not released a separate field definition). |
| `latitude` | `DOUBLE` | 0.0% | Source attribute `latitude` (DOUBLE; publisher has not released a separate field definition). |
| `longitude` | `DOUBLE` | 0.0% | Source attribute `longitude` (DOUBLE; publisher has not released a separate field definition). |
| `layer` | `VARCHAR` | 0.0% | Source attribute `layer` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. EPA Landfill Methane Outreach Program (LMOP)
- **Upstream source:** [https://www.epa.gov/lmop](https://www.epa.gov/lmop)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `1`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

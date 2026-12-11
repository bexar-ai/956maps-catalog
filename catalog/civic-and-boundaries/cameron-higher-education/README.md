# Higher Education & Technical Campuses (UTRGV, TSC, TSTC Harlingen, OLLU — Cameron County)

**[Open in data browser](https://956maps.com/#/civic-and-boundaries/cameron-higher-education/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

19 higher-education, university, community college, and technical/trade campuses across Cameron County, Texas (including UTRGV Brownsville, UTRGV School of Medicine and Institute of Neuroscience in Harlingen, UTRGV Coastal Studies Lab in Port Isabel, Texas Southmost College, Texas State Technical College Harlingen, Our Lady of the Lake University RGV, and accredited career schools), combining NCES EDGE IPEDS 2025–26 and USGS National Map Structures layers.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-higher-education/cameron-higher-education.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `institution_id` | `VARCHAR` | 0.0% | Source attribute `institution_id` (VARCHAR; publisher has not released a separate field definition). |
| `name` | `VARCHAR` | 0.0% | Source attribute `name` (VARCHAR; publisher has not released a separate field definition). |
| `address` | `VARCHAR` | 0.0% | Source attribute `address` (VARCHAR; publisher has not released a separate field definition). |
| `city` | `VARCHAR` | 0.0% | Source attribute `city` (VARCHAR; publisher has not released a separate field definition). |
| `state` | `VARCHAR` | 0.0% | Source attribute `state` (VARCHAR; publisher has not released a separate field definition). |
| `zip_code` | `VARCHAR` | 0.0% | Source attribute `zip_code` (VARCHAR; publisher has not released a separate field definition). |
| `source_layer` | `VARCHAR` | 0.0% | Source attribute `source_layer` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## Known Upstream Notes

- Fixed USGS National Map Structures lowercase attribute mapping (`name`, `address`, `city`, `zipcode`, `permanent_identifier`) restoring all UTRGV, TSTC, OLLU, and technical/trade campus names and addresses.
- Deduplicated 2 institutions appearing in both NCES EDGE IPEDS and USGS Structures (`Texas Southmost College` at 80 Fort Brown and `UCAS Harlingen` at 801 N. 13th St Suite 2), retaining the NCES IPEDS records with federal UNITID identifiers.
- Upstream USGS typo preserved in raw name: `University of Texas Rio Grande Valley School of Earth, Environemntal and Earth Sciences` (Port Isabel) is spelled `Environemntal` in the USGS Structures service.

## License & Provenance

- **Producer:** USGS National Map & NCES EDGE IPEDS
- **Upstream source:** [https://nces.ed.gov/programs/edge/Geographic/SchoolLocations](https://nces.ed.gov/programs/edge/Geographic/SchoolLocations)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

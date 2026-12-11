# Cameron County GTFS Transit Routes (BTS National Transit Map: Valley Metro, BMetro, Island Metro, UTRGV)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/bts-ntm-transit-routes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

GTFS-derived fixed-route network in ArcGIS REST covering all 4 Cameron/RGV agencies (87 route records in Cameron bbox: Valley Metro NTD 60090, BMetro NTD 60014, SPI Island Metro NTD 60173, UTRGV VOLT NTD 60273). Use spatial filter to Cameron County.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-ntm-transit-routes/bts-ntm-transit-routes.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `ntd_id` | `VARCHAR` | 0.0% | Source attribute `ntd_id` (VARCHAR; publisher has not released a separate field definition). |
| `feed_id` | `VARCHAR` | 0.0% | Source attribute `feed_id` (VARCHAR; publisher has not released a separate field definition). |
| `shape_id` | `VARCHAR` | 0.0% | Source attribute `shape_id` (VARCHAR; publisher has not released a separate field definition). |
| `route_id` | `VARCHAR` | 2.3% | Source attribute `route_id` (VARCHAR; publisher has not released a separate field definition). |
| `agency_id` | `VARCHAR` | 2.3% | Source attribute `agency_id` (VARCHAR; publisher has not released a separate field definition). |
| `route_short_name` | `VARCHAR` | 71.26% | Source attribute `route_short_name` (VARCHAR; publisher has not released a separate field definition). |
| `route_long_name` | `VARCHAR` | 16.09% | Source attribute `route_long_name` (VARCHAR; publisher has not released a separate field definition). |
| `route_desc` | `INTEGER` | 100.0% | Source attribute `route_desc` (VARCHAR; publisher has not released a separate field definition). |
| `route_type` | `VARCHAR` | 2.3% | Source attribute `route_type` (VARCHAR; publisher has not released a separate field definition). |
| `route_type_text` | `VARCHAR` | 2.3% | Source attribute `route_type_text` (VARCHAR; publisher has not released a separate field definition). |
| `route_url` | `VARCHAR` | 90.8% | Source attribute `route_url` (VARCHAR; publisher has not released a separate field definition). |
| `route_color` | `VARCHAR` | 2.3% | Source attribute `route_color` (VARCHAR; publisher has not released a separate field definition). |
| `route_text_color` | `VARCHAR` | 2.3% | Source attribute `route_text_color` (VARCHAR; publisher has not released a separate field definition). |
| `download_date` | `VARCHAR` | 0.0% | Source attribute `download_date` (VARCHAR; publisher has not released a separate field definition). |
| `OID` | `BIGINT` | 0.0% | Source attribute `OID` (BIGINT; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Regional transit extract contains `87` route records intersecting the Cameron County area.

## License & Provenance

- **Producer:** U.S. DOT Bureau of Transportation Statistics / National Transit Map
- **Upstream source:** [https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_National_Transit_Map_Routes/FeatureServer/0](https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_National_Transit_Map_Routes/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `87`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

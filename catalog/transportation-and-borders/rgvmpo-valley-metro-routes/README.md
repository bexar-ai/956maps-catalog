# LRGVDC Valley Metro Regional Transit Routes

**[Open in data browser](https://956maps.com/#/transportation-and-borders/rgvmpo-valley-metro-routes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

27 Valley Metro regional transit routes (10 regional routes serving Cameron County: Brownsville, Harlingen, San Benito, Los Fresnos, La Feria, Rio Hondo, Port Isabel).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-valley-metro-routes/rgvmpo-valley-metro-routes.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Id` | `BIGINT` | 0.0% | Source attribute `Id` (BIGINT; publisher has not released a separate field definition). |
| `Route__` | `VARCHAR` | 10.0% | Source attribute `Route__` (VARCHAR; publisher has not released a separate field definition). |
| `Metro_Syst` | `VARCHAR` | 0.0% | Source attribute `Metro_Syst` (VARCHAR; publisher has not released a separate field definition). |
| `Route_Name` | `VARCHAR` | 0.0% | Source attribute `Route_Name` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `CreationDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `CreationDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `EditDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `EditDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Agency` | `DOUBLE` | 100.0% | Source attribute `Agency` (INTEGER; publisher has not released a separate field definition). |
| `Route_type` | `DOUBLE` | 100.0% | Source attribute `Route_type` (INTEGER; publisher has not released a separate field definition). |
| `Operating_Times` | `DOUBLE` | 100.0% | Source attribute `Operating_Times` (INTEGER; publisher has not released a separate field definition). |
| `Web_link` | `DOUBLE` | 100.0% | Web-Link (source field `Web_link`). |
| `Num_of_Bus_stops` | `DOUBLE` | 100.0% | Source attribute `Num_of_Bus_stops` (INTEGER; publisher has not released a separate field definition). |
| `Comments` | `DOUBLE` | 100.0% | Source attribute `Comments` (INTEGER; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Internal editor columns (`Creator`/`Editor`) were dropped; extract contains `10` regional Valley Metro route records.

## License & Provenance

- **Producer:** RGVMPO / Lower Rio Grande Valley Development Council
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Valley_Metro_Routes_Upd_23/FeatureServer/0](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Valley_Metro_Routes_Upd_23/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `10`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

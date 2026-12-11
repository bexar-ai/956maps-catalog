# South Padre Island / Port Isabel Island Metro (Wave) Transit Routes

**[Open in data browser](https://956maps.com/#/transportation-and-borders/rgvmpo-island-metro-routes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

5 Island Metro / Metro Connect free shuttle routes serving South Padre Island, Port Isabel, and Laguna Heights.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-island-metro-routes/rgvmpo-island-metro-routes.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `Id` | `BIGINT` | 0.0% | Source attribute `Id` (BIGINT; publisher has not released a separate field definition). |
| `Route__` | `VARCHAR` | 0.0% | Source attribute `Route__` (VARCHAR; publisher has not released a separate field definition). |
| `Metro_Syst` | `VARCHAR` | 0.0% | Source attribute `Metro_Syst` (VARCHAR; publisher has not released a separate field definition). |
| `Route_Name` | `VARCHAR` | 0.0% | Source attribute `Route_Name` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `CreationDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `CreationDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `EditDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `EditDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Agency` | `DOUBLE` | 100.0% | Source attribute `Agency` (INTEGER; publisher has not released a separate field definition). |
| `Route_type` | `DOUBLE` | 100.0% | Source attribute `Route_type` (INTEGER; publisher has not released a separate field definition). |
| `Operating_times` | `DOUBLE` | 100.0% | Source attribute `Operating_times` (INTEGER; publisher has not released a separate field definition). |
| `Web_link` | `DOUBLE` | 100.0% | Source attribute `Web_link` (INTEGER; publisher has not released a separate field definition). |
| `Num_of_bus_stops` | `DOUBLE` | 100.0% | Source attribute `Num_of_bus_stops` (INTEGER; publisher has not released a separate field definition). |
| `Comments` | `DOUBLE` | 100.0% | Source attribute `Comments` (INTEGER; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** RGVMPO / City of South Padre Island Island Metro
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Island_Metro_Oct_23/FeatureServer/0](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/Island_Metro_Oct_23/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `5`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

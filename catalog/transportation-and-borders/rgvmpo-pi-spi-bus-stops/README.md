# Port Isabel & South Padre Island Transit Bus Stops

**[Open in data browser](https://956maps.com/#/transportation-and-borders/rgvmpo-pi-spi-bus-stops/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

75 Island Metro & Laguna Madre transit bus stop locations.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-pi-spi-bus-stops/rgvmpo-pi-spi-bus-stops.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `FID` | `BIGINT` | 0.0% | Source attribute `FID` (BIGINT; publisher has not released a separate field definition). |
| `OID_` | `BIGINT` | 0.0% | Source attribute `OID_` (BIGINT; publisher has not released a separate field definition). |
| `Name` | `VARCHAR` | 0.0% | Source attribute `Name` (VARCHAR; publisher has not released a separate field definition). |
| `Latitude` | `DOUBLE` | 0.0% | Source attribute `Latitude` (DOUBLE; publisher has not released a separate field definition). |
| `Longitude` | `DOUBLE` | 0.0% | Source attribute `Longitude` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `CreationDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `CreationDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `EditDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `EditDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `Agency` | `DOUBLE` | 100.0% | Source attribute `Agency` (INTEGER; publisher has not released a separate field definition). |
| `Routes_serviced` | `DOUBLE` | 100.0% | Source attribute `Routes_serviced` (INTEGER; publisher has not released a separate field definition). |
| `Bus_stop_signage` | `DOUBLE` | 100.0% | Source attribute `Bus_stop_signage` (INTEGER; publisher has not released a separate field definition). |
| `Shelter` | `DOUBLE` | 100.0% | Source attribute `Shelter` (INTEGER; publisher has not released a separate field definition). |
| `Bench` | `DOUBLE` | 100.0% | Source attribute `Bench` (INTEGER; publisher has not released a separate field definition). |
| `Comments` | `DOUBLE` | 100.0% | Source attribute `Comments` (INTEGER; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** RGVMPO / City of South Padre Island Island Metro
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/PI_SPI_Bus_Stops/FeatureServer/0](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/PI_SPI_Bus_Stops/FeatureServer/0)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `75`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

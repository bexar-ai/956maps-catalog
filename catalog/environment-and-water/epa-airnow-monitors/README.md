# EPA AirNow Ozone & PM2.5 Air Quality Monitoring Stations (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/epa-airnow-monitors/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

U.S. EPA AirNow / TCEQ ambient ozone and PM2.5 air quality monitoring stations covering Brownsville, Isla Blanca / coastal, and Harlingen airsheds in Cameron County.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/epa-airnow-monitors/epa-airnow-monitors.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `AQSID` | `VARCHAR` | 0.0% | Source attribute `AQSID` (VARCHAR; publisher has not released a separate field definition). |
| `DataSource` | `VARCHAR` | 0.0% | Source attribute `DataSource` (VARCHAR; publisher has not released a separate field definition). |
| `Latitude` | `DOUBLE` | 0.0% | Source attribute `Latitude` (DOUBLE; publisher has not released a separate field definition). |
| `LocalTimeString` | `VARCHAR` | 0.0% | Source attribute `LocalTimeString` (VARCHAR; publisher has not released a separate field definition). |
| `Longitude` | `DOUBLE` | 0.0% | Source attribute `Longitude` (DOUBLE; publisher has not released a separate field definition). |
| `OZONE` | `INTEGER` | 100.0% | Source attribute `OZONE` (INTEGER; publisher has not released a separate field definition). |
| `OZONEPM_AQI` | `INTEGER` | 100.0% | Source attribute `OZONEPM_AQI` (INTEGER; publisher has not released a separate field definition). |
| `OZONEPM_AQI_LABEL` | `VARCHAR` | 0.0% | Source attribute `OZONEPM_AQI_LABEL` (VARCHAR; publisher has not released a separate field definition). |
| `OZONEPM_AQI_SORT` | `BIGINT` | 0.0% | Source attribute `OZONEPM_AQI_SORT` (BIGINT; publisher has not released a separate field definition). |
| `OZONE_AQI` | `INTEGER` | 100.0% | Source attribute `OZONE_AQI` (INTEGER; publisher has not released a separate field definition). |
| `OZONE_Measured` | `BIGINT` | 0.0% | Source attribute `OZONE_Measured` (BIGINT; publisher has not released a separate field definition). |
| `OZONE_Unit` | `INTEGER` | 100.0% | Source attribute `OZONE_Unit` (INTEGER; publisher has not released a separate field definition). |
| `PM10` | `INTEGER` | 100.0% | Source attribute `PM10` (INTEGER; publisher has not released a separate field definition). |
| `PM10_AQI` | `INTEGER` | 100.0% | Source attribute `PM10_AQI` (INTEGER; publisher has not released a separate field definition). |
| `PM10_Measured` | `BIGINT` | 0.0% | Source attribute `PM10_Measured` (BIGINT; publisher has not released a separate field definition). |
| `PM10_Unit` | `INTEGER` | 100.0% | Source attribute `PM10_Unit` (INTEGER; publisher has not released a separate field definition). |
| `PM25` | `INTEGER` | 100.0% | Source attribute `PM25` (INTEGER; publisher has not released a separate field definition). |
| `PM25_AQI` | `INTEGER` | 100.0% | Source attribute `PM25_AQI` (INTEGER; publisher has not released a separate field definition). |
| `PM25_Measured` | `BIGINT` | 0.0% | Source attribute `PM25_Measured` (BIGINT; publisher has not released a separate field definition). |
| `PM25_Unit` | `INTEGER` | 100.0% | Source attribute `PM25_Unit` (INTEGER; publisher has not released a separate field definition). |
| `ReportingArea_PipeDelimited` | `VARCHAR` | 33.33% | Source attribute `ReportingArea_PipeDelimited` (VARCHAR; publisher has not released a separate field definition). |
| `SiteName` | `VARCHAR` | 0.0% | Source attribute `SiteName` (VARCHAR; publisher has not released a separate field definition). |
| `Status` | `VARCHAR` | 0.0% | Source attribute `Status` (VARCHAR; publisher has not released a separate field definition). |
| `ValidDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `ValidDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `ValidTime` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `ValidTime` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `ObjectId` | `BIGINT` | 0.0% | Source attribute `ObjectId` (BIGINT; publisher has not released a separate field definition). |
| `MonitorType` | `VARCHAR` | 0.0% | Source attribute `MonitorType` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. EPA AirNow / TCEQ
- **Upstream source:** [https://www.airnow.gov/](https://www.airnow.gov/)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `3`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

## Data Quality Notes

- **Sentinel & empty-column cleanup:** Converted `-999` sort sentinels in `OZONEPM_AQI_SORT` to `NULL` and dropped the 10 all-null live-measurement columns (`OZONE`, `OZONEPM_AQI`, `OZONE_AQI`, `OZONE_Unit`, `PM10`, `PM10_AQI`, `PM10_Unit`, `PM25`, `PM25_AQI`, `PM25_Unit`).
- **Live snapshot caveat:** The mirrored EPA AirNow current-conditions snapshot contained monitor metadata and locations for the 3 Cameron County stations, with no active hourly pollutant concentrations posted at capture time.


# RGVMPO Regional On-Street Bicycle Facilities

**[Open in data browser](https://956maps.com/#/transportation-and-borders/rgvmpo-active-bike-lanes/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

179 regional on-street bike lanes and routes (87 in Cameron County; ActiveTranspoFacWeb_gdb layer 2).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/rgvmpo-active-bike-lanes/rgvmpo-active-bike-lanes.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `ST_NAME_1` | `VARCHAR` | 0.0% | Street Name (source field `ST_NAME_1`). |
| `PROTECTED_1` | `VARCHAR` | 0.0% | Protected Bike Facility (source field `PROTECTED_1`). |
| `FROM1` | `VARCHAR` | 73.56% | From (source field `FROM1`). |
| `TO_` | `VARCHAR` | 72.41% | To (source field `TO_`). |
| `FAC_TYPE` | `VARCHAR` | 0.0% | Facility Type (source field `FAC_TYPE`). |
| `COMMENTS_1` | `VARCHAR` | 26.44% | Comments (source field `COMMENTS_1`). |
| `LengthMiles` | `DOUBLE` | 0.0% | Length(In Miles) (source field `LengthMiles`). |
| `SIGNMARK` | `DOUBLE` | 1.15% | Signage and Marking (source field `SIGNMARK`). |
| `CITY_NM` | `VARCHAR` | 0.0% | Source attribute `CITY_NM` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `GlobalID` | `VARCHAR` | 0.0% | Source attribute `GlobalID` (VARCHAR; publisher has not released a separate field definition). |
| `CreationDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `CreationDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `EditDate` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Source attribute `EditDate` (TIMESTAMP WITH TIME ZONE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Rio Grande Valley Metropolitan Planning Organization
- **Upstream source:** [https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/ActiveTranspoFacWeb_gdb/FeatureServer/2](https://services.arcgis.com/9jVNibD2ashjVuH1/arcgis/rest/services/ActiveTranspoFacWeb_gdb/FeatureServer/2)
- **License:** `other` ([Terms of Use](https://www.cameroncountytx.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `87`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

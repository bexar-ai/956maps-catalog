# Texas RRC Regulated Oil & Gas Pipelines (Cameron County — Valley Crossing & Whistler)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/rrc-regulated-pipelines/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Railroad Commission of Texas (RRC) regulated oil, natural gas, and hazardous liquid pipeline segments in Cameron County (COUNTY_FIPS `061`), including mega-diameter transmission lines feeding Brownsville, Mexico exports, power plants, and LNG terminals (Valley Crossing 54"/48"/42", Whistler 48"/42", BPUB Cross Valley 24"). Operator phone numbers are stripped.

## Units & Domain Notes

`DIAMETER` is nominal pipe diameter in **inches**; `T4PERMIT_MILES` is permitted pipeline length in **miles**.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/rrc-regulated-pipelines/rrc-regulated-pipelines.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OPERATOR` | `VARCHAR` | 0.0% | RRC-permitted pipeline operating company. |
| `COMMODITY_DESCRIPTION` | `VARCHAR` | 0.0% | Transported product description (Natural Gas, Crude Oil, etc.). |
| `SYSTEM_NAME` | `VARCHAR` | 0.0% | Source attribute `SYSTEM_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `SUBSYSTEM_NAME` | `VARCHAR` | 6.82% | Source attribute `SUBSYSTEM_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `DIAMETER` | `DOUBLE` | 0.0% | Nominal pipeline diameter in **inches**. |
| `T4PERMIT` | `VARCHAR` | 0.0% | Source attribute `T4PERMIT` (VARCHAR; publisher has not released a separate field definition). |
| `T4PERMIT_MILES` | `DOUBLE` | 0.0% | Total T-4 permitted mileage in **miles**. |
| `COMMODITY` | `VARCHAR` | 0.0% | Source attribute `COMMODITY` (VARCHAR; publisher has not released a separate field definition). |
| `INTERSTATE` | `VARCHAR` | 0.0% | Source attribute `INTERSTATE` (VARCHAR; publisher has not released a separate field definition). |
| `SYSTEM_TYPE` | `VARCHAR` | 0.0% | Source attribute `SYSTEM_TYPE` (VARCHAR; publisher has not released a separate field definition). |
| `STATUS` | `VARCHAR` | 0.0% | Source attribute `STATUS` (VARCHAR; publisher has not released a separate field definition). |
| `COUNTY_FIPS` | `VARCHAR` | 0.0% | Source attribute `COUNTY_FIPS` (VARCHAR; publisher has not released a separate field definition). |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `COUNTY_NAME` | `VARCHAR` | 0.0% | Source attribute `COUNTY_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `SHAPE.LEN` | `DOUBLE` | 0.0% | Source attribute `SHAPE.LEN` (DOUBLE; publisher has not released a separate field definition). |
| `P5_NUM` | `VARCHAR` | 0.0% | Source attribute `P5_NUM` (VARCHAR; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (LineString) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** Railroad Commission of Texas (RRC)
- **Upstream source:** [https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/12](https://gis.rrc.texas.gov/server/rest/services/rrc_public/RRC_Public_Viewer_Srvs/MapServer/12)
- **License:** `other` ([Terms of Use](https://www.rrc.texas.gov/))
- **CRS:** `EPSG:4326`
- **Rows:** `176`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

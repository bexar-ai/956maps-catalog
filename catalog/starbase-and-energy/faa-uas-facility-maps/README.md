# FAA UAS (Drone) Facility Map LAANC Altitude Ceiling Grid (Cameron County)

**[Open in data browser](https://956maps.com/#/starbase-and-energy/faa-uas-facility-maps/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

FAA Unmanned Aircraft System (UAS) Facility Map grid polygons defining maximum automated LAANC drone authorization ceilings around Brownsville (BRO) and Harlingen (HRL) controlled airspace.

## Units & Domain Notes

`CEILING` values are maximum Part 107 LAANC drone authorization altitudes in **feet AGL** (`0` to `400` ft).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/starbase-and-energy/faa-uas-facility-maps/faa-uas-facility-maps.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `CEILING` | `BIGINT` | 0.0% | Maximum LAANC automated drone authorization altitude in **feet AGL**. |
| `UNIT` | `VARCHAR` | 0.0% | Altitude unit (`FT` = feet AGL). |
| `MAP_EFF` | `VARCHAR` | 0.0% | Source attribute `MAP_EFF` (VARCHAR; publisher has not released a separate field definition). |
| `LAST_EDIT` | `VARCHAR` | 0.0% | Source attribute `LAST_EDIT` (VARCHAR; publisher has not released a separate field definition). |
| `LATITUDE` | `DOUBLE` | 0.0% | Source attribute `LATITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `LONGITUDE` | `DOUBLE` | 0.0% | Source attribute `LONGITUDE` (DOUBLE; publisher has not released a separate field definition). |
| `GLOBALID` | `VARCHAR` | 0.0% | Source attribute `GLOBALID` (VARCHAR; publisher has not released a separate field definition). |
| `ARPT_COUNT` | `BIGINT` | 0.0% | Source attribute `ARPT_COUNT` (BIGINT; publisher has not released a separate field definition). |
| `APT1_FAAID` | `VARCHAR` | 0.0% | Source attribute `APT1_FAAID` (VARCHAR; publisher has not released a separate field definition). |
| `APT1_ICAO` | `VARCHAR` | 0.0% | Primary controlling airport ICAO identifier (`KBRO`, `KHRL`). |
| `APT1_NAME` | `VARCHAR` | 0.0% | Source attribute `APT1_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `APT1_LAANC` | `BIGINT` | 0.0% | Source attribute `APT1_LAANC` (BIGINT; publisher has not released a separate field definition). |
| `APT2_FAAID` | `INTEGER` | 100.0% | Source attribute `APT2_FAAID` (VARCHAR; publisher has not released a separate field definition). |
| `APT2_ICAO` | `INTEGER` | 100.0% | Source attribute `APT2_ICAO` (VARCHAR; publisher has not released a separate field definition). |
| `APT2_NAME` | `INTEGER` | 100.0% | Source attribute `APT2_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `APT2_LAANC` | `DOUBLE` | 100.0% | Source attribute `APT2_LAANC` (INTEGER; publisher has not released a separate field definition). |
| `APT3_FAAID` | `INTEGER` | 100.0% | Source attribute `APT3_FAAID` (VARCHAR; publisher has not released a separate field definition). |
| `APT3_ICAO` | `INTEGER` | 100.0% | Source attribute `APT3_ICAO` (VARCHAR; publisher has not released a separate field definition). |
| `APT3_NAME` | `INTEGER` | 100.0% | Source attribute `APT3_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `APT3_LAANC` | `DOUBLE` | 100.0% | Source attribute `APT3_LAANC` (INTEGER; publisher has not released a separate field definition). |
| `APT4_FAAID` | `INTEGER` | 100.0% | Source attribute `APT4_FAAID` (VARCHAR; publisher has not released a separate field definition). |
| `APT4_ICAO` | `INTEGER` | 100.0% | Source attribute `APT4_ICAO` (VARCHAR; publisher has not released a separate field definition). |
| `APT4_NAME` | `INTEGER` | 100.0% | Source attribute `APT4_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `APT4_LAANC` | `DOUBLE` | 100.0% | Source attribute `APT4_LAANC` (INTEGER; publisher has not released a separate field definition). |
| `APT5_FAAID` | `INTEGER` | 100.0% | Source attribute `APT5_FAAID` (VARCHAR; publisher has not released a separate field definition). |
| `APT5_ICAO` | `INTEGER` | 100.0% | Source attribute `APT5_ICAO` (VARCHAR; publisher has not released a separate field definition). |
| `APT5_NAME` | `INTEGER` | 100.0% | Source attribute `APT5_NAME` (VARCHAR; publisher has not released a separate field definition). |
| `APT5_LAANC` | `DOUBLE` | 100.0% | Source attribute `APT5_LAANC` (INTEGER; publisher has not released a separate field definition). |
| `AIRS_COUNT` | `BIGINT` | 0.0% | Source attribute `AIRS_COUNT` (BIGINT; publisher has not released a separate field definition). |
| `AIRSPACE_1` | `VARCHAR` | 0.0% | Source attribute `AIRSPACE_1` (VARCHAR; publisher has not released a separate field definition). |
| `AIRSPACE_2` | `INTEGER` | 100.0% | Source attribute `AIRSPACE_2` (VARCHAR; publisher has not released a separate field definition). |
| `AIRSPACE_3` | `INTEGER` | 100.0% | Source attribute `AIRSPACE_3` (VARCHAR; publisher has not released a separate field definition). |
| `AIRSPACE_4` | `INTEGER` | 100.0% | Source attribute `AIRSPACE_4` (VARCHAR; publisher has not released a separate field definition). |
| `AIRSPACE_5` | `INTEGER` | 100.0% | Source attribute `AIRSPACE_5` (VARCHAR; publisher has not released a separate field definition). |
| `REGION` | `VARCHAR` | 0.0% | Source attribute `REGION` (VARCHAR; publisher has not released a separate field definition). |
| `APT1_Enabled` | `VARCHAR` | 2.34% | Source attribute `APT1_Enabled` (VARCHAR; publisher has not released a separate field definition). |
| `APT2_Enabled` | `INTEGER` | 100.0% | Source attribute `APT2_Enabled` (VARCHAR; publisher has not released a separate field definition). |
| `APT3_Enabled` | `INTEGER` | 100.0% | Source attribute `APT3_Enabled` (VARCHAR; publisher has not released a separate field definition). |
| `APT4_Enabled` | `INTEGER` | 100.0% | Source attribute `APT4_Enabled` (VARCHAR; publisher has not released a separate field definition). |
| `APT5_Enabled` | `INTEGER` | 100.0% | Source attribute `APT5_Enabled` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 100.0% | Shape_Length (source field `Shape__Length`). |
| `Shape__Area` | `DOUBLE` | 100.0% | Shape_Area (source field `Shape__Area`). |
| `Shape__Area_2` | `DOUBLE` | 0.0% | Source attribute `Shape__Area_2` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length_2` | `DOUBLE` | 0.0% | Source attribute `Shape__Length_2` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- Upstream FAA UAS Facility Map metadata reflects `LAST_EDIT` dates from 2017 alongside current `MAP_EFF` effective dates.

## License & Provenance

- **Producer:** Federal Aviation Administration (FAA ADDS)
- **Upstream source:** [https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/FAA_UAS_FacilityMap_Data/FeatureServer/0](https://services6.arcgis.com/ssFJjBXIUyZDrSYZ/arcgis/rest/services/FAA_UAS_FacilityMap_Data/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `642`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

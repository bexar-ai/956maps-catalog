# BTS NTAD Intermodal Freight Facilities — Liquid Bulk Terminals (Port of Brownsville)

**[Open in data browser](https://956maps.com/#/transportation-and-borders/bts-intermodal-liquid-bulk/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

USDOT BTS intermodal liquid bulk marine/rail/truck freight terminal facilities in the Port of Brownsville and Port of Harlingen energy logistics corridor.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/transportation-and-borders/bts-intermodal-liquid-bulk/bts-intermodal-liquid-bulk.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `UID` | `VARCHAR` | 0.0% | Source attribute `UID` (VARCHAR; publisher has not released a separate field definition). |
| `NAV_UNIT_I` | `VARCHAR` | 33.33% | Source attribute `NAV_UNIT_I` (VARCHAR; publisher has not released a separate field definition). |
| `Source_URL` | `VARCHAR` | 33.33% | Source attribute `Source_URL` (VARCHAR; publisher has not released a separate field definition). |
| `Operator_Name` | `VARCHAR` | 11.11% | Source attribute `Operator_Name` (VARCHAR; publisher has not released a separate field definition). |
| `Additional_Operator_ID_Info` | `VARCHAR` | 66.67% | Source attribute `Additional_Operator_ID_Info` (VARCHAR; publisher has not released a separate field definition). |
| `Facility_Name` | `DOUBLE` | 100.0% | Source attribute `Facility_Name` (INTEGER; publisher has not released a separate field definition). |
| `Facility_Parent` | `VARCHAR` | 55.56% | Source attribute `Facility_Parent` (VARCHAR; publisher has not released a separate field definition). |
| `Physical_Facility_Address` | `VARCHAR` | 11.11% | Source attribute `Physical_Facility_Address` (VARCHAR; publisher has not released a separate field definition). |
| `State` | `VARCHAR` | 0.0% | Source attribute `State` (VARCHAR; publisher has not released a separate field definition). |
| `Transport_Modes` | `VARCHAR` | 0.0% | Source attribute `Transport_Modes` (VARCHAR; publisher has not released a separate field definition). |
| `Rail` | `VARCHAR` | 0.0% | Source attribute `Rail` (VARCHAR; publisher has not released a separate field definition). |
| `Truck` | `VARCHAR` | 0.0% | Source attribute `Truck` (VARCHAR; publisher has not released a separate field definition). |
| `Barge` | `VARCHAR` | 0.0% | Source attribute `Barge` (VARCHAR; publisher has not released a separate field definition). |
| `Rail_Cars_Capacity` | `VARCHAR` | 66.67% | Source attribute `Rail_Cars_Capacity` (VARCHAR; publisher has not released a separate field definition). |
| `Truck_Capacity` | `DOUBLE` | 22.22% | Source attribute `Truck_Capacity` (DOUBLE; publisher has not released a separate field definition). |
| `Ships_Capacity` | `DOUBLE` | 22.22% | Source attribute `Ships_Capacity` (DOUBLE; publisher has not released a separate field definition). |
| `Piers_Capacity` | `DOUBLE` | 22.22% | Source attribute `Piers_Capacity` (DOUBLE; publisher has not released a separate field definition). |
| `Capacity_Gallons` | `VARCHAR` | 66.67% | Source attribute `Capacity_Gallons` (VARCHAR; publisher has not released a separate field definition). |
| `Capacity_Barrels` | `DOUBLE` | 66.67% | Source attribute `Capacity_Barrels` (DOUBLE; publisher has not released a separate field definition). |
| `Pump_Rate_GPM` | `DOUBLE` | 100.0% | Source attribute `Pump_Rate_GPM` (INTEGER; publisher has not released a separate field definition). |
| `Crude_Oil` | `DOUBLE` | 100.0% | Source attribute `Crude_Oil` (INTEGER; publisher has not released a separate field definition). |
| `Chemical_Products` | `DOUBLE` | 100.0% | Source attribute `Chemical_Products` (INTEGER; publisher has not released a separate field definition). |
| `Liquified_Gasses_Products` | `DOUBLE` | 100.0% | Source attribute `Liquified_Gasses_Products` (INTEGER; publisher has not released a separate field definition). |
| `NGL` | `DOUBLE` | 100.0% | Source attribute `NGL` (INTEGER; publisher has not released a separate field definition). |
| `Biofuel` | `VARCHAR` | 88.89% | Source attribute `Biofuel` (VARCHAR; publisher has not released a separate field definition). |
| `Vegetable_Oil` | `DOUBLE` | 100.0% | Source attribute `Vegetable_Oil` (INTEGER; publisher has not released a separate field definition). |
| `Waste` | `DOUBLE` | 100.0% | Source attribute `Waste` (INTEGER; publisher has not released a separate field definition). |
| `Petroleum_Products` | `VARCHAR` | 77.78% | Source attribute `Petroleum_Products` (VARCHAR; publisher has not released a separate field definition). |
| `Other` | `VARCHAR` | 11.11% | Source attribute `Other` (VARCHAR; publisher has not released a separate field definition). |
| `Liquid_Type_Detail` | `VARCHAR` | 77.78% | Source attribute `Liquid_Type_Detail` (VARCHAR; publisher has not released a separate field definition). |
| `SCTG_CODE` | `VARCHAR` | 77.78% | Source attribute `SCTG_CODE` (VARCHAR; publisher has not released a separate field definition). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## License & Provenance

- **Producer:** USDOT Bureau of Transportation Statistics (NTAD)
- **Upstream source:** [https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_Intermodal_Freight_Facilities_Liquid_Bulk/FeatureServer/0](https://services.arcgis.com/xOi1kZaI0eWDREZv/arcgis/rest/services/NTAD_Intermodal_Freight_Facilities_Liquid_Bulk/FeatureServer/0)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326`
- **Rows:** `9`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

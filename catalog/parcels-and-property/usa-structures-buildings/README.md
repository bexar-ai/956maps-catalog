# FEMA / ORNL USA Structures Building Footprints (Cameron County)

**[Open in data browser](https://956maps.com/#/parcels-and-property/usa-structures-buildings/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

FEMA / Oak Ridge National Laboratory (ORNL) USA Structures building footprints across Cameron County, Texas (145,243 verified land structures with occupancy class, square footage, and daytime/nighttime population estimates; 90 phantom offshore open-water ML artifacts removed).

## Data Notes

- Schema unit note: `HEIGHT` is defined in **meters** in the FEMA/ORNL USA Structures specification (1 m = 3.28084 ft). In the current upstream Cameron County (`FIPS='48061'`) deliverable, `HEIGHT`, `H_ADJ_ELEV`, and `L_ADJ_ELEV` are unpopulated (`NULL`); downstream 3D extrusions should apply occupancy/area defaults or check municipal footprints.
- Stored with `ROW_GROUP_SIZE=2048`, Hilbert spatial ordering, and GeoParquet 1.1 `bbox` struct for sub-second `hyparquet` range queries.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/parcels-and-property/usa-structures-buildings/usa-structures-buildings.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Object Identification Code (source field `OBJECTID`). |
| `BUILD_ID` | `BIGINT` | 0.0% | Unique FEMA / ORNL USA Structures numeric building identifier. |
| `OCC_CLS` | `VARCHAR` | 0.0% | Broad HAZUS occupancy class (Residential, Commercial, Industrial, Agriculture, Government, Education, Assembly, Utility and Misc, Unclassified). |
| `PRIM_OCC` | `VARCHAR` | 0.0% | Detailed primary occupancy type (e.g., Single Family Dwelling, Multi - Family Dwelling, Retail Trade, Industrial). |
| `SEC_OCC` | `DOUBLE` | 100.0% | Secondary Occupancy (source field `SEC_OCC`). |
| `PROP_ADDR` | `VARCHAR` | 3.0% | Street Address (source field `PROP_ADDR`). |
| `PROP_CITY` | `VARCHAR` | 3.0% | City (source field `PROP_CITY`). |
| `PROP_ST` | `VARCHAR` | 0.0% | State (source field `PROP_ST`). |
| `PROP_ZIP` | `VARCHAR` | 3.0% | ZIP Code (source field `PROP_ZIP`). |
| `PROP_CNTY` | `VARCHAR` | 0.0% | County (source field `PROP_CNTY`). |
| `OUTBLDG` | `DOUBLE` | 100.0% | Outbuilding or Non-Primary Structure (source field `OUTBLDG`). |
| `HEIGHT` | `DOUBLE` | 100.0% | Estimated building roof height above ground in **meters** per FEMA/ORNL schema (multiply by 3.28084 for feet; note: 100% null in the current FEMA/ORNL release for Cameron County 48061). |
| `SQMETERS` | `DOUBLE` | 0.0% | Building footprint area in square meters. |
| `SQFEET` | `DOUBLE` | 0.0% | Building footprint area in square feet. |
| `H_ADJ_ELEV` | `DOUBLE` | 100.0% | Highest adjacent ground elevation around the footprint in meters (NAVD88; check null rate). |
| `L_ADJ_ELEV` | `DOUBLE` | 100.0% | Lowest adjacent ground elevation around the footprint in meters (NAVD88; check null rate). |
| `FIPS` | `VARCHAR` | 0.0% | 5-digit county FIPS code (`48061` = Cameron County, Texas). |
| `CENSUSCODE` | `VARCHAR` | 0.0% | 11-digit 2020 U.S. Census Tract FIPS GEOID containing the structure. |
| `PROD_DATE` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Date that the Structure was Captured (source field `PROD_DATE`). |
| `SOURCE` | `VARCHAR` | 0.0% | Source of the Feature Creator (source field `SOURCE`). |
| `USNG` | `VARCHAR` | 0.0% | U.S. National Grid  (USNG) Coordinates (source field `USNG`). |
| `LONGITUDE` | `DOUBLE` | 0.0% | Longitude (East–West) (source field `LONGITUDE`). |
| `LATITUDE` | `DOUBLE` | 0.0% | Latitude (North–South) (source field `LATITUDE`). |
| `IMAGE_NAME` | `VARCHAR` | 0.0% | Name of the Image (source field `IMAGE_NAME`). |
| `IMAGE_DATE` | `TIMESTAMP WITH TIME ZONE` | 0.0% | Date of the Imagery (source field `IMAGE_DATE`). |
| `VAL_METHOD` | `VARCHAR` | 0.0% | Methodology Used to Validate Building Outline (source field `VAL_METHOD`). |
| `REMARKS` | `VARCHAR` | 99.99% | Comments (source field `REMARKS`). |
| `UUID` | `VARCHAR` | 0.0% | Universally Unique Identifier (UUID) (source field `UUID`). |
| `B_CODE` | `DOUBLE` | 100.0% | Name of Building Code (source field `B_CODE`). |
| `POP_CI95_UPPER` | `DOUBLE` | 14.48% | Upper Bound (percentile 97.5) of 95% Coverage Interval on Building Population Estimate (source field `POP_CI95_UPPER`). |
| `POP_MEDIAN` | `DOUBLE` | 14.48% | LandScan estimated median building population occupancy. |
| `POP_CI95_LOWER` | `DOUBLE` | 14.48% | Lower Bound (percentile 2.5) of 95% Coverage Interval on Building Population Estimate (source field `POP_CI95_LOWER`). |
| `STATE_FIPS` | `VARCHAR` | 0.0% | State Federal Information Processing Standards (FIPS) Code (source field `STATE_FIPS`). |
| `GlobalID` | `VARCHAR` | 0.0% | Global Identification Code (source field `GlobalID`). |
| `Shape__Area` | `DOUBLE` | 0.0% | Area of the feature (source field `Shape__Area`). |
| `Shape__Length` | `DOUBLE` | 0.0% | Length of the feature (source field `Shape__Length`). |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax; float32 outward-rounded) for row-group pruning. |

## Known Upstream Notes

- 90 phantom offshore ML building detections located over open water in the Gulf of Mexico east of Boca Chica / South Padre Island (`OCC_CLS='Unclassified'`, `PROP_ADDR=NULL`, up to 296,136 sq ft, including 11 footprints ~5 km offshore) were removed by filtering against Cameron County land tracts.
- Six upstream columns (`HEIGHT`, `H_ADJ_ELEV`, `L_ADJ_ELEV`, `SEC_OCC`, `OUTBLDG`, `B_CODE`) are 100% `NULL` in the FEMA/ORNL USA Structures release for Cameron County.
- Population estimates (`POP_MEDIAN`, `POP_CI95_LOWER`, `POP_CI95_UPPER`) are `NULL` on ~14.5% of footprints, and parcel-level address assignment can attach the same `PROP_ADDR` to many structures on large complexes (e.g., `33840 SOUTH GARCIA STREET` ×576, `1400 ZILLOCK ROAD` ×522).

## License & Provenance

- **Producer:** FEMA / Oak Ridge National Laboratory (ORNL)
- **Upstream source:** [https://gis-fema.hub.arcgis.com/pages/usa-structures](https://gis-fema.hub.arcgis.com/pages/usa-structures)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 145,333
- **PMTiles zoom range:** z8–z14
- **Mirror sync timestamp:** See `updated` in `collection.json`.

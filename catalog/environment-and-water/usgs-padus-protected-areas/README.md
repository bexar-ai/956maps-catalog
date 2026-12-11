# USGS PAD-US Protected Areas Database (Cameron County)

**[Open in data browser](https://956maps.com/#/environment-and-water/usgs-padus-protected-areas/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

USGS Protected Areas Database of the United States (PAD-US) conservation and public land polygons in Cameron County, including USFWS refuges, Boca Chica & Brazos Island State Parks, Resaca de la Palma SP, Palo Alto Battlefield National Historical Park, Las Palomas WMA, Sabal Palm Sanctuary, and coastal county parks.

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/environment-and-water/usgs-padus-protected-areas/usgs-padus-protected-areas.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Polygon) stored in EPSG:4326. |
| `OBJECTID` | `BIGINT` | 0.0% | Source attribute `OBJECTID` (BIGINT; publisher has not released a separate field definition). |
| `Category` | `VARCHAR` | 0.0% | Category of protection mechanism (source field `Category`). |
| `FeatClass` | `VARCHAR` | 0.0% | Feature Class (source field `FeatClass`). |
| `Unit_Nm` | `VARCHAR` | 0.0% | Unit Name (source field `Unit_Nm`). |
| `Pub_Access` | `VARCHAR` | 0.0% | Public Access (source field `Pub_Access`). |
| `GAP_Sts` | `VARCHAR` | 0.0% | GAP Status Code (source field `GAP_Sts`). |
| `IUCN_Cat` | `VARCHAR` | 0.0% | IUCN Category (source field `IUCN_Cat`). |
| `IUCN_Cat_Reclass` | `VARCHAR` | 0.0% | IUCN Category Reclass (source field `IUCN_Cat_Reclass`). |
| `MngTp_Desc` | `VARCHAR` | 0.0% | Manager Type Description (source field `MngTp_Desc`). |
| `MngTp_Reclass` | `VARCHAR` | 0.0% | Manager Type Description Reclass (source field `MngTp_Reclass`). |
| `MngNm_Desc` | `VARCHAR` | 0.0% | Manager Name Description (source field `MngNm_Desc`). |
| `DesTp_Desc` | `VARCHAR` | 0.0% | Designation Type Description (source field `DesTp_Desc`). |
| `BndryName` | `VARCHAR` | 0.0% | Boundary Name (source field `BndryName`). |
| `BndryExten` | `VARCHAR` | 0.0% | Boundary Extent (source field `BndryExten`). |
| `BndryID` | `VARCHAR` | 0.0% | Boundary ID (source field `BndryID`). |
| `GIS_AcrsDb` | `DOUBLE` | 0.0% | Total Acres (source field `GIS_AcrsDb`). |
| `GIS_Acres` | `BIGINT` | 0.0% | GIS Acres (source field `GIS_Acres`). |
| `ST_Name` | `VARCHAR` | 0.0% | State (source field `ST_Name`). |
| `Shape__Area` | `DOUBLE` | 0.0% | Source attribute `Shape__Area` (DOUBLE; publisher has not released a separate field definition). |
| `Shape__Length` | `DOUBLE` | 0.0% | Source attribute `Shape__Length` (DOUBLE; publisher has not released a separate field definition). |
| `bbox` | `STRUCT(xmin DOUBLE, ymin DOUBLE, xmax DOUBLE, ymax DOUBLE)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |

## License & Provenance

- **Producer:** U.S. Geological Survey (USGS GAP)
- **Upstream source:** [https://www.usgs.gov/programs/gap-analysis-project/science/pad-us-data-overview](https://www.usgs.gov/programs/gap-analysis-project/science/pad-us-data-overview)
- **License:** `CC0-1.0`
- **CRS:** `EPSG:4326 (WGS84 decimal degrees)`
- **Rows:** 150
- **PMTiles zoom range:** z8–z10
- **Mirror sync timestamp:** See `updated` in `collection.json`.

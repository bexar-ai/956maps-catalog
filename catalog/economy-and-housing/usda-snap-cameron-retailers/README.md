# USDA FNS SNAP-Authorized Food Retailers (Cameron County)

**[Open in data browser](https://956maps.com/#/economy-and-housing/usda-snap-cameron-retailers/collection.json) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For agents:** Read [AGENTS.md](AGENTS.md) for CRS notes, join keys, and runnable DuckDB recipes.

Active USDA Food and Nutrition Service (FNS) SNAP-authorized grocery stores, superstores, markets, and convenience food retailers in Cameron County, Texas (373 locations).

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

SELECT count(*) AS row_count
FROM read_parquet('https://data.source.coop/isaaccorley/956maps/economy-and-housing/usda-snap-cameron-retailers/usda-snap-cameron-retailers.parquet');
```

## Schema

| Column | Type | Null % | Description |
| --- | --- | ---: | --- |
| `Record_ID` | `INTEGER` | 0.0% | Record ID (source field `Record_ID`). |
| `Store_Name` | `VARCHAR` | 0.0% | Store Name (source field `Store_Name`). |
| `Store_Street_Address` | `VARCHAR` | 0.0% | Store Street Address (source field `Store_Street_Address`). |
| `Additonal_Address` | `VARCHAR` | 93.3% | Additonal Address (source field `Additonal_Address`). |
| `City` | `VARCHAR` | 0.0% | Source attribute `City` (VARCHAR; publisher has not released a separate field definition). |
| `State` | `VARCHAR` | 0.0% | Source attribute `State` (VARCHAR; publisher has not released a separate field definition). |
| `Zip_Code` | `VARCHAR` | 0.0% | Zip Code (source field `Zip_Code`). |
| `Zip4` | `VARCHAR` | 17.16% | Source attribute `Zip4` (VARCHAR; publisher has not released a separate field definition). |
| `County` | `VARCHAR` | 0.0% | Source attribute `County` (VARCHAR; publisher has not released a separate field definition). |
| `Store_Type` | `VARCHAR` | 0.0% | Store Type (source field `Store_Type`). |
| `Latitude` | `DOUBLE` | 0.0% | Source attribute `Latitude` (DOUBLE; publisher has not released a separate field definition). |
| `Longitude` | `DOUBLE` | 0.0% | Source attribute `Longitude` (DOUBLE; publisher has not released a separate field definition). |
| `Incentive_Program` | `DOUBLE` | 100.0% | Incentive Program (source field `Incentive_Program`). |
| `Grantee_Name` | `VARCHAR` | 99.73% | Grantee Name (source field `Grantee_Name`). |
| `ObjectId` | `INTEGER` | 0.0% | Source attribute `ObjectId` (INTEGER; publisher has not released a separate field definition). |
| `geometry` | `GEOMETRY('OGC:CRS84')` | 0.0% | Feature geometry (Point) stored in EPSG:4326. |
| `bbox` | `STRUCT(xmin FLOAT, ymin FLOAT, xmax FLOAT, ymax FLOAT)` | 0.0% | GeoParquet 1.1 per-feature bounding box struct (xmin, ymin, xmax, ymax) for row-group pruning. |
## License & Provenance

- **Producer:** USDA Food and Nutrition Service
- **Upstream source:** [https://www.fns.usda.gov/snap/retailer-locator](https://www.fns.usda.gov/snap/retailer-locator)
- **License:** `CC0-1.0`
- **Native CRS:** `EPSG:4326`
- **Mirror sync timestamp:** See `updated` in `collection.json`.

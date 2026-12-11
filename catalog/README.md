# 956maps — Cameron County Open Data

**[Open in data browser](https://956maps.com/) · [Hosting repository](https://source.coop/isaaccorley/956maps)**

> **For AI agents and automated pipelines:** Read [AGENTS.md](AGENTS.md) for DuckDB access patterns, CRS unit conversions (`EPSG:2279` Texas South US survey feet vs `EPSG:4326`), and cross-collection join keys.

Cloud-native [Portolan v0.3.0](https://github.com/portolan-sdi/portolan-spec) open data mirror for Cameron County, Texas (FIPS `48061` — Brownsville, Harlingen, San Benito, South Padre Island, Port Isabel, Los Fresnos, La Feria, and Starbase / Boca Chica). Datasets are republished from public municipal, county, Texas state, and federal sources into Hilbert-sorted GeoParquet 1.1, PMTiles vector tiles, Cloud-Optimized GeoTIFFs, and ZSTD Parquet tables hosted on [Source Cooperative](https://source.coop/isaaccorley/956maps).

## Thematic Subcatalogs

| Subcatalog | ID | Collections | Scope | Docs |
| --- | --- | --- | --- | --- |
| [Parcels & Property](https://956maps.com/#/parcels-and-property/catalog.json) | `parcels-and-property` | 16 (16 spatial, 0 tabular) | Appraisal parcels, zoning districts, subdivisions, plats, building footprints, and land use layers for Cameron County, Texas (Brownsville, Harlingen, San Benito, South Padre Island, and unincorporated areas). | [README](parcels-and-property/README.md) |
| [Infrastructure & Utilities](https://956maps.com/#/infrastructure-and-utilities/catalog.json) | `infrastructure-and-utilities` | 21 (20 spatial, 1 tabular) | Water and wastewater service areas, drainage districts, stormwater networks, electric transmission, broadband availability, municipal parks, and public utilities across Cameron County. | [README](infrastructure-and-utilities/README.md) |
| [Environment & Water](https://956maps.com/#/environment-and-water/catalog.json) | `environment-and-water` | 49 (43 spatial, 6 tabular) | FEMA floodplains, coastal barrier resources, Laguna Madre wetlands, resacas, Rio Grande hydrology, hurricane storm surge zones, USDA soils, wildlife refuges, and conservation lands in Cameron County. | [README](environment-and-water/README.md) |
| [Starbase & Energy](https://956maps.com/#/starbase-and-energy/catalog.json) | `starbase-and-energy` | 22 (22 spatial, 0 tabular) | Starbase / Boca Chica launch complex corridors, FAA airspace and temporary flight restriction zones, Port of Brownsville LNG and energy terminals, wind farms, pipelines, and industrial energy facilities. | [README](starbase-and-energy/README.md) |
| [Transportation & Borders](https://956maps.com/#/transportation-and-borders/catalog.json) | `transportation-and-borders` | 48 (47 spatial, 1 tabular) | Roadways, TxDOT bridges and traffic counts, international bridges and ports of entry, rail corridors, airports, Port of Brownsville navigation channels, transit routes, and bicycle/pedestrian networks. | [README](transportation-and-borders/README.md) |
| [Safety & Emergency](https://956maps.com/#/safety-and-emergency/catalog.json) | `safety-and-emergency` | 23 (10 spatial, 13 tabular) | Emergency service districts, fire stations, law enforcement jurisdictions, hurricane evacuation routes, shelters, hospitals, EMS facilities, and public safety incident archives in Cameron County. | [README](safety-and-emergency/README.md) |
| [Economy & Housing](https://956maps.com/#/economy-and-housing/catalog.json) | `economy-and-housing` | 31 (19 spatial, 12 tabular) | Census demographic and housing profiles, Opportunity Zones, Tax Increment Reinvestment Zones (TIRZ), colonias, HUD affordable housing, employment, trade, and commercial activity indicators. | [README](economy-and-housing/README.md) |
| [Civic & Boundaries](https://956maps.com/#/civic-and-boundaries/catalog.json) | `civic-and-boundaries` | 47 (43 spatial, 4 tabular) | County and municipal boundaries, ETJ limits, commissioner and justice-of-the-peace precincts, school districts, voting precincts, ZIP codes, libraries, and civic institutions across Cameron County. | [README](civic-and-boundaries/README.md) |
| [Imagery & Elevation](https://956maps.com/#/imagery-and-elevation/catalog.json) | `imagery-and-elevation` | 5 (0 vector, 5 raster, 0 tabular) | Cloud-Optimized GeoTIFF (COG) bare-earth LiDAR digital elevation models, coastal topobathy elevation, NAIP aerial orthophotography, and satellite land-cover rasters for Cameron County. | [README](imagery-and-elevation/README.md) |

## Quick Start (DuckDB)

```sql
INSTALL spatial; LOAD spatial;
INSTALL httpfs; LOAD httpfs;

-- Inspect catalog index directly from Source Cooperative
SELECT id, subcatalog, title, format, rows
FROM read_json_auto('https://data.source.coop/isaaccorley/956maps/index.json'),
     UNNEST(collections) AS t(c)
LIMIT 20;
```

## License, Provenance & Upstream Quirks

This repository hosts an independent cloud-native mirror of public datasets for Cameron County, Texas, and is not an official Cameron County, City of Brownsville, or City of Harlingen portal. Municipal, county, Texas state, and federal collections retain their respective upstream public licenses. Every collection links directly to its authoritative upstream source via `rel: via`.

For verifiable upstream portal quirks, CRS defects, and API caveats documented during mirroring, see [UPSTREAM_BUGS.md](UPSTREAM_BUGS.md).

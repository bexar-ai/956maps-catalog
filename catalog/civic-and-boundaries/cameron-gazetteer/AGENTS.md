# cameron-gazetteer — Agent Query Guide

- **Parquet URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-gazetteer/cameron-gazetteer.parquet`
- **Collection URL:** `https://data.source.coop/isaaccorley/956maps/civic-and-boundaries/cameron-gazetteer/collection.json`
- **Rows:** 234,296 (58 row groups × 4096 rows)
- **Sort guarantee:** Strictly ascending byte-wise UTF-8 on `name_norm` (`nfd-strip-marks-lower/1`). Use prefix range predicates `name_norm >= '<prefix>' AND name_norm < '<prefix>~'` so row-group min/max pruning reads a single row group.
- **Coordinates:** `bbox` struct (`xmin`, `ymin`, `xmax`, `ymax`) in WGS84 (`EPSG:4326`).

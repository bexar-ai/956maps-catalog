#!/usr/bin/env python3
"""Data hygiene & pipeline regression gate for 956maps-catalog.

Enforces:
  1. Zero UTC-shifted timestamps from stac_utils (and bogus <1950 placeholder filtering).
  2. Zero raw Unix epoch-millisecond numeric columns left unconverted.
  3. Zero cell-level PII leaks (SSNs, personal emails, residential name+address leaks,
     local workstation home paths).
  4. Zero invalid/null/empty geometries in spatial GeoParquet files.
  5. GeoParquet 1.1 metadata with outward-rounded float32 bbox covering & RG statistics.

Run unit tests only (no dependency on catalog/ bytes):
    uv run --python 3.13 python tests/test_data_hygiene.py --unit-only

Run unit tests + full catalog/ hygiene scan:
    uv run --python 3.13 python tests/test_data_hygiene.py
"""

import argparse
import json
import os
import re
import sys
import tempfile
import time
import warnings
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import shapely

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from optimize_catalog import rebuild_pmtiles, select_pmtiles_fields  # noqa: E402
from repack_parquet import (  # noqa: E402
    inspect_parquet,
    repack_spatial_parquet,
    repack_tabular_parquet,
    sync_stac_metadata,
)
from stac_utils import compute_utc_temporal_extent, profile_parquet  # noqa: E402

# Regex detectors for cell-level PII leaks.
SSN_RE = re.compile(r"\b(?!000|666|9\d\d)\d{3}-(?!00)\d{2}-(?!0000)\d{4}\b")
EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
WORKSTATION_HOME_RE = re.compile(
    r"(?:[A-Za-z]:\\Users\\[^\\\s]+|/Users/[^/\s]+/|/home/[^/\s]+/)",
    re.IGNORECASE,
)

# Public agency/government contact emails explicitly documented as non-personal.
ALLOWED_PUBLIC_EMAILS: frozenset[str] = frozenset({
    "submittals@ccdd6.org",
})
ALLOWED_PUBLIC_EMAIL_SUFFIXES: tuple[str, ...] = (".gov", ".mil")

# County deed/instrument identifier columns whose NNN-NN-NNNN format is not an SSN.
SSN_ALLOWLIST_COLS: frozenset[str] = frozenset({
    "docnum",
    "doc_num",
    "instrument_num",
    "instrument_number",
})

PERSONAL_NAME_COLS: frozenset[str] = frozenset({
    "first_name",
    "last_name",
    "firstname",
    "lastname",
    "resident_name",
    "homeowner_name",
    "contact_first_name",
    "contact_last_name",
})
RESIDENTIAL_ADDR_COLS: frozenset[str] = frozenset({
    "address_line_1",
    "home_address",
    "residential_address",
    "personal_address",
    "mailing_address_1",
})

DATE_COL_HINT_RE = re.compile(
    r"(date|_dt$|^dt_|time|timestamp|created|edited|updated|insp|eff|issued|submit|start|end|expire)",
    re.IGNORECASE,
)

# Epoch-ms bounds: 2000-01-01 to 2050-01-01 in milliseconds, plus ArcGIS negative sentinels.
EPOCH_MS_MIN = 946_684_800_000
EPOCH_MS_MAX = 2_524_608_000_000
ARCGIS_NEG_EPOCH_SENTINELS = {-2_208_988_800_000, -86_400_000}


def check_no_raw_epoch_ms(parquet_path: Path) -> list[str]:
    """Flag numeric columns holding unconverted Unix epoch-millisecond timestamps."""
    errors: list[str] = []
    pf = pq.ParquetFile(parquet_path)
    num_cols = [
        f.name
        for f in pf.schema_arrow
        if pa.types.is_integer(f.type) or pa.types.is_floating(f.type)
    ]
    if not num_cols:
        return errors

    table = pq.read_table(parquet_path, columns=num_cols)
    for col_name in num_cols:
        arr = table.column(col_name).drop_null()
        if len(arr) == 0:
            continue
        vals = arr.to_numpy(zero_copy_only=False).astype(np.float64)
        vals = vals[np.isfinite(vals)]
        if len(vals) == 0:
            continue

        is_date_named = bool(DATE_COL_HINT_RE.search(col_name))
        in_epoch_ms = (vals >= EPOCH_MS_MIN) & (vals <= EPOCH_MS_MAX)
        is_neg_sentinel = np.isin(vals, list(ARCGIS_NEG_EPOCH_SENTINELS))

        if is_date_named and (bool(in_epoch_ms.any()) or bool(is_neg_sentinel.any())):
            sample = int(vals[in_epoch_ms | is_neg_sentinel][0])
            errors.append(f"{parquet_path.name}: column '{col_name}' contains raw epoch-ms value ({sample})")
        elif bool(in_epoch_ms.any()):
            hits = vals[in_epoch_ms]
            # Unlabeled numeric column where >=50% of values are exact multiples of 1000 ms (whole seconds).
            if len(hits) >= max(3, int(len(vals) * 0.5)) and bool((np.mod(hits, 1000.0) == 0).all()):
                errors.append(
                    f"{parquet_path.name}: numeric column '{col_name}' appears to store raw epoch-ms ({int(hits[0])})"
                )
    return errors


def check_no_pii_leaks(parquet_path: Path, sample_limit: int = 200_000) -> list[str]:
    """Check Parquet schema and string cells for SSNs, personal emails, and residential home leaks."""
    errors: list[str] = []
    pf = pq.ParquetFile(parquet_path)
    names_lower = {f.name.lower() for f in pf.schema_arrow}

    # Schema-level residential home leak check (named individual + street/home address).
    has_personal_name = bool(names_lower & PERSONAL_NAME_COLS)
    has_res_addr = bool(names_lower & RESIDENTIAL_ADDR_COLS)
    if has_personal_name and has_res_addr:
        matched_names = sorted(names_lower & PERSONAL_NAME_COLS)
        matched_addrs = sorted(names_lower & RESIDENTIAL_ADDR_COLS)
        errors.append(
            f"{parquet_path.name}: residential/personal PII column pair detected "
            f"(names={matched_names}, addresses={matched_addrs})"
        )

    str_cols = [
        f.name
        for f in pf.schema_arrow
        if pa.types.is_string(f.type)
        or pa.types.is_large_string(f.type)
        or (
            pa.types.is_dictionary(f.type)
            and (pa.types.is_string(f.type.value_type) or pa.types.is_large_string(f.type.value_type))
        )
    ]
    if not str_cols:
        return errors

    table = pq.read_table(parquet_path, columns=str_cols)
    if table.num_rows > sample_limit:
        table = table.slice(0, sample_limit)

    for col_name in str_cols:
        arr = table.column(col_name).drop_null()
        if len(arr) == 0:
            continue
        if pa.types.is_dictionary(arr.type):
            arr = arr.cast(arr.type.value_type)
        # Deduplicate strings before regex scanning for speed.
        unique_vals = pa.compute.unique(arr).to_pylist()
        for val in unique_vals:
            if not isinstance(val, str) or not val:
                continue
            if col_name.lower() not in SSN_ALLOWLIST_COLS and SSN_RE.search(val):
                errors.append(f"{parquet_path.name}: SSN pattern detected in column '{col_name}'")
                break
            m_email = EMAIL_RE.search(val)
            if m_email:
                email = m_email.group(0).lower()
                if email not in ALLOWED_PUBLIC_EMAILS and not email.endswith(ALLOWED_PUBLIC_EMAIL_SUFFIXES):
                    errors.append(
                        f"{parquet_path.name}: non-public email '{email}' detected in column '{col_name}'"
                    )
                    break
            if WORKSTATION_HOME_RE.search(val):
                errors.append(
                    f"{parquet_path.name}: local workstation home path leak in column '{col_name}'"
                )
                break
    return errors


def check_valid_geometries(parquet_path: Path) -> list[str]:
    """Ensure every geometry in a spatial GeoParquet file is non-null, non-empty, and valid."""
    pf = pq.ParquetFile(parquet_path)
    kv = {k.decode(): v.decode() for k, v in (pf.metadata.metadata or {}).items()}
    if "geo" not in kv:
        return []

    geo_meta = json.loads(kv["geo"])
    geom_col = geo_meta.get("primary_column", "geometry")
    if geom_col not in pf.schema_arrow.names:
        return [f"{parquet_path.name}: primary geometry column '{geom_col}' missing"]

    tbl = pq.read_table(parquet_path, columns=[geom_col])
    wkb_list = tbl.column(geom_col).to_pylist()
    geoms = shapely.from_wkb(wkb_list)

    errors: list[str] = []
    n_missing = int(shapely.is_missing(geoms).sum())
    if n_missing:
        errors.append(f"{parquet_path.name}: {n_missing} null geometry row(s)")
    non_missing = geoms[~shapely.is_missing(geoms)]
    if len(non_missing):
        n_empty = int(shapely.is_empty(non_missing).sum())
        if n_empty:
            errors.append(f"{parquet_path.name}: {n_empty} empty geometry row(s)")
        n_invalid = int((~shapely.is_valid(non_missing)).sum())
        if n_invalid:
            errors.append(f"{parquet_path.name}: {n_invalid} invalid geometry row(s)")
    return errors


def check_geoparquet_v11_float32_bbox(parquet_path: Path) -> list[str]:
    """Validate GeoParquet 1.1 metadata, float32 bbox covering struct, and RG bbox statistics."""
    pf = pq.ParquetFile(parquet_path)
    kv = {k.decode(): v.decode() for k, v in (pf.metadata.metadata or {}).items()}
    if "geo" not in kv:
        return []

    errors: list[str] = []
    geo_meta = json.loads(kv["geo"])
    version = str(geo_meta.get("version") or "")
    if version != "1.1.0":
        errors.append(f"{parquet_path.name}: GeoParquet version is '{version}', expected '1.1.0'")

    pcol = geo_meta.get("primary_column", "geometry")
    col_meta = (geo_meta.get("columns") or {}).get(pcol) or {}
    covering = (col_meta.get("covering") or {}).get("bbox")
    expected_covering = {
        "xmin": ["bbox", "xmin"],
        "ymin": ["bbox", "ymin"],
        "xmax": ["bbox", "xmax"],
        "ymax": ["bbox", "ymax"],
    }
    if covering != expected_covering:
        errors.append(f"{parquet_path.name}: missing or non-standard GeoParquet 1.1 covering.bbox metadata")

    if "bbox" not in pf.schema_arrow.names:
        errors.append(f"{parquet_path.name}: missing 'bbox' covering column")
        return errors

    bbox_type = pf.schema_arrow.field("bbox").type
    if not pa.types.is_struct(bbox_type):
        errors.append(f"{parquet_path.name}: 'bbox' column is {bbox_type}, expected struct<float32>")
        return errors

    for sub in ("xmin", "ymin", "xmax", "ymax"):
        idx = bbox_type.get_field_index(sub)
        if idx < 0:
            errors.append(f"{parquet_path.name}: bbox struct missing field '{sub}'")
        else:
            ftype = bbox_type.field(idx).type
            if not pa.types.is_float32(ftype):
                errors.append(f"{parquet_path.name}: bbox.{sub} is {ftype}, expected float (float32)")

    md = pf.metadata
    if md.num_rows > 0:
        for rg_idx in range(md.num_row_groups):
            rg = md.row_group(rg_idx)
            stats_by_path = {
                rg.column(c).path_in_schema: rg.column(c).statistics for c in range(rg.num_columns)
            }
            for sub in ("bbox.xmin", "bbox.ymin", "bbox.xmax", "bbox.ymax"):
                st = stats_by_path.get(sub)
                if st is None or not st.has_min_max:
                    errors.append(f"{parquet_path.name}: row group {rg_idx} missing min/max statistics for {sub}")
                    break
    return errors


def check_stac_temporal_utc(coll_dir: Path, parquet_path: Path) -> list[str]:
    """Compare collection.json temporal extent against UTC-accurate DuckDB computation."""
    coll_json = coll_dir / "collection.json"
    if not coll_json.exists():
        return []
    coll = json.loads(coll_json.read_text())
    cid = coll.get("id") or coll_dir.name
    actual_intervals = (coll.get("extent") or {}).get("temporal", {}).get("interval") or [[None, None]]
    actual = actual_intervals[0]
    expected, _ = compute_utc_temporal_extent(parquet_path, collection_id=cid)
    if actual != expected:
        return [
            f"{coll_dir.name}: STAC temporal extent mismatch (collection.json={actual}, expected_utc={expected})"
        ]
    return []


# ---------------------------------------------------------------------------
# Unit / synthetic regression tests (no catalog/ mutation or dependency)
# ---------------------------------------------------------------------------


def test_stac_utils_utc_no_shift() -> list[str]:
    """Verify stac_utils computes exact UTC temporal extents even under America/Chicago TZ."""
    errors: list[str] = []
    old_tz = os.environ.get("TZ")
    os.environ["TZ"] = "America/Chicago"
    if hasattr(time, "tzset"):
        time.tzset()

    try:
        with tempfile.TemporaryDirectory(prefix="test_utc_") as tmp_str:
            tmp = Path(tmp_str)
            pq_path = tmp / "sample_utc.parquet"
            prof_path = tmp / "profile.json"

            # Midnight UTC dates that previously shifted back 5-6 hours to prior calendar day.
            tbl = pa.table({
                "id": pa.array([1, 2, 3]),
                "created_utc": pa.array(
                    [
                        datetime(2017, 3, 27, 0, 0, 0, tzinfo=timezone.utc),
                        datetime(2026, 5, 30, 22, 37, 20, tzinfo=timezone.utc),
                        datetime(2026, 9, 14, 0, 0, 0, tzinfo=timezone.utc),
                    ],
                    type=pa.timestamp("us", tz="UTC"),
                ),
                "winter_utc": pa.array(
                    [
                        datetime(2016, 1, 17, 0, 0, 0, tzinfo=timezone.utc),
                        None,
                        datetime(2024, 1, 15, 0, 0, 0, tzinfo=timezone.utc),
                    ],
                    type=pa.timestamp("us", tz="UTC"),
                ),
                "bogus_sentinel": pa.array(
                    [
                        datetime(1899, 12, 30, 0, 0, 0, tzinfo=timezone.utc),
                        datetime(1900, 1, 1, 0, 0, 0, tzinfo=timezone.utc),
                        None,
                    ],
                    type=pa.timestamp("us", tz="UTC"),
                ),
                "plain_date": pa.array(
                    [date(2020, 6, 1), date(2021, 7, 4), date(2022, 8, 9)],
                    type=pa.date32(),
                ),
            })
            pq.write_table(tbl, pq_path)

            interval, col_ranges = compute_utc_temporal_extent(pq_path, collection_id="cameron-cad-parcels-2026")
            if interval != ["2016-01-17T00:00:00Z", "2026-09-14T00:00:00Z"]:
                errors.append(f"UTC interval shifted or included bogus dates: got {interval}")
            if col_ranges.get("created_utc") != {
                "min": "2017-03-27T00:00:00Z",
                "max": "2026-09-14T00:00:00Z",
            }:
                errors.append(f"created_utc range wrong: got {col_ranges.get('created_utc')}")
            if "bogus_sentinel" in col_ranges:
                errors.append(f"bogus <1950 sentinel leaked into col_ranges: {col_ranges['bogus_sentinel']}")

            # Historical datasets must keep pre-1950 dates when allow_historical=True or historical slug.
            hist_interval, _ = compute_utc_temporal_extent(pq_path, collection_id="cameron-historic-landmarks")
            if hist_interval[0] != "1899-12-30T00:00:00Z":
                errors.append(f"historical collection did not preserve pre-1950 min date: {hist_interval}")

            prof = profile_parquet(
                parquet_path=pq_path,
                collection_id="cameron-cad-parcels-2026",
                subcatalog="parcels-and-property",
                is_spatial=False,
                bbox_wgs84=[-97.9, 25.8, -97.1, 26.4],
                crs_str=None,
                out_profile_path=prof_path,
            )
            if prof["temporal_interval"] != ["2016-01-17T00:00:00Z", "2026-09-14T00:00:00Z"]:
                errors.append(f"profile_parquet temporal_interval shifted: got {prof['temporal_interval']}")
    finally:
        if old_tz is None:
            os.environ.pop("TZ", None)
        else:
            os.environ["TZ"] = old_tz
        if hasattr(time, "tzset"):
            time.tzset()

    return errors


def test_repack_spatial_and_hygiene_gates() -> list[str]:
    """Verify spatial GeoParquet 1.1 float32 bbox, Hilbert sort, hygiene, safety guard, and gates."""
    errors: list[str] = []
    with tempfile.TemporaryDirectory(prefix="test_repack_") as tmp_str:
        tmp = Path(tmp_str)

        # 1. Build synthetic spatial GeoParquet with float64 bbox, ArcGIS junk, whitespace/'nan'/'None',
        #    one 100%-null column, and one self-intersecting bowtie polygon.
        poly_valid = shapely.Polygon([(-97.50123456789, 26.00123456789), (-97.49, 26.00123456789), (-97.49, 26.01), (-97.50123456789, 26.01)])
        poly_bowtie = shapely.Polygon([(-97.60, 26.10), (-97.59, 26.11), (-97.59, 26.10), (-97.60, 26.11)])
        poly_east = shapely.Polygon([(-97.20, 26.05), (-97.19, 26.05), (-97.19, 26.06), (-97.20, 26.06)])
        geoms = [poly_valid, poly_bowtie, poly_east]
        bounds = shapely.bounds(geoms)

        bbox_f64 = pa.StructArray.from_arrays(
            [pa.array(bounds[:, i], type=pa.float64()) for i in range(4)],
            names=["xmin", "ymin", "xmax", "ymax"],
        )
        geo_meta = {
            "version": "1.1.0",
            "primary_column": "geometry",
            "columns": {
                "geometry": {
                    "encoding": "WKB",
                    "geometry_types": ["Polygon"],
                    "covering": {
                        "bbox": {
                            "xmin": ["bbox", "xmin"],
                            "ymin": ["bbox", "ymin"],
                            "xmax": ["bbox", "xmax"],
                            "ymax": ["bbox", "ymax"],
                        }
                    },
                }
            },
        }
        raw_tbl = pa.table({
            "OBJECTID": pa.array([1, 2, 3]),
            "OBJECTID_1": pa.array([1, 2, 3]),
            "GlobalID": pa.array(["{a}", "{b}", "{c}"]),
            "Shape__Area": pa.array([10.0, 20.0, 30.0]),
            "created_user": pa.array(["staff1", "staff2", "staff3"]),
            "prop_id": pa.array(["P1", "P2", "P3"]),
            "label": pa.array(["  Alpha ", " ", "nan"]),
            "note": pa.array(["None", "", "ok"]),
            "empty_col": pa.array([None, None, None], type=pa.string()),
            "updated_ts": pa.array(
                [
                    datetime(2025, 1, 2, 0, 0, 0, tzinfo=timezone.utc),
                    datetime(2025, 6, 15, 0, 0, 0, tzinfo=timezone.utc),
                    datetime(1900, 1, 1, 0, 0, 0, tzinfo=timezone.utc),
                ],
                type=pa.timestamp("us", tz="UTC"),
            ),
            "geometry": pa.array(shapely.to_wkb(geoms), type=pa.binary()),
            "bbox": bbox_f64,
        }).replace_schema_metadata({b"geo": json.dumps(geo_meta).encode("utf-8")})

        src_pq = tmp / "src.parquet"
        out_pq = tmp / "out.parquet"
        pq.write_table(raw_tbl, src_pq)

        # Pre-repack must fail float32 bbox and invalid geometry checks.
        if not check_geoparquet_v11_float32_bbox(src_pq):
            errors.append("float32 bbox gate failed to reject float64 bbox")
        if not check_valid_geometries(src_pq):
            errors.append("geometry validity gate failed to reject bowtie polygon")

        details = repack_spatial_parquet(src_pq, out_pq, collection_id="synthetic-parcels", row_group_rows=2)

        # Post-repack must pass all spatial hygiene gates.
        errors.extend(check_geoparquet_v11_float32_bbox(out_pq))
        errors.extend(check_valid_geometries(out_pq))
        errors.extend(check_no_raw_epoch_ms(out_pq))
        errors.extend(check_no_pii_leaks(out_pq))

        info = inspect_parquet(out_pq)
        if info["bbox_dtype"] != "float":
            errors.append(f"repacked bbox_dtype expected 'float', got {info['bbox_dtype']}")
        if info["rows"] != 3:
            errors.append(f"repacked row count expected 3, got {info['rows']}")
        if details["cells_nulled"] != 4:
            errors.append(f"expected 4 nulled cells (' ', 'nan', 'None', ''), got {details['cells_nulled']}")

        out_tbl = pq.read_table(out_pq)
        for junk in ("OBJECTID", "OBJECTID_1", "GlobalID", "Shape__Area", "created_user", "empty_col"):
            if junk in out_tbl.column_names:
                errors.append(f"expected junk/null column '{junk}' to be dropped")
        if "prop_id" not in out_tbl.column_names:
            errors.append("domain ID column 'prop_id' was unexpectedly dropped")

        # Verify outward rounding: float64(bbox.xmin) <= exact geom xmin & float64(bbox.xmax) >= exact geom xmax.
        out_geoms = shapely.from_wkb(out_tbl.column("geometry").to_pylist())
        out_bounds = shapely.bounds(out_geoms)
        bbox_struct = out_tbl.column("bbox").combine_chunks()
        if not bool((bbox_struct.field("xmin").to_numpy().astype(np.float64) <= out_bounds[:, 0]).all()):
            errors.append("float32 bbox.xmin not outward-rounded (greater than exact xmin)")
        if not bool((bbox_struct.field("xmax").to_numpy().astype(np.float64) >= out_bounds[:, 2]).all()):
            errors.append("float32 bbox.xmax not outward-rounded (less than exact xmax)")

        # 2. Verify OBJECTID is preserved when it is the ONLY ID column.
        sole_id_tbl = pa.table({
            "OBJECTID": pa.array([1, 2, 3]),
            "Shape__Area": pa.array([1.0, 2.0, 3.0]),
            "description": pa.array(["a", "b", "c"]),
            "geometry": pa.array(shapely.to_wkb([poly_valid, poly_valid, poly_east]), type=pa.binary()),
        }).replace_schema_metadata({b"geo": json.dumps(geo_meta).encode("utf-8")})
        sole_src = tmp / "sole.parquet"
        sole_out = tmp / "sole_out.parquet"
        pq.write_table(sole_id_tbl, sole_src)
        repack_spatial_parquet(sole_src, sole_out, collection_id="synthetic-sole-id")
        if "OBJECTID" not in pq.ParquetFile(sole_out).schema_arrow.names:
            errors.append("OBJECTID was dropped even though it was the only ID column")

        # 3. Verify >50% all-null safety guard raises warning and refuses to drop null columns.
        mostly_null_tbl = pa.table({
            "id": pa.array([1, 2]),
            "null_a": pa.array([None, None], type=pa.string()),
            "null_b": pa.array([None, None], type=pa.string()),
            "null_c": pa.array([None, None], type=pa.string()),
        })
        mn_src = tmp / "mostly_null.parquet"
        mn_out = tmp / "mostly_null_out.parquet"
        pq.write_table(mostly_null_tbl, mn_src)
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            mn_details = repack_tabular_parquet(mn_src, mn_out, collection_id="synthetic-mostly-null")
        if not caught or not mn_details["warnings"]:
            errors.append(">50% null-column safety guard failed to emit a warning")
        if mn_details["dropped_null_cols"]:
            errors.append(f">50% safety guard dropped columns instead of preserving: {mn_details['dropped_null_cols']}")

        # 4. Verify tabular composite sort + STAC sync (collection.json + item.json).
        tab_tbl = pa.table({
            "year": pa.array([2024, 2022, 2024, 2022]),
            "ori": pa.array(["TX002", "TX001", "TX001", "TX002"]),
            "incident_date": pa.array([date(2024, 5, 1), date(2022, 3, 1), date(2024, 1, 1), date(2022, 8, 1)]),
        })
        coll_dir = tmp / "coll"
        coll_dir.mkdir()
        tab_src = tmp / "tab_src.parquet"
        tab_out = coll_dir / "fbi-nibrs-cameron-incidents.parquet"
        pq.write_table(tab_tbl, tab_src)
        repack_tabular_parquet(tab_src, tab_out, collection_id="fbi-nibrs-cameron-incidents", row_group_rows=2)
        sorted_tab = pq.read_table(tab_out)
        if sorted_tab.column("year").to_pylist() != [2022, 2022, 2024, 2024]:
            errors.append(f"tabular composite sort failed: years={sorted_tab.column('year').to_pylist()}")
        if sorted_tab.column("ori").to_pylist() != ["TX001", "TX002", "TX001", "TX002"]:
            errors.append(f"tabular composite secondary sort failed: ori={sorted_tab.column('ori').to_pylist()}")

        (coll_dir / "collection.json").write_text(json.dumps({
            "type": "Collection",
            "id": "fbi-nibrs-cameron-incidents",
            "assets": {"data": {"href": "./fbi-nibrs-cameron-incidents.parquet", "file:size": 0, "file:checksum": ""}},
            "extent": {"spatial": {"bbox": [[-97.9, 25.8, -97.1, 26.4]]}, "temporal": {"interval": [[None, None]]}},
            "table:columns": [],
            "table:row_count": 0,
        }))
        (coll_dir / "item.json").write_text(json.dumps({
            "type": "Feature",
            "id": "fbi-nibrs-cameron-incidents",
            "properties": {"table:row_count": 0, "start_datetime": None, "end_datetime": None},
            "assets": {"data": {"href": "./fbi-nibrs-cameron-incidents.parquet", "file:size": 0, "file:checksum": ""}},
        }))
        sync_res = sync_stac_metadata(coll_dir, tab_out, is_spatial=False)
        if sync_res["temporal_interval"] != ["2022-03-01T00:00:00Z", "2024-05-01T00:00:00Z"]:
            errors.append(f"sync_stac_metadata temporal interval wrong: {sync_res['temporal_interval']}")
        if "item.json" not in sync_res["synced_items"]:
            errors.append("sync_stac_metadata did not sync item.json")
        errors.extend(check_stac_temporal_utc(coll_dir, tab_out))

        # 5. Verify PMTiles rebuild + -y whitelist + style field preservation.
        pm_coll = tmp / "pm_coll"
        (pm_coll / "styles").mkdir(parents=True)
        (pm_coll / "styles" / "default.json").write_text(json.dumps({
            "version": 8,
            "layers": [{"id": "l", "paint": {"fill-color": ["match", ["get", "note"], "ok", "#fff", "#000"]}}],
        }))
        sel = select_pmtiles_fields("synthetic-parcels", ["prop_id", "label", "note"], ["note"], ["prop_id"])
        if sel != ["note", "prop_id"]:
            errors.append(f"select_pmtiles_fields failed to union style fields: {sel}")
        pm_out = pm_coll / "synthetic-parcels.pmtiles"
        pm_info = rebuild_pmtiles(
            out_pq,
            pm_out,
            collection_id="synthetic-parcels",
            coll_dir=pm_coll,
            keep_fields=["prop_id"],
            max_zoom=14,
        )
        if not pm_out.exists() or pm_info["file_bytes"] <= 0:
            errors.append("rebuild_pmtiles failed to produce valid PMTiles file")
        if "note" not in pm_info["kept_fields"] or "prop_id" not in pm_info["kept_fields"]:
            errors.append(f"rebuild_pmtiles dropped expected fields: {pm_info['kept_fields']}")

    return errors


def test_negative_detectors() -> list[str]:
    """Verify epoch-ms and PII leak detectors catch synthetic violations cleanly."""
    errors: list[str] = []
    with tempfile.TemporaryDirectory(prefix="test_neg_") as tmp_str:
        tmp = Path(tmp_str)

        # Raw epoch-ms detector
        epoch_pq = tmp / "epoch_bad.parquet"
        pq.write_table(
            pa.table({
                "PS02_POST_STAT_CHNG_DT": pa.array([1493856000000, 1774396800000]),
                "IE02_INSP_DT_RTN": pa.array([-2208988800000, 1700000000000]),
            }),
            epoch_pq,
        )
        epoch_errs = check_no_raw_epoch_ms(epoch_pq)
        if len(epoch_errs) != 2:
            errors.append(f"expected 2 epoch-ms detections, got {len(epoch_errs)}: {epoch_errs}")

        # PII detector: SSN, personal email, residential home leak, workstation path
        pii_pq = tmp / "pii_bad.parquet"
        pq.write_table(
            pa.table({
                "first_name": pa.array(["Jane"]),
                "last_name": pa.array(["Doe"]),
                "address_line_1": pa.array(["123 Main St"]),
                "email": pa.array(["jane.doe@gmail.com"]),
                "tax_note": pa.array(["SSN 123-45-6789"]),
                "doc_path": pa.array([r"C:\Users\agreco\Documents\secret.dwg"]),
            }),
            pii_pq,
        )
        pii_errs = check_no_pii_leaks(pii_pq)
        if len(pii_errs) < 4:
            errors.append(f"expected >=4 PII detections (schema+email+ssn+path), got {len(pii_errs)}: {pii_errs}")

        # Public .gov / allowlisted email and county deed instrument number must NOT trigger false positive
        clean_pq = tmp / "pii_ok.parquet"
        pq.write_table(
            pa.table({
                "district_name": pa.array(["CCDD #6"]),
                "eng_permits": pa.array(["submittals@ccdd6.org"]),
                "agency_email": pa.array(["info@cameroncountytx.gov"]),
                "docnum": pa.array(["142-15-7971"]),
            }),
            clean_pq,
        )
        clean_errs = check_no_pii_leaks(clean_pq)
        if clean_errs:
            errors.append(f"false positive on public agency emails: {clean_errs}")

    return errors


def audit_catalog(catalog_dir: Path) -> tuple[int, list[str]]:
    """Run all data hygiene checks across every Parquet collection under catalog_dir."""
    errors: list[str] = []
    checked = 0
    for coll_json in sorted(catalog_dir.glob("*/*/collection.json")):
        coll_dir = coll_json.parent
        coll = json.loads(coll_json.read_text())
        data_href = (coll.get("assets") or {}).get("data", {}).get("href") or ""
        if not data_href.lower().endswith(".parquet"):
            continue
        pq_path = coll_dir / Path(data_href).name
        if not pq_path.exists():
            continue
        checked += 1
        errors.extend(check_stac_temporal_utc(coll_dir, pq_path))
        errors.extend(check_no_raw_epoch_ms(pq_path))
        errors.extend(check_no_pii_leaks(pq_path))
        errors.extend(check_valid_geometries(pq_path))
        errors.extend(check_geoparquet_v11_float32_bbox(pq_path))
    return checked, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="956maps-catalog data hygiene & pipeline regression gate.")
    parser.add_argument(
        "--unit-only",
        action="store_true",
        help="Run self-contained unit/regression tests only without scanning catalog/.",
    )
    parser.add_argument(
        "--catalog",
        type=Path,
        default=ROOT / "catalog",
        help="Catalog directory to audit (skipped when --unit-only or CI_LIGHT=1).",
    )
    args = parser.parse_args(argv)

    all_errors: list[str] = []
    unit_suite: list[tuple[str, Any]] = [
        ("stac_utils UTC & placeholder dates", test_stac_utils_utc_no_shift),
        ("repack spatial/tabular/PMTiles hygiene", test_repack_spatial_and_hygiene_gates),
        ("epoch-ms & PII negative detectors", test_negative_detectors),
    ]
    for label, fn in unit_suite:
        errs = fn()
        if errs:
            all_errors.extend(f"[unit:{label}] {e}" for e in errs)
        else:
            print(f"OK [unit]: {label}")

    if not args.unit_only and os.environ.get("CI_LIGHT") != "1" and args.catalog.is_dir():
        checked, cat_errs = audit_catalog(args.catalog)
        if cat_errs:
            all_errors.extend(f"[catalog] {e}" for e in cat_errs)
        else:
            print(f"OK [catalog]: {checked} Parquet collection(s) passed all data hygiene gates")

    if all_errors:
        print("\n".join(f"error  {e}" for e in all_errors))
        return 1
    print("OK: data hygiene gate passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

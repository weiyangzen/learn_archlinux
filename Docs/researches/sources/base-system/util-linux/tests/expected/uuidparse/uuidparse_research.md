# Research: sources/base-system/util-linux/tests/expected/uuidparse/uuidparse

Source group: `group-009387-086b812566e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/expected/uuidparse/time`

- **Purpose**: Golden output for a `uuidparse` test case focused on timestamp extraction for time-bearing UUID types.
- **Important symbols/config**:
  - Column schema: `VARIANT TYPE TIME`.
  - Covers `DCE` variant with `time-based` (v1), `time-v6`, `time-v7`.
  - Expected timestamps are normalized to `+00:00`.
  - Precision differs by type: v1/v6 show `...,123456`; v7 shows `...,123000` (millisecond-style payload behavior).
- **Dependencies**:
  - Depends on stable `uuidparse` output formatting (column spacing, labels).
  - Depends on parser logic for UUID version-specific time decoding.
- **Integration role**:
  - Regression guard for decoding and rendering of UUID embedded time across v1/v6/v7.
  - Complements broader classification tests in sibling expected files.
- **Risks**:
  - Fragile to formatting changes (headers/spacing/precision text).
  - Time precision expectations can fail if implementation changes rounding/truncation rules for v7.
- **Study notes**:
  - Useful quick reference for how util-linux expects v7 time display to differ from v1/v6 at sub-second precision.

## `sources/base-system/util-linux/tests/expected/uuidparse/uuidparse`

- **Purpose**: Comprehensive golden output for `uuidparse` classification: UUID validity, variant detection, type/version mapping, optional decoded time, and exit status.
- **Important symbols/config**:
  - Column schema: `UUID VARIANT TYPE TIME`.
  - Variant coverage: `NCS`, `DCE`, `Microsoft`, `other`, plus `invalid`.
  - DCE type mapping shown explicitly:
    - `unknown`, `DCE`, `name-based` (v3), `random` (v4), `sha1-based` (v5), `time-v6`, `time-based` (v1), `time-v7`, `vendor`.
  - Includes edge cases:
    - Nil-like/version-manipulated UUIDs.
    - Historical lower-bound-like timestamp (`1582-10-15` for v6 sample).
    - Invalid input row must print `invalid invalid invalid`.
  - Final line: `return value: 0` is part of expected behavior contract.
- **Dependencies**:
  - Depends on deterministic formatting and label vocabulary from `uuidparse`.
  - Depends on timestamp conversion logic (including unusual historical/future dates).
  - Likely consumed by a shell/Make test harness doing text diff against this file.
- **Integration role**:
  - Acts as a high-signal regression baseline for the CLI parser/classifier.
  - Validates both semantic decoding and user-facing output contract.
- **Risks**:
  - High brittleness to benign output wording/spacing changes.
  - Timestamp precision/rendering changes can break tests even if parsing is still correct.
  - Locale/timezone drift would break expectations if output stopped being UTC-normalized.
- **Study notes**:
  - This file doubles as behavioral documentation of util-linux UUID taxonomy.
  - The mixed synthetic and real UUID samples help verify nibble-based variant/version decoding against realistic strings.


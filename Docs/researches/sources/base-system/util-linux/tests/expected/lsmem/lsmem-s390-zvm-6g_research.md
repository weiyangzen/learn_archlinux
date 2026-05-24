# Research: sources/base-system/util-linux/tests/expected/lsmem/lsmem-s390-zvm-6g

Source group: `group-009352-5b952c5e1207`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/expected/lsmem/lsmem-s390-zvm-6g`

**Purpose**
- Golden expected-output fixture for `lsmem` on an s390 z/VM-like 6G memory layout.
- Verifies formatting and semantic behavior across multiple modes: default, `--all`, `--raw`, `--json`, `--output-all`, and different `--split` strategies.

**Important symbols / configuration under test**
- Core columns: `RANGE`, `SIZE`, `STATE`, `REMOVABLE`, `BLOCK`, `NODE`, `ZONES`.
- Split behavior:
  - `--split=STATE,REMOVABLE` groups contiguous ranges only when both fields match.
  - `--split none` collapses to broad continuous ranges regardless of state.
  - full split on all columns preserves finer segmentation.
- Memory characteristics encoded in fixture:
  - Block size `256M`.
  - Mixed online/offline blocks (notably block `14` and `20-23` offline).
  - Zone transitions: `DMA`, `DMA/Normal`, `Normal`, `Normal/Movable`, `Movable/Normal`, `Movable`.
- JSON expectations include boolean `removable` values and structured `"memory"` array objects.

**Dependencies / integration role**
- Depends on `lsmem` output contract (column order, units, booleans, spacing semantics per mode).
- Acts as regression oracle in util-linux test suite for parser/formatter and split/coalescing logic.

**Risks**
- High brittleness to output-format changes (header spacing, unit rounding like `1.8G`, blank removable field for offline rows in text mode).
- Zone string ordering (`Normal/Movable` vs `Movable/Normal`) is significant and easy to regress.
- JSON/text parity issues: offline entries in text may show blank removable while JSON uses explicit boolean.

**Study notes**
- This fixture is good for validating mixed-state hotplug scenarios.
- Strong cross-check target for ensuring split rules are deterministic across human-readable, raw, and JSON modes.


### FILE: `sources/base-system/util-linux/tests/expected/lsmem/lsmem-x86_64-16g`

**Purpose**
- Golden expected-output fixture for `lsmem` on x86_64 with 16G online memory, no offline memory.
- Exercises dense block-level topology and aggregation behavior across the same command matrix as above.

**Important symbols / configuration under test**
- Block size is `128M` (smaller granularity than s390 fixture), yielding many blocks (`0`..`135`, with a hole `24-31` reflected in address jump).
- No offline memory: `Total offline memory: 0B`; all rows `STATE=online`.
- Zone coverage:
  - low ranges include `None` and `DMA32`;
  - high ranges mostly `Normal`;
  - terminal block also shows `None` zone.
- `REMOVABLE` alternates in patterned/non-patterned ways, testing coalescing boundaries.
- `--split none` expected to produce two broad ranges (`3G` and `13G`) due to address discontinuity.

**Dependencies / integration role**
- Depends on strict `lsmem` rendering rules for tables/raw/json and column extension (`-o +ZONES`).
- Serves as architecture-specific regression baseline for x86_64 zone naming and block coalescing behavior.

**Risks**
- Very sensitive to sorting/grouping logic changes because many adjacent 128M segments differ by one field.
- Potential flakiness if size formatting or alignment policy changes.
- Zone label policy (`None`, `DMA32`, `Normal`) must remain stable across output modes.

**Study notes**
- Useful stress case for split algorithm correctness due to frequent removable toggles.
- Complements s390 fixture: together they cover offline handling, zone transitions, and architecture-dependent zone vocabularies.


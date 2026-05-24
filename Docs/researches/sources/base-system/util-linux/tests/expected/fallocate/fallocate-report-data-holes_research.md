# Research: sources/base-system/util-linux/tests/expected/fallocate/fallocate-report-data-holes

Source group: `group-009322-83ca7fe85f3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/fallocate/collapse-range`
- **Purpose:** Golden output for a `fallocate --collapse-range` test; verifies byte-pattern shift after removing a range.
- **Important symbols/config:** Hexdump-like blocks: leading `aa` region then `55` region; `*` means repeated lines in canonical hexdump output.
- **Dependencies:** Test harness comparison logic, `fallocate` collapse-range support, stable hexdump formatter.
- **Integration role:** Acts as expected stdout for regression checks that range collapse preserves surrounding data ordering.
- **Risks:** Output is format-sensitive (spacing, `|...|`, repetition marker), and behavior can vary by filesystem/kernel support for collapse-range.
- **Study notes:** Compare with the corresponding test script’s pre/post-write layout and collapse offset/length to confirm why `55` follows `aa`.

### `sources/base-system/util-linux/tests/expected/fallocate/fallocate-alloc`
- **Purpose:** Expected numeric result (`384`) from allocation-related test logic.
- **Important symbols/config:** Single scalar value, likely parsed/compared exactly.
- **Dependencies:** Underlying command/reporting path that emits this numeric metric.
- **Integration role:** Minimal golden file for strict value assertion in test harness.
- **Risks:** Brittle if units, rounding, or output mode changes upstream.
- **Study notes:** Check calling test to identify what `384` represents (blocks, sectors, or bytes in test-specific units).

### `sources/base-system/util-linux/tests/expected/fallocate/fallocate-dig-holes`
- **Purpose:** Expected summary text for converting file extents into sparse holes.
- **Important symbols/config:** `<testfile>`, `1 holes`, `1 MiB (1048576 bytes, 33.33% of the file)`.
- **Dependencies:** Hole-detection/reporting implementation, deterministic size math, locale-independent decimal formatting.
- **Integration role:** Verifies user-facing report for “dig holes” operation.
- **Risks:** Locale/wording drift, percentage formatting differences, filesystem behavior affecting detected hole counts.
- **Study notes:** Cross-check test fixture file size (implied 3 MiB total from 33.33% = 1 MiB).

### `sources/base-system/util-linux/tests/expected/fallocate/fallocate-report-data-holes`
- **Purpose:** Golden summary for a report mode where only **data holes** are detected.
- **Important symbols/config:** Two counters:
  - `file holes: 0 ... 0.00%`
  - `data holes: 1 ... 33.33%`
- **Dependencies:** Distinction logic between file holes vs data holes.
- **Integration role:** Confirms classification logic and summary formatting in reporting command.
- **Risks:** Semantics can differ by filesystem punch/zero behavior; exact phrasing and spacing are strict.
- **Study notes:** Useful for understanding util-linux’s terminology split between logical sparse holes and data-level zero regions.

### `sources/base-system/util-linux/tests/expected/fallocate/fallocate-report-file-holes`
- **Purpose:** Complementary golden summary where only **file holes** are detected.
- **Important symbols/config:** Inverse of previous file:
  - `file holes: 1 ... 33.33%`
  - `data holes: 0 ... 0.00%`
- **Dependencies:** Same reporting path, but with test setup that produces sparse extents rather than data-hole classification.
- **Integration role:** Paired case to validate mutual exclusivity and correct accounting.
- **Risks:** Same formatting and filesystem sensitivity issues.
- **Study notes:** Read together with `...report-data-holes` to infer expected classifier boundary conditions.

### `sources/base-system/util-linux/tests/expected/fallocate/insert-range`
- **Purpose:** Golden hexdump for `fallocate --insert-range`; validates insertion of zeroed gap and right-shift of trailing data.
- **Important symbols/config:** Sequence shows `aa` region, inserted `00` region, then `ff` region; `*` for repetition compression.
- **Dependencies:** Insert-range kernel/filesystem support and deterministic dump tool output.
- **Integration role:** Regression guard for data movement semantics when expanding file by range insertion.
- **Risks:** Unsupported filesystems may fail/skip; expected output tightly coupled to exact dump formatting.
- **Study notes:** Map pattern transitions to insertion offset to verify no corruption at boundaries.

### `sources/base-system/util-linux/tests/expected/fallocate/punch-hole`
- **Purpose:** Expected output for `--punch-hole`; checks sparse-hole count and visible zeroed region in dump.
- **Important symbols/config:** Header `file holes: 1 holes` plus patterned regions: `aa`, `ee`, `00`, `ff`, `dd`.
- **Dependencies:** Punch-hole behavior, hole accounting (`file holes`), and stable hexdump.
- **Integration role:** Validates that punching creates a file-level sparse hole while preserving surrounding byte patterns.
- **Risks:** Some filesystems can emulate with written zeros instead of true sparse extents, affecting hole count.
- **Study notes:** Distinct surrounding markers (`ee`, `ff`, `dd`) help detect accidental overwrite outside punched span.

### `sources/base-system/util-linux/tests/expected/fallocate/zero-range`
- **Purpose:** Expected output for `--zero-range`; validates zeroing behavior and data-hole reporting.
- **Important symbols/config:** Header `data holes: 1 holes`; pattern transitions `aa` -> `00` -> `dd`.
- **Dependencies:** Zero-range implementation and data-hole detection path.
- **Integration role:** Confirms zero-range creates a data-hole-classified region (per this test’s reporting model) without altering adjacent data.
- **Risks:** Kernel/filesystem differences may classify zeroed extents differently (data vs file holes), causing portability flakes.
- **Study notes:** Compare directly with `punch-hole` expected output to study semantic/reporting differences between zeroing and punching.


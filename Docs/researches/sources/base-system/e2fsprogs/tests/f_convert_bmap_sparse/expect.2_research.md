# Research: sources/base-system/e2fsprogs/tests/f_convert_bmap_sparse/expect.2

Source group: `group-001640-f3cae03bfc01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/e2fsprogs/tests/f_convert_bmap_sparse/expect.1`

- **Purpose:** Golden output for the first phase of the test: inspect `/realmode.bin`, run `tune2fs -O extent`, then run `fsck -E bmap2extent`.
- **Important symbols/config:** Captures `debugfs stat` block map before/around conversion and expects `Pass 1E: Optimizing extent trees` plus `FILE SYSTEM WAS MODIFIED` and exit status `0`.
- **Dependencies:** Output format stability of `debugfs`, `e2fsck`, and filter normalization (`filter.sed`) used by the harness.
- **Integration role:** Used by `script` as `EXP1` and compared to generated `OUT1`; this is the primary assertion that conversion path executed and changed metadata.
- **Risks:** Fragile against version-dependent wording/format changes (inode/block display, pass text) if filter rules are incomplete.
- **Study notes:** Key semantic signal is conversion/optimization behavior, not literal inode numbers/timestamps.

## `sources/base-system/e2fsprogs/tests/f_convert_bmap_sparse/expect.2`

- **Purpose:** Golden output for second fsck pass and extent-tree verification of `/realmode.bin`.
- **Important symbols/config:** Expects clean fsck pass sequence (no modification banner), exit status `0`, and `debugfs ex` showing sparse logical ranges (`0`, `4-8`, `20`) mapped as extents.
- **Dependencies:** `debugfs ex` output format, second fsck invocation options, and harness filtering.
- **Integration role:** Used as `EXP2` for post-conversion validation that block-map file is now represented as extents with sparse holes preserved.
- **Risks:** Extent print formatting/flags can vary across tool versions, causing false negatives.
- **Study notes:** This file verifies the **resulting layout model** (extent entries), complementing `expect.1` which verifies conversion activity.

## `sources/base-system/e2fsprogs/tests/f_convert_bmap_sparse/image.gz`

- **Purpose:** Compressed seed filesystem image used as test input.
- **Important symbols/config:** Binary fixture (`image.gz`), decompressed into `$TMPFILE` unless `SKIP_GUNZIP=true`.
- **Dependencies:** `gunzip`, and the image content being compatible with the tested `e2fsprogs` tooling.
- **Integration role:** Provides deterministic starting state containing `/realmode.bin` in block-map form for conversion testing.
- **Risks:** Opaque binary artifact; corruption or silent fixture drift is hard to review in code diff workflows.
- **Study notes:** Treat as canonical test vector; inspect by decompressing and probing via `debugfs`/`dumpe2fs` when deeper analysis is needed.

## `sources/base-system/e2fsprogs/tests/f_convert_bmap_sparse/name`

- **Purpose:** Human-readable one-line test description.
- **Important symbols/config:** `convert sparse blockmap file to extents file`.
- **Dependencies:** Consumed by surrounding test framework conventions for labeling/reporting.
- **Integration role:** Documentation/identification only; no runtime logic.
- **Risks:** Minimal; stale phrasing can mislead if test behavior evolves.
- **Study notes:** Confirms test intent aligns with `-E bmap2extent` flow in script.

## `sources/base-system/e2fsprogs/tests/f_convert_bmap_sparse/script`

- **Purpose:** End-to-end harness driver for conversion test: setup fixture, run conversion, capture outputs, compare against expectations, report pass/fail.
- **Important symbols/config:**
  - Environment-overridable vars: `IMAGE`, `FSCK_OPT`, `SECOND_FSCK_OPT`, `OUT1`, `OUT2`, `EXP1`, `EXP2`, `DESCRIPTION`.
  - Control flags: `SKIP_GUNZIP`, `SKIP_VERIFY`, `ONE_PASS_ONLY`, `PASS_ZERO`, `SKIP_CLEANUP`.
  - Tool vars: `$DEBUGFS`, `$TUNE2FS`, `$FSCK`, `filter.sed` via `$cmd_dir/filter.sed`.
  - Hooks: `PREP_CMD`, `AFTER_CMD`.
- **Dependencies:** Shell utilities (`gunzip`, `sed`, `cmp`, `diff`, `cp`, `rm`), e2fsprogs binaries, and surrounding test framework variables (`$test_dir`, `$test_name`, `$TMPFILE`, `$cmd_dir`, `$DIFF_OPTS`).
- **Integration role:** Core executor for this case in the e2fsprogs test suite; orchestrates two-pass verification:
  - Pass 1: `debugfs stat` + enable extent feature + `fsck -E bmap2extent`.
  - Pass 2: regular fsck + `debugfs ex` to confirm extent mapping.
- **Risks:**
  - Uses `eval $PREP_CMD`/`eval $AFTER_CMD` (command-injection surface if inputs are untrusted).
  - Unquoted variable expansions (`[ -f $test_dir/expect.1.gz ]`, `cmp -s $OUT1 $EXP1`, etc.) can break on whitespace/special chars.
  - Tight coupling to textual outputs despite filtering.
- **Study notes:** The behavioral contract is encoded by `expect.1/expect.2`; script mechanics are generic and reusable across similar fsck/fixture tests.


# Research: sources/base-system/e2fsprogs/tests/f_extent_interior_start_lblk/expect.1

Source group: `group-001692-110d9dff8796`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_extent_interior_start_lblk/expect.1`
- **Purpose**: Golden output for the **first** `e2fsck` pass on a deliberately corrupted fs image.
- **Important symbols/config**:
  - Error signature: `Interior extent node level 0 of inode 12`
  - Invariant violation: `Logical start 0 ... logical start 2 at next level`
  - Auto-fix path: `Fix? yes` (consistent with default `f_*` test flow using `-yf`)
  - Final status line: `Exit status is 1` (filesystem modified)
- **Dependencies**:
  - Compared by `tests/defaults/f_script` against `OUT1` after `filter.sed`.
  - Produced by running `e2fsck` from `run_e2fsck`-configured toolchain.
- **Integration role**: Validates detection + repair behavior for extent interior-node start logical block mismatch on pass 1.
- **Risks**:
  - Exact-text matching is brittle to upstream wording changes in `e2fsck`.
  - If prompt/repair behavior changes, this file fails even when logic is still correct.
- **Study notes**: Encodes both functional expectation (repair happens) and behavioral expectation (first pass is non-clean and returns status 1).

### `sources/base-system/e2fsprogs/tests/f_extent_interior_start_lblk/expect.2`
- **Purpose**: Golden output for the **second** `e2fsck` pass after repair.
- **Important symbols/config**:
  - No extent error message appears.
  - Final status: `Exit status is 0` (clean, no further changes).
- **Dependencies**:
  - Compared by `tests/defaults/f_script` against `OUT2`.
  - Uses same decompressed image file modified by first pass.
- **Integration role**: Confirms fix idempotence/stability: once repaired, immediate rerun is clean.
- **Risks**:
  - Also sensitive to output format drift.
  - Any non-deterministic extra warning line will break comparison.
- **Study notes**: This is the regression “proof of convergence” half; paired with `expect.1` to enforce two-pass correctness.

### `sources/base-system/e2fsprogs/tests/f_extent_interior_start_lblk/image.gz`
- **Purpose**: Compressed ext filesystem fixture containing the target corruption.
- **Important symbols/config**:
  - Gzip payload `image` (mtime in gzip header indicates 2012-12-21).
  - Compressed size ~603 bytes; original size modulo shown as 102400 bytes by `file`.
- **Dependencies**:
  - Decompressed by default `f_script` (`gunzip < $IMAGE > $TMPFILE`).
  - Consumed by `e2fsck` in two sequential runs.
- **Integration role**: Source-of-truth corrupted input that triggers the specific extent-tree interior-node logical-start inconsistency.
- **Risks**:
  - Binary fixture is opaque in review; corruption intent is not self-describing.
  - Re-generating fixture may alter incidental metadata/output and invalidate expectations.
- **Study notes**: Treat as immutable regression artifact; pair with `expect.1/.2` when evaluating behavior changes.

### `sources/base-system/e2fsprogs/tests/f_extent_interior_start_lblk/name`
- **Purpose**: Human-readable test description shown by test harness.
- **Important symbols/config**:
  - Text: `incorrect starting lblk in an interior node`.
- **Dependencies**:
  - Read by `tests/test_one.in` (`test_description=\`cat $test_dir/name\``).
- **Integration role**: Improves test report clarity; identifies intent in suite output.
- **Risks**:
  - Low technical risk; wording drift can reduce grep/discoverability across related tests.
- **Study notes**: Name aligns directly with the extent-tree invariant checked by `expect.1`; useful anchor when triaging failures.


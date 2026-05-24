# Research: sources/base-system/e2fsprogs/tests/f_toobig_extent_dir/expect.2

Source group: `group-001792-561b7714b172`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_toobig_extent_dir/expect.1`

- **Purpose**: Golden output for the **first** `e2fsck` run on a corrupted test image where a directory extent maps an absurdly large logical block.
- **Important symbols/configuration**:
  - `Inode 12 is too big. Truncate? yes`
  - `Block #4294967281 (90) causes directory to be too big. CLEARED.`
  - `Exit status is 1` (filesystem errors found and fixed)
- **Dependencies**:
  - Shared `run_e2fsck` harness (default for `f_*` tests) executes first pass with `FSCK_OPT=-yf` unless overridden.
  - Output is filtered through `tests/filter.sed` before comparison.
- **Integration role**: Verifies that first-pass repair behavior is exactly what the suite expects: detect oversized inode/extent-dir issue, apply fix, and report modification.
- **Risks**:
  - String-level expectation is brittle to upstream message wording changes.
  - Numeric details (inode/block IDs) tightly couple this file to the exact crafted image contents.
- **Study notes**: This is a “repair happened” baseline; interpret together with `expect.2` as a two-phase idempotence check.

### FILE: `sources/base-system/e2fsprogs/tests/f_toobig_extent_dir/expect.2`

- **Purpose**: Golden output for the **second** `e2fsck` run on the already-repaired image.
- **Important symbols/configuration**:
  - Clean 5-pass scan only.
  - `Exit status is 0` (no further fixes required).
- **Dependencies**:
  - Produced by second invocation in `run_e2fsck` (`SECOND_FSCK_OPT`, default `-yf`).
  - Same output filtering path as first pass.
- **Integration role**: Confirms repair stability/idempotence: once corrected, rerun is clean.
- **Risks**:
  - Any additional warning line introduced by tool/version changes can fail the test despite correct behavior.
- **Study notes**: Pairwise with `expect.1`, this encodes “fix once, then clean.”

### FILE: `sources/base-system/e2fsprogs/tests/f_toobig_extent_dir/image.gz`

- **Purpose**: Compressed ext filesystem fixture containing the targeted corruption scenario.
- **Important symbols/configuration**:
  - Gzip payload expands to ~409600 bytes.
  - Decompressed image identifies as Linux ext2 rev1 data with extents/huge-files flags (from file signature inspection).
- **Dependencies**:
  - `run_e2fsck` gunzips this into `$TMPFILE` before fsck.
- **Integration role**: Source of truth for reproducing the oversized extent-directory condition.
- **Risks**:
  - Binary fixture is opaque in code review; regeneration process is not embedded here.
  - Corruption pattern may become less representative if fsck heuristics evolve.
- **Study notes**: Treat as immutable test vector; when behavior legitimately changes, regenerate fixture/expectations together.

### FILE: `sources/base-system/e2fsprogs/tests/f_toobig_extent_dir/name`

- **Purpose**: Human-readable test description shown by `test_one` output.
- **Important symbols/configuration**: `directory with a very large lblk in extent`.
- **Dependencies**: Read by `test_one.in` into `test_description`.
- **Integration role**: Improves triage/report readability; no runtime logic impact.
- **Risks**: Minimal; only stale wording risk if scenario evolves.
- **Study notes**: Description matches the semantic asserted by `expect.1` (very large logical block in extent tree).


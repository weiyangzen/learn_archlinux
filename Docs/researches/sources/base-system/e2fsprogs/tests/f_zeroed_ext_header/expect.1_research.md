# Research: sources/base-system/e2fsprogs/tests/f_zeroed_ext_header/expect.1

Source group: `group-001824-b0b8fb29e101`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_zeroed_ext_header/expect.1`
- **Purpose:** Golden output for pass 1 of this regression case (first `e2fsck` run on a corrupted image).
- **Important symbols/configuration:** Encodes expected detection/repair flow:
  - `Inode 12 has corrupt extent header. Clear inode? yes`
  - Directory entry `testa` points to deleted/unused inode `12` and is cleared.
  - Inode bitmap/group free-inode counters are corrected.
  - Filesystem is reported as modified.
  - Final line requires `Exit status is 1` (errors found and fixed).
- **Dependencies:** Compared by `tests/run_e2fsck` against generated `${test_name}.1.log` after `filter.sed` normalization.
- **Integration role:** Verifies first-pass repair behavior, prompts/auto-answers (`-y`), and accounting fixes for this corruption pattern.
- **Risks:** Brittle to message wording/order changes in `e2fsck`; even benign diagnostic text changes can fail the test.
- **Study notes:** This fixture specifically asserts extent-header corruption handling plus downstream metadata cleanup, not just inode removal.

## FILE: `sources/base-system/e2fsprogs/tests/f_zeroed_ext_header/expect.2`
- **Purpose:** Golden output for pass 2 (second `e2fsck` run after repairs).
- **Important symbols/configuration:** Requires clean 5-pass check with no repairs and `Exit status is 0`.
- **Dependencies:** Compared by `tests/run_e2fsck` against `${test_name}.2.log` (also filtered).
- **Integration role:** Confirms first-pass fixes were complete and left filesystem consistent.
- **Risks:** Same output-fragility risk as `expect.1` for textual format drift.
- **Study notes:** Together with `expect.1`, enforces the standard two-pass invariant documented in `tests/README`: first run fixes, second run clean.

## FILE: `sources/base-system/e2fsprogs/tests/f_zeroed_ext_header/image.gz`
- **Purpose:** Compressed input filesystem image containing the targeted corruption scenario.
- **Important symbols/configuration:** 
  - Gzip fixture consumed as default `IMAGE=$test_dir/image.gz` by `run_e2fsck`.
  - `gzip -l` shows uncompressed size `1,048,576` bytes.
  - `file` on decompressed image identifies ext2 rev1 filesystem with `extents` and `large files` features.
- **Dependencies:** Requires `gunzip` during test execution; then checked by `$FSCK` (from `test_config`, typically `e2fsck`).
- **Integration role:** Primary test vector that triggers “zeroed extent header” behavior expected by `expect.1/2`.
- **Risks:** Opaque binary fixture; intent is hard to audit without ext tools (`debugfs`/`dumpe2fs`). Any accidental regeneration can silently change semantics.
- **Study notes:** In this environment, ext introspection tools were unavailable, so analysis is limited to harness behavior and metadata-level identification.

## FILE: `sources/base-system/e2fsprogs/tests/f_zeroed_ext_header/name`
- **Purpose:** Human-readable test description: `zap inode with zeroed extent header`.
- **Important symbols/configuration:** Loaded by `tests/test_one.in` into `test_description`.
- **Dependencies:** None runtime-critical beyond shell read; used for reporting.
- **Integration role:** Appears in pass/fail line (`<test_name>: <description>: ok/failed`) and helps identify intent in suite output.
- **Risks:** Minimal; misleading wording could confuse triage but won’t affect verification logic.
- **Study notes:** Confirms the fixture’s semantic focus is deliberate inode damage to an extent header, aligning with `expect.1` inode 12 diagnostics.


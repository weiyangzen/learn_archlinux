# Research: sources/base-system/e2fsprogs/tests/f_zero_inode_size/expect.1

Source group: `group-001821-0be4480bd25c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/f_zero_inode_size/expect.1`
- **Purpose**: Golden output for the **first** `e2fsck` pass on a corrupted filesystem image.
- **Important symbols/configuration reflected**:
  - `ext2fs_open2: The ext2 superblock is corrupt`
  - `e2fsck: Superblock invalid, trying backup blocks...`
  - Full 5-pass fsck flow (Pass 1..5)
  - `FILE SYSTEM WAS MODIFIED`
  - `Exit status is 1` (repair-needed/changed state)
- **Dependencies**:
  - Produced/checked by `tests/run_e2fsck` (via default `tests/defaults/f_script`).
  - Compared using `cmp/diff` in the harness after `filter.sed` normalization.
- **Integration role**: Encodes expected behavior when primary superblock is bad but recovery via backup superblocks succeeds and modifies the image.
- **Risks**:
  - Output-text coupling: wording changes across `e2fsck` versions can break test even if behavior is correct.
  - Exit-code expectations are strict (`1`), so policy changes in fsck return codes would cause false failures.
- **Study notes**: This file establishes the “repair happened” baseline before idempotence check in `expect.2`.

## FILE: `sources/base-system/e2fsprogs/tests/f_zero_inode_size/expect.2`
- **Purpose**: Golden output for the **second** `e2fsck` pass on the same image after first-pass repair.
- **Important symbols/configuration reflected**:
  - Same 5-pass scan appears.
  - No “filesystem modified” line.
  - `Exit status is 0` (clean state after prior fix).
- **Dependencies**:
  - `SECOND_FSCK_OPT` defaults to `-yf` in `run_e2fsck`.
  - Compared by harness as second-pass log (`OUT2` vs `EXP2`).
- **Integration role**: Validates repair idempotence/stability: once fixed, rerun should be clean.
- **Risks**:
  - Same output-format brittleness as `expect.1`.
  - Any change to block/file count formatting could fail comparison.
- **Study notes**: Together with `expect.1`, this is a two-phase regression pattern common in e2fsprogs tests.

## FILE: `sources/base-system/e2fsprogs/tests/f_zero_inode_size/image.gz`
- **Purpose**: Compressed ext filesystem fixture containing the corruption scenario under test (“zero inode size” per test name/descriptor).
- **Important symbols/configuration**:
  - `run_e2fsck` defaults `IMAGE=$test_dir/image.gz` and gunzips it into a temp file before running fsck.
  - Local metadata inspection shows gzip payload named `image`, compressed size `10741`, uncompressed size `10240000` bytes.
- **Dependencies**:
  - Requires `gunzip` in harness path.
  - Requires `e2fsck`/libext2fs tooling during actual test execution.
- **Integration role**: Canonical repro artifact; drives deterministic fsck behavior matched by `expect.1` and `expect.2`.
- **Risks**:
  - Opaque binary fixture is hard to review/change safely without ext tools.
  - Fixture drift (regenerated with different mkfs/fsck versions) can invalidate expected logs.
- **Study notes**: In this environment, direct semantic inspection tools (`e2fsck`, `dumpe2fs`) were unavailable, so analysis is constrained to harness behavior and recorded expectations.

## FILE: `sources/base-system/e2fsprogs/tests/f_zero_inode_size/name`
- **Purpose**: Human-readable test description: `superblock with a zero inode size`.
- **Important symbols/configuration**:
  - Loaded by `tests/test_one.in` as `test_description` when `name` exists.
- **Dependencies**:
  - Used only for reporting (e.g., `test_name: description: ok/failed`), not for pass/fail logic itself.
- **Integration role**: Documentation/diagnostic label in suite output.
- **Risks**:
  - Minimal technical risk; stale wording can mislead if fixture intent changes.
- **Study notes**: Confirms test intent matches the fixture/expectation pattern: corrupted superblock metadata repaired on first fsck pass.


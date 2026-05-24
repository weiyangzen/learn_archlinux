# Research: sources/base-system/e2fsprogs/tests/f_big_sparse/image.gz

Source group: `group-001627-308272d29271`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/e2fsprogs/tests/f_big_sparse/expect.1](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_big_sparse/expect.1)
- **Purpose**: Golden output for the first `e2fsck` pass on this fixture, where corruption is expected and repaired.
- **Important symbols/configuration**:
  - `Inode 12, i_size is 61440, should be 4398050758656. Fix? yes` is the core assertion: first run must detect and fix a bad sparse-file size.
  - `Exit status is 1` encodes “errors found/fixed” behavior for pass 1.
  - Includes `FILE SYSTEM WAS MODIFIED` banner and final file/block counts.
- **Dependencies**:
  - Compared by `cmp/diff` in [`run_e2fsck`](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/run_e2fsck) via default `f` test script [`defaults/f_script`](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/defaults/f_script).
  - Output normalization goes through `filter.sed` (same harness path).
- **Integration role**: Defines expected “repair happened” semantics for `f_big_sparse` during regression runs from `test_one`.
- **Risks**:
  - Brittle to message wording/order changes in `e2fsck`.
  - Large numeric expectation (`4398050758656`) may differ if sparse-size handling changes across versions/build options.
- **Study notes**: This file documents the pre/post-repair transition and is the strongest indicator of intended bug class for this test.

### FILE: [sources/base-system/e2fsprogs/tests/f_big_sparse/expect.2](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_big_sparse/expect.2)
- **Purpose**: Golden output for the second `e2fsck` pass, verifying filesystem is clean after first-run repair.
- **Important symbols/configuration**:
  - No inode-size error line appears.
  - `Exit status is 0` asserts clean result on recheck.
- **Dependencies**:
  - Same harness path as `expect.1` (`test_one` -> `defaults/f_script` -> `run_e2fsck`).
  - Uses same filtered output and `cmp/diff` verification.
- **Integration role**: Confirms idempotence: first pass fixes, second pass stays clean.
- **Risks**:
  - Any extra warning/noise in tool output can fail strict compare.
  - If first pass stops fixing this condition, second-pass expectation becomes invalid.
- **Study notes**: Pair with `expect.1` to reason about two-phase fsck contracts (`status 1` then `status 0`).

### FILE: [sources/base-system/e2fsprogs/tests/f_big_sparse/image.gz](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_big_sparse/image.gz)
- **Purpose**: Compressed filesystem fixture containing the problematic state used by `f_big_sparse`.
- **Important symbols/configuration**:
  - Gzip payload; original uncompressed size is `409600` bytes (`file`/`gzip -l`).
  - Consumed by `run_e2fsck` default `IMAGE=$test_dir/image.gz`, then decompressed into temp file.
- **Dependencies**:
  - Requires `gunzip` in harness.
  - Parsed by `e2fsck` binary (`$FSCK`) with default `-yf` options from harness unless overridden.
- **Integration role**: Source-of-truth input image that triggers the inode sparse-size repair path.
- **Risks**:
  - Binary fixture opacity: hard to review changes semantically in diffs.
  - Recompress/rebuild drift can silently alter triggering behavior.
- **Study notes**: If behavior changes, regenerate fixture and expected logs together (`tests/Makefile.in` `testnew/testend` flow documents that workflow).

### FILE: [sources/base-system/e2fsprogs/tests/f_big_sparse/name](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_big_sparse/name)
- **Purpose**: Human-readable test description string (`big sparse file`).
- **Important symbols/configuration**:
  - Loaded by `test_one` as `test_description` and included in pass/fail console line.
- **Dependencies**:
  - Read by [`test_one.in`](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/test_one.in)-generated runner.
- **Integration role**: Metadata only; no effect on test logic, but improves result readability and triage.
- **Risks**:
  - Minimal; mostly reporting quality if missing/misleading.
- **Study notes**: Keep synced with actual fixture intent so failure reports remain actionable.


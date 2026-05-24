# Research: sources/base-system/e2fsprogs/tests/f_unsorted_EAs/expect.2

Source group: `group-001809-30e5fbbf5e61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/e2fsprogs/tests/f_unsorted_EAs/expect.1](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_unsorted_EAs/expect.1)
- **Purpose**: Golden output for the first `e2fsck` pass of this regression case (`f_*` default flow), where repair/normalization is expected.
- **Important symbols/configuration**:
  - `"Adding dirhash hint to filesystem."` indicates a metadata update during pass 1 run.
  - `"***** FILE SYSTEM WAS MODIFIED *****"` encodes expected mutation on first pass.
  - Final counters: `12/2048 files`, `1294/2048 blocks`.
  - `"Exit status is 0"` is the exact expected post-filter status line.
- **Dependencies**:
  - Compared by `tests/run_e2fsck` via `cmp` against first-run log (`OUT1`).
  - Output is filtered through `tests/filter.sed` before comparison.
- **Integration role**: Defines pass-1 correctness contract for `f_unsorted_EAs`; test fails if any line deviates.
- **Risks**:
  - Highly brittle to `e2fsck` message wording/ordering and accounting changes.
  - Status `0` on pass-1 differs from common “fixed errors => 1” expectation in suite docs, so behavior may vary across versions/build options.
- **Study notes**: Treat this as a strict snapshot test, not semantic-only validation.

### FILE: [sources/base-system/e2fsprogs/tests/f_unsorted_EAs/expect.2](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_unsorted_EAs/expect.2)
- **Purpose**: Golden output for second `e2fsck` pass; verifies filesystem is clean after first pass.
- **Important symbols/configuration**:
  - Contains only standard 5 pass lines + summary + `"Exit status is 0"`.
  - No `"FILE SYSTEM WAS MODIFIED"` line expected.
- **Dependencies**:
  - Compared by `tests/run_e2fsck` as `EXP2` vs second-run log (`OUT2`).
- **Integration role**: Idempotence/cleanliness gate for this case.
- **Risks**:
  - Same output brittleness (text/counter drift across tool versions).
  - If first pass behavior changes, second-pass block usage/counts can cascade and break this file.
- **Study notes**: This file is the “steady-state” assertion after repair.

### FILE: [sources/base-system/e2fsprogs/tests/f_unsorted_EAs/image.gz](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_unsorted_EAs/image.gz)
- **Purpose**: Compressed seed filesystem image containing the unsorted-EA scenario under test.
- **Important symbols/configuration**:
  - Gzip metadata: original name `image`, mtime `2007-04-20 19:44:51`, uncompressed size `8,388,608` bytes (8 MiB).
- **Dependencies**:
  - Default `IMAGE=$test_dir/image.gz` in `tests/run_e2fsck`.
  - Decompressed to temp file, then checked by `$FSCK` (from `test_config`) with `-N test_filesys`.
- **Integration role**: Primary fixture driving both expected outputs.
- **Risks**:
  - Binary fixture is opaque in code review; hard to reason about without filesystem tooling.
  - Re-generating image can change low-level layout/counters and invalidate expectations.
- **Study notes**: For deeper analysis, inspect decompressed image with `debugfs`/`dumpe2fs` to confirm inline EA ordering characteristics.

### FILE: [sources/base-system/e2fsprogs/tests/f_unsorted_EAs/name](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_unsorted_EAs/name)
- **Purpose**: Human-readable test description shown by harness.
- **Important symbols/configuration**:
  - Text: `unsorted EAs in inode should not be deleted`.
- **Dependencies**:
  - Loaded by `tests/test_one.in` and included in pass/fail output line.
- **Integration role**: Documents intended regression guarantee (preservation of unsorted inode EAs).
- **Risks**:
  - Ambiguous scope: does not specify whether behavior is “preserve as-is” vs “preserve value while allowing reorder/rehash”.
- **Study notes**: Use this line as intent anchor when reconciling future expected-output updates.


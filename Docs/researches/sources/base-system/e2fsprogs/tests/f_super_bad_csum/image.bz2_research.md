# Research: sources/base-system/e2fsprogs/tests/f_super_bad_csum/image.bz2

Source group: `group-001791-5c530b8e89cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/e2fsprogs/tests/f_super_bad_csum/expect.1](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_super_bad_csum/expect.1)
- **Purpose**: Golden output for the **first** `fsck` run on a damaged filesystem image (bad superblock checksum with `metadata_csum`).
- **Important signals**: Starts with superblock checksum failure and backup-superblock fallback, then full 5-pass `e2fsck`, then an actual repair prompt/action (`Padding at end of inode bitmap is not set. Fix? yes`), then “FILE SYSTEM WAS MODIFIED”.
- **Integration role**: Acts as strict oracle for recovery behavior on first pass; validates both detection and successful repair path.
- **Dependencies**: Compared via `cmp` in test `script`; implicitly depends on deterministic `e2fsck` messaging format.
- **Risks**: Very output-fragile across `e2fsck` wording/version changes; any text drift can fail test even if behavior is correct.
- **Study notes**: This file encodes the expected “dirty -> repaired” transition.

### [sources/base-system/e2fsprogs/tests/f_super_bad_csum/expect.2](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_super_bad_csum/expect.2)
- **Purpose**: Golden output for the **second** `fsck` run after repair.
- **Important signals**: Normal 5-pass check, no repair messages, no “FILE SYSTEM WAS MODIFIED”.
- **Integration role**: Verifies idempotence/clean-state after first repair.
- **Dependencies**: Same harness comparison mechanism (`cmp`).
- **Risks**: Same brittleness to output format changes; also sensitive to non-deterministic summary counts if fixture changes.
- **Study notes**: Encodes the “post-fix clean” baseline.

### [sources/base-system/e2fsprogs/tests/f_super_bad_csum/image.bz2](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_super_bad_csum/image.bz2)
- **Purpose**: Compressed filesystem fixture used as test input.
- **Important symbols/configuration**: Binary blob; consumed by `bzip2 -d` into `$TMPFILE`.
- **Integration role**: Source artifact that triggers the superblock checksum failure scenario.
- **Dependencies**: Requires `bzip2`; implicitly tied to `e2fsck` feature support for metadata checksums.
- **Risks**: Opaque binary fixture is hard to audit; corruption or regeneration can silently alter expected fsck paths.
- **Study notes**: Treat as immutable test vector unless intentionally rebaselining expected logs.

### [sources/base-system/e2fsprogs/tests/f_super_bad_csum/name](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_super_bad_csum/name)
- **Purpose**: Human-readable test description string.
- **Important signals**: “bad csum in superblock (metadata_csum)” declares exact fault model.
- **Integration role**: Used by harness/reporting for test identification.
- **Dependencies**: Read by surrounding test framework (not shown here).
- **Risks**: Low functional risk; mismatch with actual fixture semantics can confuse triage.
- **Study notes**: Helpful for mapping this case to checksum-feature regression coverage.

### [sources/base-system/e2fsprogs/tests/f_super_bad_csum/script](/home/sansha/Github/learn_archlinux/sources/base-system/e2fsprogs/tests/f_super_bad_csum/script)
- **Purpose**: End-to-end test driver that runs `fsck` twice and compares outputs to `expect.1`/`expect.2`.
- **Important symbols/configuration**:
  - `FSCK_OPT=-fy`: force check and auto-answer yes.
  - `IMAGE=$test_dir/image.bz2`, decompressed to `$TMPFILE`.
  - Captures fsck output with `head -n 1000 | tail -n +2` (drops first line, caps length).
  - Uses `cmp -s` for pass/fail, `diff -u` for diagnostics.
- **Dependencies**: `bash`, `bzip2`, `$FSCK` binary/env from harness, `cmp`, `diff`, `rm`, `touch`, shell vars (`$test_dir`, `$test_name`, `$test_description`, `$TMPFILE`).
- **Integration role**: Validates two-phase behavior: recovery on first run, cleanliness on second run.
- **Risks**:
  - `echo "Exit status is $?"` after a pipeline records pipeline status semantics; without `set -o pipefail`, this may reflect `tail` rather than `$FSCK`.
  - Output normalization (`tail -n +2`) assumes first line is ignorable; harness/output format shifts could mask meaningful changes.
  - Hard cap at 1000 lines can truncate unexpected verbose failures.
- **Study notes**: Good example of regression style focused on exact textual behavior plus second-run idempotence.


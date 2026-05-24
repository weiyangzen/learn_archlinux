# Research: sources/base-system/e2fsprogs/tests/f_selinux/image.gz

Source group: `group-001786-dd351e0e1875`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/tests/f_selinux/expect.1`
- Purpose: Golden output for the first `e2fsck` run of `f_selinux`.
- Important symbols/configuration: Contains only the 5-pass fsck progress lines, filesystem usage summary (`16/16 files`, `21/96 blocks`), and `Exit status is 0`.
- Dependencies: Compared by `run_e2fsck` (`cmp`/`diff`) after filtering runtime output through `tests/filter.sed`.
- Integration role: Used as `EXP1` by default harness flow (`test_one` -> `defaults/f_script` -> `run_e2fsck`) since this test directory has no local `script`.
- Risks: Very strict text match; any fsck wording/format drift can fail test even if behavior is correct.
- Study notes: Since output is already clean/successful, this fixture encodes “no repair needed on first pass” for this image.

### `sources/base-system/e2fsprogs/tests/f_selinux/expect.2`
- Purpose: Golden output for the second `e2fsck` run of `f_selinux`.
- Important symbols/configuration: Text is identical to `expect.1`, including `Exit status is 0`.
- Dependencies: Same harness path as `expect.1`, but loaded as `EXP2` for the second pass (`SECOND_FSCK_OPT`, default `-yf`).
- Integration role: Verifies idempotence/stability across consecutive fsck runs on the same temp image.
- Risks: If first pass performs legitimate fixes in future test image revisions, this file must diverge from `expect.1`; keeping them identical could mask intended two-phase behavior changes.
- Study notes: Identical expectations imply this testcase currently asserts “clean before and after fsck”.

### `sources/base-system/e2fsprogs/tests/f_selinux/image.gz`
- Purpose: Compressed filesystem fixture that embodies the SELinux+EA symlink scenario under test.
- Important symbols/configuration: Gzip member name is `image`; compressed size `715` bytes; uncompressed size `102400` bytes; `file` identifies decompressed payload as `Linux rev 1.0 ext2 filesystem data`.
- Dependencies: Consumed by `run_e2fsck`, which `gunzip`s it into `$TMPFILE` (unless `SKIP_GUNZIP=true`) before invoking `$FSCK`.
- Integration role: Core test input; `expect.1`/`expect.2` validate `e2fsck` behavior against this exact binary image.
- Risks: Binary fixture is opaque in code review, hard to diff/regenerate, and sensitive to toolchain/version behavior; corruption or accidental regen can invalidate expectations.
- Study notes: In this environment, deeper on-disk introspection tools (`dumpe2fs`, `debugfs`, `e2fsck`) were unavailable, so analysis is limited to header-level metadata.

### `sources/base-system/e2fsprogs/tests/f_selinux/name`
- Purpose: Human-readable testcase description shown by the test runner.
- Important symbols/configuration: Exact label is `SELinux generated symlinks with EA data`.
- Dependencies: Read by `test_one` as `test_description` and included in pass/fail output.
- Integration role: Documents intent for this data-only test directory (no local script).
- Risks: Name can overstate coverage; actual assertions here are fsck summary/exit status, not explicit validation of specific SELinux xattr values.
- Study notes: Nearby harness filtering includes `/security.selinux/d` in `filter.sed`, reinforcing that this test likely targets fsck integrity behavior around such metadata rather than direct label-string verification.


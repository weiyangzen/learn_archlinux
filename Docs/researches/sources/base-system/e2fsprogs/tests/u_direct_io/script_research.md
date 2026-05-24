# Research: sources/base-system/e2fsprogs/tests/u_direct_io/script

Source group: `group-001970-2c4f8784d67c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/u_direct_io/expect`

### Purpose
Golden output for the `u_direct_io` test. It defines the exact normalized transcript expected when creating/ext4-checking a filesystem via a loop device with direct I/O paths.

### Important symbols / configuration captured
- `mke2fs` invocation:
  - `-F -b 4096 -o Linux -t ext4`
  - `-O ^metadata_csum,^uninit_bg` (feature toggles for deterministic behavior/compatibility)
  - `-D` (direct I/O path under test)
- `debugfs -D -R stats` output confirms filesystem layout/features and block/inode accounting.
- Two `e2fsck -fn -N test_filesys` runs:
  - once against `$LOOP`
  - once against `$TMPFILE` after loop detach
- Both fsck runs must end with `Exit status is 0` and identical summary counts.

### Dependencies
Implicitly depends on stable formatting from:
- `mke2fs`, `debugfs`, `e2fsck`
- output filtering (`filter.sed`) applied by the script before comparison.

### Integration role
Acts as the baseline for `cmp`/`diff` in the test harness. Any behavioral or output-format change in direct-I/O code paths or ext4 defaults will surface as mismatch here.

### Risks
- Highly sensitive to upstream output text/format changes.
- Numeric/accounting differences may occur if mkfs/fsck behavior changes across versions/kernels.
- If filter rules are incomplete, volatile text can cause false failures.

### Study notes
- Treat this as a contract of observable behavior, not just functional success.
- When updating, verify whether differences are semantic regressions or expected tool-output drift.

---

## FILE: `sources/base-system/e2fsprogs/tests/u_direct_io/script`

### Purpose
Shell test driver validating direct I/O behavior in unix I/O stack by:
1. creating a loop-backed image,
2. building an ext4 filesystem with direct I/O options,
3. reading stats via `debugfs -D`,
4. fsck-checking both loop device and backing file,
5. comparing against `expect`.

### Important symbols / configuration
- `DESCRIPTION="direct I/O in unix_io"`
- `OUT=$test_name.log` (main log artifact)
- Preconditions:
  - must run as root (`id -u`)
  - `losetup` present
  - executable `debugfs` (`$DEBUGFS_EXE`)
- Core commands/flags:
  - `dd ... bs=1M count=128` creates 128MB image (`$TMPFILE`)
  - `losetup --show -f $TMPFILE` allocates loop device
  - `$MKE2FS ... -O ^metadata_csum,^uninit_bg -D $LOOP`
  - `$DEBUGFS -D -R stats $LOOP`
  - `$FSCK -fn -N test_filesys` on loop then on file
- Normalization:
  - `sed -f $cmd_dir/filter.sed` filters volatile output before final log compare.
- Result handling:
  - success: `touch $test_name.ok`
  - failure: append diff to `$test_name.failed`

### Dependencies
- Runtime tools: `dd`, `losetup`, `mke2fs`, `debugfs`, `e2fsck`, `sed`, `cmp`, `diff`.
- Harness-provided vars: `test_name`, `test_dir`, `cmd_dir`, `MKE2FS`, `DEBUGFS`, `DEBUGFS_EXE`, `FSCK`, `DIFF_OPTS`, `TMPFILE`.
- Linux loop device support and root privileges.

### Integration role
This is an executable regression test in e2fsprogs test suite, specifically guarding direct-I/O code paths and ensuring consistency between loop-device and backing-file fsck outcomes.

### Risks
- Environment-sensitive: root/loop-device availability can skip test entirely.
- Kernel/toolchain differences may alter outputs; requires robust `filter.sed`.
- Potential resource leak risk if interrupted before `losetup -d` (no trap-based cleanup).
- `losetup` stderr is captured into `LOOP`; malformed output can trigger skip path.

### Study notes
- If this test flakes, inspect `filter.sed` first for unnormalized volatile fields.
- Compare semantic invariants (exit codes, fsck summaries, core feature set) before updating `expect`.



# Research: sources/base-system/util-linux/tests/ts/minix/debian.bug.773892

Source group: `group-009474-d1d73cdbaab5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/minix/broken-root`
- **Purpose**: Binary Minix test fixture used to exercise `fsck.minix` behavior on a deliberately broken root directory structure.
- **Important symbols/config**: Referenced by `fsck-images` subtests `auto-fix` and `broken-root` via `$TS_SELF/broken-root`.
- **Dependencies**: Consumed by `fsck.minix`; diagnostics captured with `hexdump -C` in `auto-fix`.
- **Integration role**: Regression anchor for exit-code semantics and repair behavior:
  - `broken-root` subtest expects uncorrected errors (`fsck reports uncorrected: 4`).
  - `auto-fix` (`-sav`) expects changed+uncorrected (`...: 7`) and stable byte-level output.
- **Risks**: Opaque binary (`file` reports generic `data`), so accidental modification is hard to detect by review; relies on exact on-disk corruption pattern.
- **Study notes**: File is 5120 bytes; nonzero structure begins around offset `0x400`; expected output explicitly checks root-dir corruption messages (`'.'`/`'..'` ordering and bad block reads).

### FILE: `sources/base-system/util-linux/tests/ts/minix/debian.bug.773892`
- **Purpose**: Reproducer image for Debian bug 773892 in `fsck.minix`.
- **Important symbols/config**: Used only in `fsck-images` subtest `bug.773892` with `fsck.minix -f`.
- **Dependencies**: `fsck.minix` forced check mode.
- **Integration role**: Ensures known broken image is handled as uncorrected (`fsck reports uncorrected: 4`) without interactive flow.
- **Risks**: Fixture is version/format-sensitive; parser behavior changes in `fsck.minix` could alter return code/output and break regression expectation.
- **Study notes**: `file` identifies it as `Minix filesystem, V1, 30 char names, 4096 zones`; contains `.badblocks` entry in image data, hinting bad-block-path coverage.

### FILE: `sources/base-system/util-linux/tests/ts/minix/fsck`
- **Purpose**: Matrix test for `mkfs.minix` + `fsck.minix` across Minix versions and name-length options.
- **Important symbols/config**:
  - `mkfs_and_fsck_minix()` helper.
  - Loop matrix: versions `"" -1 -2 -3` × names `"" -n 14 -n 30 -n 60`.
  - `fsck` invoked as `-lavsf`.
  - Final path normalization: `sed -i "s@${img//\@/\\\@}@image@g"`.
- **Dependencies**: Harness (`functions.sh`), `TS_CMD_MKMINIX`, `TS_CMD_FSCKMINIX`, `ts_image_init`.
- **Integration role**: Validates compatibility and rejects unsupported name-length combinations (expected by `tests/expected/minix/fsck(.err)`).
- **Risks**:
  - Script intentionally includes failing mkfs combinations; expected files must track exact failure messages/exit values.
  - TODO notes known instability for arbitrary badblock files (segfault risk outside current matrix).
- **Study notes**: Expected stderr confirms policy: `-n 60` unsupported for v1/v2/default, while v3 only supports `-n 60` (not 14/30).

### FILE: `sources/base-system/util-linux/tests/ts/minix/fsck-images`
- **Purpose**: Golden-image and fixture-driven `fsck.minix` regression suite, including endian-variant outputs and bug repros.
- **Important symbols/config**:
  - Root-only gate: `ts_skip_nonroot`.
  - Endian handling: `BYTE_ORDER=$($TS_HELPER_SYSINFO byte-order)`, `BE_EXT=.BE`.
  - Determinism control: `export MKFS_MINIX_TEST_SECOND_SINCE_EPOCH='1438460212'`.
  - `check_minix_fs_type()` creates 16 KiB image, runs helper mkfs, fsck, hexdump.
  - Subtests: `v1c14`, `v1c30`, `v2c14`, `v2c30`, `v3c60`, `check-blocks`, `badblocks`, `auto-fix`, `bug.773892`, `broken-root`.
- **Dependencies**: `TS_CMD_FSCKMINIX`, `TS_HELPER_MKFS_MINIX`, `TS_CMD_HEXDUMP`, `TS_HELPER_SYSINFO`, binary fixtures.
- **Integration role**:
  - Byte-for-byte expected outputs under `tests/expected/minix/fsck-images-*` (plus `.BE` variants).
  - Confirms fsck return semantics for corrected/uncorrected states and specific historical bug inputs.
- **Risks**:
  - High brittleness: hexdump-based assertions can fail from benign metadata/timestamp drift (mitigated via fixed epoch var).
  - Big-endian branch exits early after BE-specific subtests; later fixture tests are LE-only coverage.
  - Inline note indicates repeated fsck can still mutate FS (“odd” behavior), signaling non-idempotent repair path.
- **Study notes**: `check-blocks` uses `-l bad -c` and notes `-c` overrides `-l`; `badblocks` checks `.badblocks` directory artifact in expected hexdump.

### FILE: `sources/base-system/util-linux/tests/ts/minix/mkfs`
- **Purpose**: Root/integration test that formatted Minix filesystems can be mounted and unmounted on a real block device.
- **Important symbols/config**:
  - Uses `scsi_debug`: `ts_scsi_debug_init dev_size_mb=10 num_parts=1`, target device `${TS_DEVICE}1`.
  - `mkfs_and_mount_minix()` runs mkfs, `udevadm settle`, `ts_mount "minix"`, `ts_is_mounted`, umount.
  - Subtests: `v1c14`, `v1c30`, `v2c14`, `v2c30`, `v2i65535`, `v3c60`.
- **Dependencies**: Root privileges, kernel `scsi_debug` module, `mkfs.minix`, `mount`, `umount`, test harness mount helpers.
- **Integration role**: Verifies practical kernel/userspace interoperability, not just image syntax.
- **Risks**:
  - Environment-sensitive (module loading, udev timing, mount support).
  - Contains explicit timing workaround (`sleep 1`) for delayed partition appearance.
- **Study notes**: Expected outputs are per-subtest files (`tests/expected/minix/mkfs-*`), mainly asserting successful mkfs/mount/umount flow and mkfs geometry prints.


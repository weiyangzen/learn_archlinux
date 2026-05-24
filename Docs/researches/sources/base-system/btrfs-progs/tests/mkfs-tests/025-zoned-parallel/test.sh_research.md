# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/025-zoned-parallel/test.sh

Source group: `group-001118-0f3356ec6ffc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/025-zoned-parallel/test.sh`

### Purpose
Validates `mkfs.btrfs` behavior on **multiple zoned block devices** created via `null_blk`, with focus on parallel zone reset/initialization paths during filesystem creation and basic post-mkfs usability.

### Important symbols / configuration
- `check_min_kernel_version 5.12`: hard gate for zoned test support.
- `setup_root_helper`, `prepare_test_dev`: test harness setup from `common`.
- `nullb="$TEST_TOP/nullb"`: helper tool/script used to manage `null_blk` devices.
- Device parameters:
  - `size=128` (MiB per device)
  - `zone=4` (MiB zone size)
  - `count=10` (number of devices; comment notes `>10` may fail)
- Arrays:
  - `devices[$i]`: full device paths
  - `names[$i]`: basename for removal
- `mkfs` invocation:
  - `"$TOP/mkfs.btrfs" -d single -m single "${devices[@]}"`
  - Explicit `single` profiles chosen for wider kernel compatibility.
- Smoke I/O and reporting:
  - mount, write `1MiB` zero file, run `btrfs filesystem usage -T`, unmount.
- Cleanup loop removes all created `nullb` devices.

### Dependencies
- Kernel modules/features: `null_blk`, `configfs`; kernel >= 5.12.
- Sufficient memory (comment says at least 2G free for devices).
- Test framework functions from `$TEST_TOP/common` (`run_check`, `run_mayfail`, `_not_run`, `_fail`, mount helpers, etc.).
- Binaries/scripts: `nullb`, `mkfs.btrfs`, `btrfs`, `dd`, `basename`, `tail`, `seq`.

### Integration role in test suite
- Located under `mkfs-tests/025-zoned-parallel`, so it contributes zoned-device coverage specifically for mkfs over a **multi-device set**.
- Exercises end-to-end path:
  1. Provision zoned devices
  2. Create filesystem across all devices
  3. Mount + minimal write + usage query
  4. Teardown devices
- Acts as both feature validation and regression guard for zoned multi-device setup flows.

### Risks / fragility
- Environmental sensitivity: kernel/module availability, memory pressure, root helper setup.
- Scale sensitivity: comment indicates failures when `count` exceeds 10.
- Partial failure cleanup risk: if create loop fails mid-way, already-created devices may persist (though pre-existing devices are listed first for operator awareness).
- Uses backtick command substitution with `seq`; functional but older style.

### Study notes
- Key behavior under test is implied by scenario and naming (“parallel reset of zones”), not by explicit timing/assert logic in script.
- Assertions are mostly command-success based; no deep structural validation of zoned metadata beyond successful mkfs/mount/write/usage.
- Good candidate companion reading: `common` harness and `nullb` helper implementation to understand exact device creation semantics and cleanup guarantees.


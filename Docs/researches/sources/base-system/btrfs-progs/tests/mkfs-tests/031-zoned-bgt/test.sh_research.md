# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/031-zoned-bgt/test.sh

Source group: `group-001124-94a0d38f4fc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/btrfs-progs/tests/mkfs-tests/031-zoned-bgt/test.sh`

### Purpose
Validates that `mkfs.btrfs` can successfully create a filesystem on a **zoned block device** when the `block-group-tree` feature is enabled, and that the resulting filesystem is mountable and usable for basic I/O and usage reporting.

### Important symbols / configuration
- `source "$TEST_TOP/common"`: pulls in shared test harness functions/vars.
- `setup_root_helper`: configures privileged command wrapper (`$SUDO_HELPER`).
- `setup_nullbdevs 1 128 4`: provisions one null block device, 128 MiB total, 4 MiB zone size (comment notes 32 zones).
- `TEST_DEV="${nullb_devs[1]}"`: selects test device from harness-managed array.
- `mkfs.btrfs` invocation:
  - `-m single -d single`: conservative profile choice for compatibility.
  - `-O block-group-tree`: feature under test.
- Post-mkfs checks:
  - mount (`run_check_mount_test_dev`)
  - write 1 MiB via `dd`
  - `btrfs filesystem usage -T` for usage-tree output
  - unmount and cleanup

### Dependencies
- External binaries: `mkfs.btrfs`, `btrfs`, `dd`.
- Kernel/environment support for null block zoned devices.
- Test framework from `common` (functions like `run_check`, mount helpers, nullbdev lifecycle).
- Root or sudo-capable execution path via `$SUDO_HELPER`.

### Integration role
This is a focused regression/feature test in the `mkfs-tests` suite, targeting the interaction between:
1. zoned device formatting path, and  
2. `block-group-tree` filesystem feature enablement.  
It provides a smoke-level end-to-end check (format → mount → write → inspect → unmount).

### Risks / limitations
- Very small functional surface: only a single small write; no stress or edge-case coverage.
- Relies on kernel support variability (explicitly mitigated partly by using `single` profiles).
- Assumes harness-managed device indexing (`nullb_devs[1]`) is stable.
- Does not validate deeper correctness of block-group-tree internals, only operational success.

### Study notes
- Useful as a minimal reproducer for zoned+feature bring-up failures.
- If extending coverage, likely next steps are multi-write patterns, remount cycles, and metadata-focused validation after mkfs.



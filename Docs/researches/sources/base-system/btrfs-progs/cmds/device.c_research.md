# Research: sources/base-system/btrfs-progs/cmds/device.c

## Purpose
Implements `btrfs device` command group: `add`, `remove/delete`, `scan`, `ready`, `stats`, `usage`, and `replace` aliasing.

## Important Symbols / Config
- `cmd_device_add`:
  - options `--nodiscard`, `--force`, `--enqueue`
  - preflight: zoned compatibility + `test_dev_for_mkfs` + `btrfs_prepare_device`
  - ioctl `BTRFS_IOC_ADD_DEV`.
- `_cmd_device_remove`:
  - handles device path, numeric `devid`, special `missing`, and `cancel`
  - prefers `BTRFS_IOC_RM_DEV_V2` (`BTRFS_DEVICE_SPEC_BY_ID`) with fallback `BTRFS_IOC_RM_DEV`
  - multi-remove warning timeout, optional `--force` skip.
- `cmd_device_scan` / `btrfs_forget_devices`: register/unregister devices via `/dev/btrfs-control` and scan helpers.
- `cmd_device_stats`:
  - online mode via `BTRFS_IOC_GET_DEV_STATS`
  - offline mode by opening ctree and reading `BTRFS_DEV_STATS_OBJECTID` items.
- `cmd_device_usage` delegates to chunk/device usage helpers from `filesystem-usage.c`.

## Dependencies
- Device and path helpers: `device-utils`, `device-scan`, `path-utils`, `open-utils`
- Formatting: `string-table`, `format-output`
- Filesystem usage helpers: `cmds/filesystem-usage.h`
- Zoned detection from `kernel-shared/zoned.h` and mkfs preparation helpers.

## Integration Role
Primary device lifecycle and diagnostics layer in CLI; bridges user commands to kernel ioctls and shared accounting code.

## Risks / Edge Cases
- Removing multiple devices is sequential; not atomic.
- `cancel` parsing is strict (must be sole remove target).
- Offline stats have limitations compared to mounted ioctl path.
- Missing device paths can appear; code synthesizes `devid:<id>` display labels.

## Study Notes
- `remove/delete` are intentionally separate command entries (`CMD_ALIAS`) for compatibility.
- `--enqueue` is routed through exclusive-op checks where applicable.

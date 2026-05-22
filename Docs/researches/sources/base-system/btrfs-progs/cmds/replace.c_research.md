# replace.c Research

## Purpose
Implements `btrfs replace` command group for device replacement lifecycle: `start`, `status`, and `cancel`.

## Important Symbols / Config
- Main command handlers: `cmd_replace_start`, `cmd_replace_status`, `cmd_replace_cancel`.
- Replacement controls:
  - source as devid or block device path
  - target validation/sizing, force overwrite option
  - options: `-r`, `-f`, `-B`, `--enqueue`, `-K/--nodiscard`
- SIGINT handling to cancel in-progress replacement (`dev_replace_sigint_handler`).
- Status rendering:
  - `print_replace_status` with progress and error counters
  - helper formatters `time2string`, `progress2string`.

## Dependencies
- `BTRFS_IOC_DEV_REPLACE` ioctls and related structs.
- device/mkfs/open/path helper libs (`device_get_partition_size`, `test_dev_for_mkfs`, `btrfs_prepare_device`, etc.).
- feature flag ioctl (`BTRFS_IOC_GET_FEATURES`) for zoned behavior.

## Integration Role
- High-impact operational command to migrate data off failing/obsolete devices while filesystem remains online.
- Coordinates with exclusive-op checks to avoid conflicting maintenance operations.

## Risks
- Destructive potential on target device if misused with `-f`.
- Background mode (`daemon`) can obscure immediate failure context.
- Kernel/version support differences (eg RAID5/6 replacement support) impact reliability.

## Study Notes
- For incident response, inspect the preflight path in `cmd_replace_start` first (status/exclop checks).
- `status` output logic is robust for scripting when used with `-1` single-shot mode.

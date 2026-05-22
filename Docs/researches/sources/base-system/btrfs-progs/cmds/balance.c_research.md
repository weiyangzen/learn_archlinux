# Research: sources/base-system/btrfs-progs/cmds/balance.c

## Purpose
Implements `btrfs balance` command group (`start/pause/cancel/resume/status`) and the hidden compatibility entry `--full-balance`.
It parses filter expressions, builds `BTRFS_IOC_BALANCE_V2` arguments, applies safety checks/warnings, and invokes balance ioctls.

## Important Symbols / Config
- `parse_one_filter`, `parse_filters`: parse `profiles`, `usage`, `devid`, `drange`, `vrange`, `convert`, `soft`, `limit`, `stripes`.
- `dump_balance_args`, `dump_ioctl_balance_args`: verbose diagnostics of effective filters.
- `do_balance`: common executor with:
  - exclusive-op gate `check_running_fs_exclop(..., BTRFS_EXCLOP_BALANCE, enqueue)`
  - `BTRFS_IOC_BALANCE_V2` and fallback to `BTRFS_IOC_BALANCE` (v1) when no filters.
- `cmd_balance_start`: safety policy for:
  - system-chunk operations requiring `--force`
  - RAID5/6 conversion warning delay
  - conversion with missing devices warning delay
  - full unfiltered balance warning delay
- Optional daemonization path: `--background/--bg` double-fork.

## Dependencies
- Kernel/shared API: `kernel-shared/uapi/btrfs_tree.h`, `kernel-shared/volumes.h`
- Common infra: `open-utils`, `parse-utils`, `messages`, `help`, command framework from `cmds/commands.h`
- Uses helper `get_fs_info` to detect missing devices before risky conversion.

## Integration Role
Provides the user-facing balance lifecycle operations used directly by admins and by compatibility alias from `filesystem.c` (`btrfs filesystem balance`).
Acts as policy layer over low-level balance ioctls.

## Risks / Edge Cases
- Filter duplication is only warned (last one wins), not hard-failed.
- Background mode forks and detaches with minimal runtime feedback.
- `--force` bypasses safety timeouts, increasing operator error risk.
- Fallback to v1 ioctl silently unavailable when filters are present.

## Study Notes
- Filter grammar is compact but strict; good candidate for shared parser tests.
- Safety delays are intentional human-intervention windows; do not remove lightly.
- `drange` requires `devid`; enforced post-parse.

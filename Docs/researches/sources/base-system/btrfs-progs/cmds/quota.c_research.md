# quota.c Research

## Purpose
Implements `btrfs quota` command group: enable, disable, rescan, and status reporting.

## Important Symbols / Config
- `quota_ctl(cmd, path)`: common ioctl wrapper for quota enable/disable.
- `cmd_quota_enable`: supports `--simple` (`BTRFS_QUOTA_CTL_ENABLE_SIMPLE_QUOTA`).
- `cmd_quota_rescan`:
  - ioctls: `BTRFS_IOC_QUOTA_RESCAN`, `_STATUS`, `_WAIT`
  - modes: start/status/wait-only.
- `cmd_quota_status`:
  - reads sysfs `qgroups/*` and `quota_override`
  - includes `--is-enabled` exit-code probe.

## Dependencies
- ioctl UAPI headers (`btrfs.h`, `btrfs_tree.h`)
- fs open helpers (`btrfs_open_dir`)
- sysfs helpers (`sysfs_open_fsid_dir/file`, `sysfs_read_fsid_file_u64`)
- parser helper `parse_qgroupid` for counting qgroup entries.

## Integration Role
- Operational control plane for quota subsystem state, separate from detailed qgroup graph operations in `qgroup.c`.
- Provides low-noise status checks for scripts via `--is-enabled`.

## Risks
- Sysfs availability and naming differences can affect status output.
- Rescan behavior with concurrent operations can produce transient confusing states (`EINPROGRESS` paths).
- Status parsing mutates `de->d_name` underscore to slash in-place during qgroup counting.

## Study Notes
- For support triage: inspect `cmd_quota_rescan` branching and wait interaction first.
- `describe_mode` reveals supported quota accounting modes (`qgroup`, `squota`).

# Research: sources/base-system/btrfs-progs/cmds/filesystem.c

## Purpose
Implements the main `btrfs filesystem` command group (`df`, `du`, `show`, `commit-stats`, `sync`, `defragment`, `balance` alias, `resize`, `label`, `usage`, `mkswapfile`).

## Important Symbols / Config
- `cmd_filesystem_df`: space-info query (`get_df`) with text/JSON output paths.
- `cmd_filesystem_show`: combines mounted scan and blkid/device scan, deduplicates by fsid (`seen_fsid_hash`), handles seed/sprout mapping.
- `cmd_filesystem_defrag`:
  - range controls (`-s/-l/-t/--step`), recursion (`-r`), compression/nocomp options.
  - kernel-version behavior for read-only/open mode.
- `cmd_filesystem_resize`:
  - supports online resize via `BTRFS_IOC_RESIZE`
  - supports `--offline` single-device grow path with direct metadata transaction updates.
- `cmd_filesystem_mkswapfile`:
  - creates NOCOW swapfile, preallocates, writes swap signature + UUID.
- `cmd_filesystem_commit_stats`: reads/parses sysfs `commit_stats`, optional reset.

## Dependencies
- Broad common stack: device/path/open/fsfeatures/sysfs/helpers, format-output, libbtrfsutil.
- Shared command modules via aliases (`balance`) and helper reuse (`filesystem_usage`, `filesystem_du`).

## Integration Role
Top-level orchestration entry for most filesystem-wide operations; anchors many admin workflows.

## Risks / Edge Cases
- Defrag may break reflink sharing and increase space usage (warned in help text).
- Offline resize intentionally limited (no shrink, no multi-device).
- `show` path handling mixes mountpoint/device/uuid modes; correctness depends on canonicalization and scan results.
- Several features are kernel-version dependent and guarded with warnings/fallbacks.

## Study Notes
- This file mixes policy/UI logic with operational ioctls; consider extracting command-specific modules if maintainability becomes an issue.
- `filesystem balance` is hidden compatibility routing to `balance` command implementation.

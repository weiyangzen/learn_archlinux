# Research: sources/base-system/btrfs-progs/btrfs-select-super.c

## Purpose
`btrfs-select-super` restores the primary superblock by copying from a selected mirror superblock (`-s 1` or `-s 2` style selection constrained by `BTRFS_SUPER_MIRROR_MAX`).

## Important symbols/config
- `select_super_usage[]` and `select_super_cmd`: usage/help metadata.
- `main()` flow:
  - parses `-s` via `getopt` and `arg_strtou64(optarg)`.
  - validates mirror index `< BTRFS_SUPER_MIRROR_MAX`.
  - computes source location with `btrfs_sb_offset((int)num)`.
  - enforces exactly one device argument via `check_argc_exact`.
- Mount safety gate:
  - `check_mounted()` rejects active mounts and returns `-EBUSY` path.
- Core restore path:
  - `open_ctree(device, bytenr, 1)` opens filesystem using selected super copy.
  - sets `root->fs_info->super_bytenr = BTRFS_SUPER_INFO_OFFSET` to force write target.
  - `write_all_supers(root->fs_info)` propagates chosen super to standard copies.

## Dependencies
- Btrfs shared internals: `ctree.h`, `volumes.h`, `disk-io.h`.
- Common helpers: `common/open-utils.h`, `common/string-utils.h`, `common/messages.h`, `common/help.h`.
- Command infrastructure: `cmds/commands.h`.

## Integration role
- Recovery utility for damaged/invalid primary superblock when alternate mirrors are still valid.
- Operates as a focused one-shot metadata repair tool, separate from generic `btrfs` subcommand dispatch in `btrfs.c`.

## Risks
- Writes superblock copies; incorrect mirror selection can propagate bad metadata.
- Uses low-level open/write paths and intentionally bypasses normal transaction semantics (comment explains no “real transaction commit” intent).
- Strictly requires unmounted target; bypassing that externally would be unsafe.

## Study notes
- The code prints selected mirror and bytenr after write attempt.
- Error handling is mostly immediate-return/exit; intended as operator-facing admin tool.
- Useful example of manipulating `fs_info->super_bytenr` to redirect super write behavior.

# Folder Research: sources/base-system/btrfs-progs/cmds

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 32
- Recursive files: 32
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/cmds/balance.c`

- Status: `OK`
- Implements `btrfs balance` command group (`start/pause/cancel/resume/status`) and the hidden compatibility entry `--full-balance`.
- It parses filter expressions, builds `BTRFS_IOC_BALANCE_V2` arguments, applies safety checks/warnings, and invokes balance ioctls.

### `sources/base-system/btrfs-progs/cmds/commands.h`

- Status: `OK`
- Defines the command-dispatch framework for btrfs-progs CLI: command metadata, grouping, declaration/definition macros, and shared flags.
- - `enum CMD_*`:

### `sources/base-system/btrfs-progs/cmds/device.c`

- Status: `OK`
- Implements `btrfs device` command group: `add`, `remove/delete`, `scan`, `ready`, `stats`, `usage`, and `replace` aliasing.
- - `cmd_device_add`:

### `sources/base-system/btrfs-progs/cmds/filesystem-du.c`

- Status: `OK`
- Implements `btrfs filesystem du`, estimating total/exclusive/shared bytes per file/dir using FIEMAP and recursive traversal.
- - Interval-tree model of shared extents:

### `sources/base-system/btrfs-progs/cmds/filesystem-usage.c`

- Status: `OK`
- Implements `btrfs filesystem usage` and shared helpers to compute overall/per-profile/per-device space usage from chunk tree + ioctl space info.
- - Data acquisition:

### `sources/base-system/btrfs-progs/cmds/filesystem-usage.h`

- Status: `OK`
- Public header for filesystem/device usage accounting helpers and shared data structures.
- - `struct device_info`:

### `sources/base-system/btrfs-progs/cmds/filesystem.c`

- Status: `OK`
- Implements the main `btrfs filesystem` command group (`df`, `du`, `show`, `commit-stats`, `sync`, `defragment`, `balance` alias, `resize`, `label`, `usage`, `mkswapfile`).
- - `cmd_filesystem_df`: space-info query (`get_df`) with text/JSON output paths.

### `sources/base-system/btrfs-progs/cmds/inspect-dump-super.c`

- Status: `OK`
- Implements `btrfs inspect-internal dump-super` to read and print one or more superblock mirrors from devices/files.
- - `load_and_dump_sb(...)`:

### `sources/base-system/btrfs-progs/cmds/inspect-dump-tree.c`

- Status: `OK`
- Implements `btrfs inspect-internal dump-tree`, a deep tree-structure dump utility with multiple filtering/traversal modes.
- - Traversal helpers:

### `sources/base-system/btrfs-progs/cmds/inspect-tree-stats.c`

- Status: `OK`
- Implements `btrfs inspect-internal tree-stats`, traversing trees to compute node/seek/cluster/read-time and inline-data statistics.
- - Core structures:

### `sources/base-system/btrfs-progs/cmds/inspect.c`

- Status: `OK`
- Implements the main `btrfs inspect-internal` command group (inode/logical/subvol/root resolution, min-dev-size, list-chunks, map-swapfile) and registers dump/stats subcommands.
- - Path/inode resolution:

### `sources/base-system/btrfs-progs/cmds/property.c`

- Status: `OK`
- Implements `btrfs property` command group (`get`, `set`, `list`) and property handlers for `ro`, `label`, and `compression`.
- - Property handlers table: `prop_handlers[]` with object-type mask and callback.

### `sources/base-system/btrfs-progs/cmds/props.h`

- Status: `OK`
- Defines the property subsystem contract used by `property.c`: object type flags, handler signature, and handler metadata table type.
- - `enum prop_object_type` bitmasks:

### `sources/base-system/btrfs-progs/cmds/qgroup.c`

- Status: `OK`
- Implements `btrfs qgroup` subcommands: listing (`show`), relation management (`assign`/`remove`), lifecycle (`create`/`destroy`), limits (`limit`), and stale cleanup (`clear-stale`). It is the main userspace qgroup mo...
- - Core in-memory graph:

### `sources/base-system/btrfs-progs/cmds/qgroup.h`

- Status: `OK`
- Public interface for qgroup query results used by command modules.
- - `struct btrfs_qgroup_info`: generation, referenced/exclusive and compressed variants.

### `sources/base-system/btrfs-progs/cmds/quota.c`

- Status: `OK`
- Implements `btrfs quota` command group: enable, disable, rescan, and status reporting.
- - `quota_ctl(cmd, path)`: common ioctl wrapper for quota enable/disable.

### `sources/base-system/btrfs-progs/cmds/receive-dump.c`

- Status: `OK`
- Defines printer callbacks for send-stream decoding (`--dump` mode in `btrfs receive`). Converts stream operations into a readable one-line-per-op textual trace.
- - Path-safe print core: `__print_dump` + `PATH_CAT_OR_RET`.

### `sources/base-system/btrfs-progs/cmds/receive-dump.h`

- Status: `OK`
- Header for send-stream dump mode context and exported print callback table.
- - `struct btrfs_dump_send_args`:

### `sources/base-system/btrfs-progs/cmds/receive.c`

- Status: `OK`
- Implements `btrfs receive`: applies send streams to a destination mount (or dumps stream metadata), handling subvolume/snapshot creation, inode operations, encoded writes, and final subvolume receive metadata.
- - Runtime context: `struct btrfs_receive` (fds, root/dest paths, current subvol state, decompression streams, flags).

### `sources/base-system/btrfs-progs/cmds/reflink.c`

- Status: `OK`
- Scaffold for `btrfs reflink clone` command and range-spec parsing; intended to perform extent clone operations across source/target files.
- - `struct reflink_range` (from/length/to, `same_file`, list linkage).

### `sources/base-system/btrfs-progs/cmds/replace.c`

- Status: `OK`
- Implements `btrfs replace` command group for device replacement lifecycle: `start`, `status`, and `cancel`.
- - Main command handlers: `cmd_replace_start`, `cmd_replace_status`, `cmd_replace_cancel`.

### `sources/base-system/btrfs-progs/cmds/rescue-chunk-recover.c`

- Status: `OK`
- Implements low-level chunk-tree recovery (`btrfs rescue chunk-recover`) by scanning raw devices, rebuilding metadata records/chunk layout in memory, validating/reordering stripes, and writing rebuilt chunk/sys/block-g...
- - Recovery state container: `struct recover_control` (fs geometry, caches, chunk lists, locking).

### `sources/base-system/btrfs-progs/cmds/rescue-fix-data-checksum.c`

- Status: `OK`
- Implements `btrfs rescue fix-data-checksum`: scans csum tree against all mirrors, reports corrupted logical blocks and affected files, and optionally repairs checksum items using selected mirror data.
- - Corruption tracking:

### `sources/base-system/btrfs-progs/cmds/rescue-super-recover.c`

- Status: `OK`
- Implements superblock rescue (`btrfs rescue super-recover`): scans superblock mirrors across filesystem devices, classifies good/bad copies, and rewrites bad ones from a chosen good source.
- - Recovery context: `struct btrfs_recover_superblock` with good/bad lists and `max_generation`.

### `sources/base-system/btrfs-progs/cmds/rescue.c`

- Status: `OK`
- Top-level dispatcher for `btrfs rescue` command family. Orchestrates multiple specialized repair/cleanup operations with mount-safety checks and option parsing.
- - Subcommands wired:

### `sources/base-system/btrfs-progs/cmds/rescue.h`

- Status: `OK`
- Shared rescue command API declarations and mode enum for data-checksum recovery behavior.
- - `enum btrfs_fix_data_checksum_mode`:

### `sources/base-system/btrfs-progs/cmds/restore.c`

- Status: `OK`
- Implements `btrfs restore`, an offline recovery command that traverses Btrfs trees directly and copies files/directories/symlinks/xattrs/metadata from a damaged, unmounted filesystem to a target path.
- - Command entry: `cmd_restore(...)`, registered via `DEFINE_SIMPLE_COMMAND(restore, "restore")`.

### `sources/base-system/btrfs-progs/cmds/scrub.c`

- Status: `OK`
- Implements the `btrfs scrub` command group (`start`, `cancel`, `resume`, `status`, `limit`) for checksum verification/repair orchestration, progress reporting, persistent state recording, and per-device throughput lim...
- - Group registration: `DEFINE_GROUP_COMMAND_TOKEN(scrub)` with subcommands:

### `sources/base-system/btrfs-progs/cmds/send.c`

- Status: `OK`
- Implements `btrfs send`, generating send streams for one or more read-only subvolumes, with support for incremental parents, clone sources, protocol versioning, and compressed-data streams.
- - Command entry: `cmd_send(...)`, registered by `DEFINE_SIMPLE_COMMAND(send, "send")`.

### `sources/base-system/btrfs-progs/cmds/subvolume-list.c`

- Status: `OK`
- Implements `btrfs subvolume list`, including subvolume discovery via tree-search ioctls, filtering, sorting, path resolution, and output rendering in default/table/json styles.
- - Command entry: `cmd_subvolume_list(...)` (`DEFINE_SIMPLE_COMMAND` or JSON-capable variant under `EXPERIMENTAL`).

### `sources/base-system/btrfs-progs/cmds/subvolume.c`

- Status: `OK`
- Primary implementation of the `btrfs subvolume` command group: create, delete, snapshot, get-default, set-default, find-new, show, and sync; also exports shared output row schema for subvolume-related JSON formatting.
- - Shared schema: `btrfs_subvolume_rowspec[]` (used by list/show/get-default JSON output).

### `sources/base-system/btrfs-progs/cmds/subvolume.h`

- Status: `OK`
- Minimal header that exposes the subvolume output schema symbol to other command implementations.
- - Forward declaration: `struct rowspec;`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.

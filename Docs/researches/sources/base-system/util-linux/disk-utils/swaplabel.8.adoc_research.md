# Research: sources/base-system/util-linux/disk-utils/swaplabel.8.adoc

Source group: `group-009236-77eaddc2103b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/disk-utils/sfdisk.8.adoc`
- **Purpose**: Man page defining `sfdisk` behavior as a script-first partitioning tool for block devices (MBR/GPT/SUN/SGI), with interactive mode when stdin is a TTY.
- **Important interface/config**: Documents command families (`--dump`, `--list`, `--verify`, `--delete`, `--part-*`, `--relocate`, `--discard-free`, etc.), write-safety toggles (`--no-act`, `--no-reread`, `--no-tell-kernel`, `--lock`, `--backup`), and signature wiping (`--wipe`, `--wipe-partitions`).
- **Input model**: Two script formats (unnamed fields and named fields) plus headers (`label`, `label-id`, `first-lba`, `last-lba`, `grain`, `sector-size`, etc.). Strong emphasis on alignment semantics and unit interpretation.
- **Dependencies/integration hints**: References behavior tied to `libfdisk` features, kernel ioctls (`BLKRRPART`), and related tools (`fdisk`, `wipefs`, `blockdev`, `dd`).
- **Risk surface**: Explicitly warns about destructive operations (`--discard-free`, `--move-data`) and UUID duplication risk when restoring dumps to multiple disks.
- **Study notes**: Good canonical spec for expected CLI UX and edge-case semantics; especially useful when checking whether `sfdisk.c` command handling matches docs.

### `sources/base-system/util-linux/disk-utils/sfdisk.c`
- **Purpose**: Main `sfdisk` CLI implementation; parses options, dispatches actions, manages interactive/script partition editing, and applies changes via `libfdisk`.
- **Core symbols/structures**:
  - `enum ACT_*`: central command routing (`ACT_FDISK`, `ACT_DUMP`, `ACT_PARTTYPE`, etc.).
  - `struct sfdisk`: runtime state (mode flags, selected action, label/lock/wipe settings, backup/move-data options, context pointers).
  - `command_*` handlers: each major CLI command is isolated into a function.
- **Key implementation paths**:
  - `command_fdisk()` is the main script/interactive engine (parsing lines, applying headers, adding/modifying partitions, final write prompt/flow).
  - `write_changes()` writes disklabel, optionally moves partition data, and optionally rereads partition table in kernel.
  - `move_partition_data()` performs block copy for relocated partitions, handles overlap direction, progress reporting, optional fsync, and optional typescript logging.
  - Backup path via `backup_partition_table()` and per-sector dumps (`backup_sectors()`).
- **Dependencies**:
  - util-linux internals (`libfdisk`, `fdisk-list`, `blkdev`, `smartcols`, color/debug/TTY helpers).
  - System/kernel interfaces (`open/lseek/read/write`, `ioctl(BLKDISCARD)`, locking, `fsync`, `posix_fadvise`).
- **Integration role**: Thin orchestration layer over `libfdisk` policy/mechanics; this file owns CLI compatibility, prompts, safety checks, and command UX.
- **Risks/attention points**:
  - Destructive commands are intentionally allowed; correctness depends on user flags (`--force`, `--no-reread`, `--no-tell-kernel`, wipe modes).
  - `--move-data` is explicitly non-atomic and can continue after I/O errors; logs help recovery but do not guarantee rollback.
  - Direct device operations without full transactional semantics mean interruption/power-loss risk during writes/moves.
- **Study notes**: Best read in three passes: option parsing in `main()`, action dispatch, then `command_fdisk()` loop and `move_partition_data()` for high-risk behavior.

### `sources/base-system/util-linux/disk-utils/swaplabel.8.adoc`
- **Purpose**: Man page for reading/changing swap area label and UUID on a swap partition or swap file.
- **Important interface/config**: `-L/--label` (max 16 chars, truncates with warning), `-U/--uuid` (expects standard UUID format), and read-only display behavior when neither is provided.
- **Integration hints**: Positions `swaplabel` as post-`mkswap` metadata editor and states it can operate on actively used swap.
- **Risk surface**: Metadata overwrite on raw swap header fields; documentation is concise and assumes valid target swap area.
- **Study notes**: Use as behavioral contract when validating truncation, UUID parsing, and option semantics in `swaplabel.c`.

### `sources/base-system/util-linux/disk-utils/swaplabel.c`
- **Purpose**: Implements `swaplabel` by probing swap metadata and optionally writing new UUID/label directly into swap header offsets.
- **Important symbols/configuration**:
  - `SWAP_UUID_OFFSET` / `SWAP_LABEL_OFFSET`: computed with `offsetof(struct swap_header_v1_2, ...)`.
  - `print_info()`: reads `LABEL` and `UUID` via blkid probe values.
  - `change_info()`: raw `O_RDWR` update path for UUID (if libuuid available) and label.
- **Dependencies**:
  - `swapprober.h` (`get_swap_prober`) to validate/probe swap.
  - `swapheader.h` for on-disk header layout constants/struct.
  - `blkid` probe API and optional `libuuid` (`uuid_parse`).
  - util-linux helpers (`write_all`, `xstrncpy`, NLS/error wrappers).
- **Integration role**: Small focused metadata tool in util-linux disk-utils; complements `mkswap`/`swapon` workflows.
- **Risks/attention points**:
  - Direct header writes are non-transactional; failures can leave partial metadata updates.
  - Label truncation is intentional; callers must not assume longer labels persist.
  - Builds without `HAVE_LIBUUID` ignore `-U` with warning, changing runtime capability by build config.
- **Study notes**: Straightforward utility; most critical understanding is fixed-offset writes and dependency on swap header version/layout assumptions in included headers.


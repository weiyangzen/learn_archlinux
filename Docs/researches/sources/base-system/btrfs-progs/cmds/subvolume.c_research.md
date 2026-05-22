# Research: `sources/base-system/btrfs-progs/cmds/subvolume.c`

## Purpose
Primary implementation of the `btrfs subvolume` command group: create, delete, snapshot, get-default, set-default, find-new, show, and sync; also exports shared output row schema for subvolume-related JSON formatting.

## Important symbols and control surface
- Shared schema: `btrfs_subvolume_rowspec[]` (used by list/show/get-default JSON output).
- Group registration: `DEFINE_GROUP_COMMAND_TOKEN(subvolume)` with subcommands:
  - `cmd_subvolume_create`
  - `cmd_subvolume_delete`
  - `cmd_subvolume_snapshot`
  - `cmd_subvolume_get_default`
  - `cmd_subvolume_set_default`
  - `cmd_subvolume_find_new`
  - `cmd_subvolume_show`
  - `cmd_subvolume_sync`
- Notable helpers:
  - Creation/snapshot qgroup inheritance: `qgroup_inherit_add_group`, `create_one_subvolume`.
  - Delete commit behavior: `wait_for_commit`, fsid tracking (`seen_fsid`) for `--commit-after` across filesystems.
  - Deleted-subvolume wait loop: `wait_for_subvolume_cleaning` and `subvolume sync` flow.
  - Find-new internals: `find_root_gen`, `ino_resolve`, `btrfs_list_find_updated_files` using tree-search ioctl over extent items.
  - Show formatting: `print_subvolume_show_text/json` plus quota sections.

## Dependencies
- `libbtrfsutil` for high-level subvolume operations and iterators.
- Low-level kernel ioctls/tree-search for `find-new` and some path/id resolution logic.
- Shared command infra, path helpers, qgroup query helpers, formatting/units modules.

## Integration role
Serves as the central mutating/inspection interface for subvolume lifecycle management. `subvolume-list.c` specializes listing logic, while this file owns most creation/deletion/default/snapshot/sync operations and rich detail display.

## Risks and edge cases
- Delete path has complex modes (`--subvolid`, recursive, commit-after/each, dry-run, default-subvolume guard); regression risk is high without matrix tests.
- `--subvolid` delete intentionally handles "not found path but orphan cleanup possible"; subtle kernel-version behavior can alter expected UX.
- `find-new` relies on raw tree-search semantics and path reconstruction caches; fragile against on-disk format assumptions.
- `show` warns on RW subvolume with `received_uuid`, reflecting send/receive correctness constraints that operators may ignore.

## Study notes
- Read delete flow (`cmd_subvolume_delete`) carefully first; it has the richest control logic and operational safety checks.
- Compare high-level libbtrfsutil calls (create/snapshot/default/sync) vs low-level ioctl-based `find-new` to see architectural split.
- Track JSON/text bifurcation in show/get-default for downstream tooling compatibility.

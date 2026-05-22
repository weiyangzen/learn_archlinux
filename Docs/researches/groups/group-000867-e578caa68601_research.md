# Group Research Trace: `group-000867-e578caa68601`

## Scope summary
This group covers six `btrfs-progs` command sources under `cmds/` focused on offline restore, scrub orchestration, send-stream generation, and subvolume management/listing internals.

## Cross-file integration highlights
- `subvolume.c` defines `btrfs_subvolume_rowspec`, consumed by `subvolume-list.c` for aligned JSON/format output.
- `subvolume-list.c` and portions of `subvolume.c` share low-level tree-search/ioctl patterns for root/path reconstruction.
- `restore.c`, `scrub.c`, and `send.c` each implement operationally critical long-running flows with distinct kernel ioctl interfaces and safety checks.

## Per-file research docs written
- `Docs/researches/sources/base-system/btrfs-progs/cmds/restore.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/scrub.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/send.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/subvolume-list.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/subvolume.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/subvolume.h_research.md`

## Notes
All manifest files were readable text sources; no binary/unreadable metadata-only fallback report was required.

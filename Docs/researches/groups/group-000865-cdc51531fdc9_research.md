# Group Research Trace: group-000865-cdc51531fdc9

## Scope Summary
Processed 13 manifest files under `sources/base-system/btrfs-progs/cmds/` focused on command-dispatch, filesystem/device management, balance control, property handling, and inspect-internal diagnostics.

## Cross-File Observations
- `commands.h` is the command framework contract; all command files follow `DEFINE_*` registration macros.
- `filesystem-usage.c` + `filesystem-usage.h` provide shared accounting helpers reused by `filesystem.c` and `device.c`.
- `inspect.c` is the inspect-internal entrypoint and composes dedicated dump/stats implementations from sibling files.
- Several commands gate operations with exclusive-op checks and provide `--enqueue` to avoid immediate failure.
- Safety behavior is implemented in userland (timeouts/warnings) for risky operations (balance conversion, multi-device remove, defrag caveats).

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/cmds/balance.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/commands.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/device.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/filesystem-du.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/filesystem-usage.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/filesystem-usage.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/filesystem.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/inspect-dump-super.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/inspect-dump-tree.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/inspect-tree-stats.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/inspect.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/property.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/cmds/props.h_research.md`

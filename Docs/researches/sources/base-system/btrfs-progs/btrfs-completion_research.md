# Research: sources/base-system/btrfs-progs/btrfs-completion

## Purpose
Bash completion script for `btrfs` command groups and selected subcommand argument patterns.

## Important Symbols/Config
- Entry function `_btrfs` plus helper `_btrfs_mnts` (mountpoint discovery via `mount -t btrfs | awk '{print $3}'`).
- Enumerates first-level commands (`subvolume`, `filesystem`, `balance`, `device`, etc.) and second-level subcommands.
- Context-sensitive completions for paths, mountpoints, and specific options (`receive -f`, `replace status/cancel`, etc.).

## Dependencies
- Requires bash completion framework (`_init_completion`, `_filedir`, `compgen`).

## Integration Role
Improves CLI ergonomics and discoverability for complex command surface.

## Risks
- Command set can drift from actual binary behavior if not updated alongside new/deprecated subcommands.

## Study Notes
Completion coverage is curated, not exhaustive; default fallback is directory completion.

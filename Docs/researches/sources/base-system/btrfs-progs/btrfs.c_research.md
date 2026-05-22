# Research: sources/base-system/btrfs-progs/btrfs.c

## Purpose
Primary CLI entrypoint for `btrfs-progs`. It parses global options, resolves command groups/subcommands (with abbreviation support), enforces command capability flags (format/dry-run), and dispatches execution.

## Important symbols/config
- Help/usage text:
  - `btrfs_cmd_group_usage[]` documents global options and top-level invocation shape.
  - `btrfs_cmd_group_info` provides help examples and option-placement rules.
- Command token parsing:
  - `skip_prefix()`, `parse_one_token()`, `parse_command_token()` implement exact/abbrev matching and ambiguity detection.
  - Ambiguous/unknown tokens route to `help_ambiguous_token` / `help_unknown_token`.
- Dispatch helpers:
  - `handle_command_group()` recurses into subgroup command trees.
  - `handle_help_options_next_level()` supports `--help` at each command level.
- Command flag validation:
  - `check_command_flags()` ensures selected command supports chosen output format and dry-run mode.
- Built-in commands:
  - `cmd_help`, `cmd_version` via `DEFINE_SIMPLE_COMMAND` macros.
- Global option handling:
  - `handle_global_options()` parses `--format`, `-v/-q`, `--log`, `--param`, `--dry-run`, `--help`, `--version`, `--full` before subcommand token.
  - `handle_special_globals()` executes immediate global actions.
- Static command registry:
  - `btrfs_cmd_group` contains ordered top-level command structures (`balance`, `check`, `device`, ... `subvolume`, plus help/version).
- `main()` compatibility modes:
  - Alias behavior for `btrfsck` -> `check`.
  - Optional busybox-style entrypoints (`mkfs.btrfs`, `btrfs-image`, `btrfs-convert`, `btrfstune`, `btrfs-find-root`) when `ENABLE_BOX` is enabled.
  - Runtime CPU/hash acceleration initialization via `cpu_detect_flags()` and `hash_init_accel()` before command execution.

## Dependencies
- Command framework: `cmds/commands.h`, command structs/macros, `cmd_execute`.
- Config/state: `common/utils.h` and global `bconf` mechanisms (`btrfs_config_init`, verbosity, dry-run, params).
- Output formatting subsystem: `output_formats`, `CMD_FORMAT_*` flags.
- Messaging/help: `common/messages.h`, `common/help.h`.
- Hardware acceleration support: `common/cpu-utils.h`, `crypto/hash.h`.

## Integration role
- Central orchestrator tying together all `btrfs` subcommands.
- Provides UX consistency: global flags, help/version semantics, abbreviation behavior, and command capability enforcement.
- Ensures cleanup (`btrfs_close_all_devices`) after command execution.

## Risks
- Abbreviation parsing is convenient but can create user ambiguity as command set grows.
- Global option placement is strict (must follow `btrfs` token); misuse can produce surprising errors for users.
- Capability checks depend on accurate command flag metadata; stale flags could expose unsupported combinations.

## Study notes
- `getopt_long` string is `"+vq"`, so parsing stops at first non-option token.
- `--format` validation is centralized and fails fast with allowed-value list.
- `--help --full` behavior is explicitly special-cased at top level.

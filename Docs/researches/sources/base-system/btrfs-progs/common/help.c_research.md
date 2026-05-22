# Research: sources/base-system/btrfs-progs/common/help.c

- Purpose: CLI usage/help rendering, argument-count validation, and generic no-option argument cleaning.
- Important symbols/config: `usage*` family, `clean_args_no_options[_relaxed]`, `usage_unknown_option`, `help_unknown_token`, `help_ambiguous_token`, `output_formats` table, `argv0_buf` mutators.
- Dependencies: `getopt_long`, command metadata (`cmd_struct`, `cmd_group`), string utility helpers.
- Integration role: Shared front-end UX layer for all btrfs subcommands and nested command groups.
- Risks: Help text parser relies on marker conventions (`HELPINFO_OPTION`, etc.); malformed usage strings can degrade formatting.
- Study notes: Supports `--full` expanded help and auto-insertion of available output formats based on command flags.

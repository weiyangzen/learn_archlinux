# Research: sources/base-system/btrfs-progs/cmds/commands.h

## Purpose
Defines the command-dispatch framework for btrfs-progs CLI: command metadata, grouping, declaration/definition macros, and shared flags.

## Important Symbols / Config
- `enum CMD_*`:
  - `CMD_HIDDEN`, `CMD_ALIAS`
  - output flags `CMD_FORMAT_TEXT`, `CMD_FORMAT_JSON`
  - `CMD_DRY_RUN`
- `struct cmd_struct`:
  - `token`, callback `fn`, usage array `usagestr`, subgroup pointer `next`, `flags`.
- `struct cmd_group`:
  - group usage/info and `commands[]` table.
- Macros:
  - `DEFINE_COMMAND`, `DEFINE_SIMPLE_COMMAND`, `DEFINE_COMMAND_WITH_FLAGS`
  - `DEFINE_GROUP_COMMAND`, `DEFINE_GROUP_COMMAND_TOKEN`
- `cmd_execute`, `handle_command_group` interface.
- Declares top-level command structs (`filesystem`, `device`, `balance`, `inspect`, etc.).

## Dependencies
- Header-only interface; consumed by all command implementation units.

## Integration Role
Core ABI between command implementations and the central dispatcher; standardizes help output, output-format capability, and group routing.

## Risks / Edge Cases
- `DEFINE_COMMAND` always includes `CMD_FORMAT_TEXT`; JSON-capable commands must explicitly add `CMD_FORMAT_JSON`.
- Mis-ordered/malformed `usagestr` arrays degrade help output quality.
- Alias commands rely on command-table ordering semantics noted by `CMD_ALIAS` comment.

## Study Notes
- This file is effectively the command registry contract.
- Useful when adding new subcommands: mirror existing `DEFINE_*` patterns exactly.

# Research: sources/base-system/bash/error.c

## Purpose
Central error/reporting implementation for Bash: user-facing errors, parser errors, fatal paths, internal diagnostics, and command-type internal failures.

## Important Symbols / Functions
- Name/context helpers: `get_name_for_error`, internal `error_prolog`.
- Public reporters:
  - `file_error`, `report_error`, `parser_error`, `fatal_error`, `sys_error`
  - `internal_error`, `internal_warning`, `internal_inform`, `internal_debug`
  - `programming_error` (prints context, aborts)
- Command error mapping:
  - `command_error` and `command_errstr` with `cmd_error_table` (`CMDERR_*`).
- Specific helpers: `err_badarraysub` (if `ARRAY_VARS`), `err_unboundvar`, `err_readonly`, `err_invalidid`.
- Global behavior flags/state interaction:
  - `gnu_error_format`, `exit_immediately_on_error`, `interactive_shell`, `last_command_exit_value`.

## Dependencies
- Runtime globals/functions from shell core (`shell.h`, `execute_cmd.h`, `flags.h`, `input.h`).
- Optional modules: history (`last_history_line`) and job control terminal handoff.
- Localization via `bashintl.h` (`_()` and `N_()` markers).

## Integration Role
All major parser/expansion/execution components funnel error output through this file, making it a behavioral choke point for formatting, exit semantics, and diagnostics.

## Risks
- `report_error` and `parser_error` may trigger immediate shell exit under `set -e`-related state; misuse can change control flow drastically.
- Error prefix selection depends on script/interactive context and `BASH_SOURCE`; subtle context bugs can mislabel source lines.
- `programming_error` aborts process; should be reserved for invariant violations only.

## Study Notes
- When debugging surprising exits, inspect callers that route through `report_error`/`parser_error` under `exit_immediately_on_error`.
- Use `gnu_error_format` state to explain differences in line-prefix formatting.

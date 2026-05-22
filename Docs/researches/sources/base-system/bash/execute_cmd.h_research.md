# Research: sources/base-system/bash/execute_cmd.h

## Purpose
`execute_cmd.h` is the public interface for `execute_cmd.c`. It exports core execution globals, subsystem hooks (coprocess, async helpers), and function prototypes used across Bash runtime modules.

## Important Symbols and Config
- Structures:
  - `struct execstate` (`pid`, `subshell_env`) placeholder for execution-state expansion.
  - `struct func_array_state` (under `ARRAY_VARS`) for restoring `FUNCNAME`/`BASH_SOURCE`/`BASH_LINENO` stacks.
- Exported global state:
  - return/exit state: `return_catch_flag`, `return_catch_value`, `last_command_exit_value`, `last_command_exit_signal`
  - behavior toggles: `builtin_ignoring_errexit`, `executing_builtin`, `executing_command_builtin`, `interrupt_execution`, `retain_fifos`, `comsub_ignore_return`
  - nesting counters: `subshell_level`, `funcnest/evalnest/sourcenest` and maxes
  - diagnostics context: `line_number_for_err_trap`, `the_printed_command_except_trap`, `currently_executing_command`, `this_command_name`, `this_shell_function`
- Exported APIs:
  - execution flow: `execute_command`, `execute_command_internal`, `execute_shell_function`, `shell_execve`
  - fd bitmap helpers: `new_fd_bitmap`, `dispose_fd_bitmap`, `close_fd_bitmap`
  - redirection cleanup APIs and async/stdin helpers
  - coprocess API surface (`coproc_*`), guarded partially by `_POSIXWAIT_H_`.

## Dependencies
- Includes `stdc.h`; assumes major AST and runtime types (`COMMAND`, `WORD_LIST`, `SHELL_VAR`, `WAIT`, `struct coproc`, `struct fd_bitmap`) are available via broader include order.
- Compile-time variability via `ARRAY_VARS`, `PROCESS_SUBSTITUTION`, `_POSIXWAIT_H_`.

## Integration Role
- Serves as shared contract between execution core and parser/eval/builtins/trap/job-control layers.
- Defines which execution globals are intentionally cross-module mutable/observable.

## Risks and Sharp Edges
- Large mutable global surface increases hidden coupling and sequencing requirements.
- Conditional prototypes by macro can create ABI/visibility mismatches if include order or feature flags diverge.
- `volatile` usage on `last_command_exit_value` indicates signal/async sensitivity; dependent code must preserve assumptions.

## Study Notes
- Keep this header and `execute_cmd.c` synchronized: exported symbol drift is a common source of integration failures.
- When adding new execution state, prefer explicit structure growth (`execstate`) over additional ad-hoc globals.

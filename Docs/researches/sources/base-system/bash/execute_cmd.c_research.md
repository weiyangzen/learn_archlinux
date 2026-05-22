# Research: sources/base-system/bash/execute_cmd.c

## Purpose
`execute_cmd.c` is Bash's core command execution engine. It dispatches parsed `COMMAND` nodes, handles redirections, pipelines, subshells, builtins/functions/external commands, timing (`time`), job-control-sensitive async behavior, coprocess support, and script fallback logic when `execve` reports `ENOEXEC`.

## Important Symbols and Config
- Core entrypoints:
  - `execute_command(COMMAND *)`
  - `execute_command_internal(COMMAND *, int async, int pipe_in, int pipe_out, struct fd_bitmap *)`
- Major execution paths:
  - `execute_simple_command`, `execute_connection`, `execute_pipeline`
  - Compound handlers: `execute_for_command`, `execute_case_command`, `execute_if_command`, `execute_while_or_until`, `execute_select_command`, `execute_arith_command`, `execute_cond_command`
  - Function/builtin layers: `execute_builtin`, `execute_function`, `execute_builtin_or_function`, `execute_subshell_builtin_or_function`
  - External execution: `execute_disk_command`, `shell_execve`, helper `getinterp`
- Global execution state exposed via header:
  - `last_command_exit_value`, `last_command_exit_signal`
  - `this_command_name`, `currently_executing_command`, `the_printed_command_except_trap`
  - nesting/flow knobs: `subshell_level`, `funcnest/evalnest/sourcenest`, `stdin_redir`, `interrupt_execution`, `retain_fifos`
- Redirection/unwind state:
  - `redirection_undo_list`, `exec_redirection_undo_list`
  - cleanup helpers: `cleanup_redirects`, `undo_partial_redirects`, `dispose_exec_redirects`
- Optional feature blocks controlled by compile-time macros:
  - `JOB_CONTROL`, `PROCESS_SUBSTITUTION`, `COPROCESS_SUPPORT`
  - `COMMAND_TIMING`, `COND_COMMAND`, `DPAREN_ARITHMETIC`, `ARITH_FOR_COMMAND`, `SELECT_COMMAND`, `ARRAY_VARS`

## Dependencies
- Internal modules: parser/AST (`shell.h`, `parser.h`), jobs (`jobs.h`), redirection (`redir.h`), traps/signals (`trap.h`), variable/array/function layers, builtin registry, command lookup/hash (`findcmd.h`, `hashcmd.h`), pattern matching, expansion.
- OS/syscalls: `fork`, `execve`, `pipe`, `dup2`, `open`, `close`, `wait`-related behavior, signal APIs, resource/time syscalls for timing.
- Shared helpers from `externs.h` and Bash lib/sh wrappers (`itos`, `fmtumax`, `strvec_*`, `fpurge`, etc.).

## Integration Role
- This file is the runtime pivot from parse tree to process behavior.
- It enforces shell semantics across contexts:
  - interactive vs non-interactive
  - parent shell vs forked subshell
  - POSIX mode edge behavior (`special builtins`, `set -e`/`ERR` trap handling)
  - command substitution and temporary environment scope
- It synchronizes debugger/xtrace state (`the_printed_command_except_trap`, `run_debug_trap`) with execution and line-number tracking (`SET_LINE_NUMBER`, `ADJUST_LINE_NUMBER`).

## Risks and Sharp Edges
- High global-state coupling: many globals (`line_number`, trap states, shell options, temporary env, function context) require strict save/restore discipline.
- Control-flow complexity from `setjmp/longjmp`-based error/return propagation; missing unwind coverage can leak state or descriptors.
- Subtle async/pipeline logic (`lastpipe`, job control freezes, close-on-exec bitmap bookkeeping) is regression-prone.
- `set -e`, `CMD_IGNORE_RETURN`, invert-return, and `ERR` trap interactions are nuanced and spread across multiple branches.
- Coprocess lifecycle relies on signal-context-safe state changes and deferred reap/dispose behavior; easy to break with lock/state ordering errors.

## Study Notes
- Best reading order for behavior tracing:
  1. `execute_command_internal` dispatch switch
  2. `execute_simple_command` + builtin/function/external split
  3. `execute_pipeline` and `execute_connection`
  4. `execute_in_subshell` and async signal setup
  5. `shell_execve` fallback path (`ENOEXEC`, shebang parsing, binary/script handling)
- For bug-hunting, focus first on unwind frames and flag propagation (`CMD_*` bits), then on transitions between parent/child contexts.

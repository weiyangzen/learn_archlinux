# Research: sources/gaming/wine/programs/cmd/wcmdmain.c

Source group: `group-020343-71f883189fd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/programs/cmd/wcmdmain.c`

- **Purpose**: Core implementation of Wine’s `cmd.exe`-compatible shell loop: input reading, line parsing, expansion (`%...%`, `!...!`, `%0..%9`, `%*`, FOR vars), AST construction, command dispatch (builtin vs external), redirection/pipes, control flow (`IF`, `FOR`, blocks), prompt/output behavior, and process startup options (`/c`, `/k`, `/q`, `/v`, `/u`, `/a`, `/t`).
- **Major subsystems**: 
  - Interactive input and tab-completion via `WCMD_read_console()` and `SEARCH_CONTEXT` (newer completion logic with quote/delimiter-aware path matching).
  - Text output/paging via `WCMD_output_*`, `WCMD_enter_paged_mode()`, `WCMD_wait_for_input()`.
  - Expansion pipeline via `handleExpansion()` + `WCMD_expand_envvar()` (parse-time vs execute-time behavior).
  - Parser/AST via lexer (`WCMD_ReadAndParseLine`) + node builder (`node_builder_*`) + node executors (`node_execute_with_echo`).
  - Execution path resolution via `search_command()`/`search_in_pathext()`, then builtin handlers or `CreateProcessW`/`ShellExecuteExW`.
- **Important symbols/config/state**:
  - Globals: `context` (batch execution context), `errorlevel`, `forloopcontext`, `delayedsubst`, `echo_mode`, `unicodeOutput`, paging state, `control_c_event`.
  - Parsing/AST types: `CMD_NODE`, `CMD_REDIRECTION`, `CMD_IF_CONDITION`, `CMD_FOR_CONTROL`, `node_builder`.
  - Runtime helpers: `push_std_redirections()` / `pop_std_redirections()`, `spawn_pipe_sub_command()`, `handle_pipe_command()`.
  - Command discovery: `struct search_command` (`has_path`, `has_extension`, `is_command_file`, `cmd_index`).
- **Dependencies**:
  - Win32 APIs: console (`ReadConsoleW`, `SetStdHandle`, `CreatePipe`), process (`CreateProcessW`, `WaitForMultipleObjects`), filesystem (`FindFirstFileW`, `GetFileAttributesW`), registry (`RegQueryValueExW`), shell (`FindExecutableW`, `ShellExecuteExW`), locale/date/time formatting, env vars.
  - Wine infrastructure: `wine/debug.h` traces/fixmes; many command primitives from `wcmd.h` (`WCMD_*` builtins, parameter parsing, batch handling, directory-stack helpers).
- **Integration role**:
  - This file is effectively the orchestration layer for Wine CMD. Other `WCMD_*` command implementations are leaf operations; this unit decides when/how they run, with what expanded arguments, redirections, and control-flow semantics.
  - Serves as both REPL driver (`wmain` loop) and batch-command engine frontend.
- **Risks / correctness hotspots**:
  - Heavy global mutable state (`errorlevel`, loop context, std handles, echo/paging flags) makes reentrancy/thread-safety fragile.
  - Complex expansion semantics differ by phase (`atExecute`), making regressions easy in nested `%`/`!`/FOR scenarios.
  - Lexer/parser edge behavior is compatibility-sensitive (`IF` condition pre-parse, `FOR /F` option parsing, caret continuation, unmatched `)` handling).
  - Redirection and std-handle swapping are error-prone around nested execution and pipes.
  - Memory management is manual with many heap strings/AST nodes; disposal paths are broad and subtle.
  - Existing top-level FIXME notes indicate known gaps (e.g., quoted-parameter limitations, incomplete builtin parity).
- **Study notes**:
  - Read in this order for understanding: `wmain` → `WCMD_ReadAndParseLine` (tokenization) → `node_builder_parse` (AST) → `node_execute_with_echo` (runtime) → `execute_single_command`/`search_command`.
  - For compatibility work, focus on tests around `handleExpansion`, `if_condition_parse/evaluate`, and `for_control_execute_*`.
  - For I/O bugs, trace `push_std_redirections/pop_std_redirections`, paging functions, and tab-completion buffer rewrite logic.


# return.def research

## Purpose
Implements Bash special builtin `return` (`return_builtin`) used to exit a shell function or sourced script with a status code.

## Important symbols and behavior
- `return_builtin(WORD_LIST *list)`: parses optional numeric status via `get_exitstat` and stores to global `return_catch_value`.
- Uses `return_catch_flag` and `sh_longjmp(return_catch, 1)` to unwind to function/source return target.
- POSIX/non-interactive nuance: if invalid numeric argument in strict POSIX non-interactive context, returns shell-exit class status directly.
- Error path: emits `can only 'return' from a function or sourced script` and returns `EX_USAGE` when no return catch target exists.

## Dependencies
- Internal headers: `shell.h`, `execute_cmd.h`, `common.h`, `bashgetopt.h`.
- Runtime globals: `interactive_shell`, `posixly_correct`, `executing_command_builtin`, jump buffer symbols.

## Integration role
- Control-flow primitive for function and `source` execution engine.
- Works with interpreter-level unwind/jump infrastructure rather than normal function returns.

## Risks
- Longjmp-based control flow is fragile if cleanup/unwind guards are missing in caller stack.
- Behavior depends on multiple shell mode globals; regressions likely around POSIX mode edge cases.

## Study notes
- Compare with trap/unwind behavior in `source.def` and function execution paths in `execute_cmd`.
- Validate invalid-argument behavior under interactive vs non-interactive POSIX shells.

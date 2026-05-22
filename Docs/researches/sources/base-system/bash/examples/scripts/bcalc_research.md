# Research: sources/base-system/bash/examples/scripts/bcalc

## Purpose
`bcalc` is a Bash coprocess (`coproc`) demonstration that wraps `bc -q` to evaluate floating-point expressions either once (CLI args) or interactively (REPL with readline/history support).

## Important Symbols / Config
- `init()`: starts `coproc BC { bc -q 2>&1; }`, sets `scale = 10`, stores `coproc_pid` from `BC_PID`.
- `calc(expr)`: sends expression to `BC` stdin and reads a result with timeout `read -t 0.5`.
- `fini()`: closes coprocess FDs via `eval exec "${BC[1]}>&- ${BC[0]}<&-"`.
- `reset()`: closes old pipes, waits, sends `SIGHUP` to old coproc PID, reinitializes.
- Interactive loop behaviors:
  - ignores empty input,
  - exits on `exit|quit`,
  - resets on `reset`,
  - appends user input to history with `history -s`.
- `unset HISTFILE` prevents writing persistent history.

## Dependencies
- Runtime: Bash (coprocess support), `bc` executable.
- Uses Bash builtins heavily: `coproc`, `read -e`, `history`, `printf`.

## Integration Role
- Example utility for shell scripting patterns: managing long-lived subprocesses and request/response synchronization.
- Could be sourced conceptually as a pattern for REPL-like wrappers around CLI tools.

## Risks / Caveats
- Timeout-based synchronization (`0.5s`) can drop/delay outputs on slow systems or multiline `bc` behavior.
- `2>&1` merges error/output streams; caller cannot distinguish diagnostic vs numeric output.
- `reset()` uses fixed `sleep 1`; race assumptions may fail under load.
- `eval exec` FD closing is correct here but generally sensitive to quoting mistakes.

## Study Notes
- Good reference for coprocess lifecycle in Bash.
- Demonstrates explicit FD cleanup and PID capture because Bash may reap/unset coproc variables.
- Single-expression design is not suitable for robust multi-line `bc` programs without refactor.

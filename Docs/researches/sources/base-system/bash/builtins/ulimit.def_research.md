# ulimit.def research

## Purpose
Implements `ulimit` builtin for querying and setting process resource limits with broad platform-compatibility fallbacks.

## Important symbols and behavior
- `limits[]`: option -> RLIMIT parameter -> scaling factor -> description/units map.
- `ulimit_builtin`: dynamic option-string creation, command list parsing, default `-f` behavior, POSIX operand compatibility.
- `ulimit_internal`: reads current soft/hard limits, parses limit argument (`soft/hard/unlimited/number`), applies via `set_limit`.
- Retrieval/set layers: `get_limit`, `set_limit`, with synthetic/fallback paths for file size, open files, pipe size, max processes, virtual memory.
- Printers: `printone`, `print_all_limits` respect scale factors and POSIX block-size rules.
- Non-Minix guard: file excluded when `_MINIX`.

## Dependencies
- Heavy OS interface dependencies: `getrlimit/setrlimit`, `pathconf`, `ulimit`, platform constants.
- Internal utilities: `pipesize.h`, `chartypes.h`, shell user/process helpers.

## Integration role
- Shell-exposed resource governance for child process execution environment.
- Bridges inconsistent platform APIs behind a uniform CLI.

## Risks
- Highly platform-conditional and prone to portability bugs.
- Overflow/scale conversions are subtle (block factors, POSIX mode differences).
- Permission model (soft/hard/infinity) can fail differently by OS and privilege.

## Study notes
- Platform test coverage should include Linux/BSD/macOS differences and unsupported-limit reporting behavior.

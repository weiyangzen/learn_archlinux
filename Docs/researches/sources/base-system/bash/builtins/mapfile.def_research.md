# Research: sources/base-system/bash/builtins/mapfile.def

## Purpose
Implements `mapfile`/`readarray` builtins that bulk-load delimited input records into indexed arrays, optionally with periodic callbacks.

## Important symbols and config
- Entry point: `mapfile_builtin`; worker: `mapfile(...)`.
- Key options: `-d`, `-n`, `-O`, `-s`, `-t`, `-u`, `-C`, `-c`.
- Flags:
  - `MAPF_CLEARARRAY` (clear target array unless explicit origin)
  - `MAPF_CHOP` (remove delimiter from each record).
- Callback execution: `run_callback(callback, index, line)` via `evalstring` with single-quoted line.
- Reads use `zgetline` with adaptive `unbuffered_read` heuristics.

## Dependencies
- Compile gate: `#if defined(ARRAY_VARS)`.
- Array var APIs: `builtin_find_indexed_array`, `bind_array_element`.
- I/O helpers: `zreset`, `zsyncfd`, `sh_validfd`, stat/lseek-based stream classification.

## Integration role
High-throughput primitive for script ingestion pipelines and callback-triggered streaming transforms.

## Risks and edge cases
- Callback can mutate/unset target array during import (comment acknowledges potential bad effects).
- `-d` uses first byte only; multibyte delimiter not supported.
- Quoted callback command still executes arbitrary shell code; script authors must treat input as untrusted.

## Study notes
- Stress-test with large pipes vs regular files to evaluate unbuffered behavior and performance.
- Verify callback quantum behavior at boundaries and when combined with `-n`/`-s`.

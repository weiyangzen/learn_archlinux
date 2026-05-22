# Research: sources/base-system/bash/lib/malloc/xleaktrace

## Purpose
AWK postprocessor that reports pointers allocated but not freed from compact malloc trace logs.

## Important Symbols / Config
- Expects colon-delimited lines from `malloc_set_trace(1)`.
- Tracks maps: `alloc[ptr]`, `size[ptr]`, `file[ptr]`, `line[ptr]`.
- Handles records where `$1 == "alloc"` or `$1 == "free"`.
- Prints warning for `free` of unknown pointer and final `unfreed memory` list.

## Dependencies
`awk` runtime and trace output format from `trace.c`.

## Integration Role
Developer utility for quick leak triage without heavier tooling.

## Risks
- Ignores realloc semantics intentionally, which can reduce precision for complex pointer lifecycles.
- Pointer-string identity assumes stable formatting across traces.

## Study Notes
Best used with compact trace mode; verbose trace output is not this script's input contract.

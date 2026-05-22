# Research: sources/base-system/bash/examples/loadables/kv.c

## Purpose
`kv` builtin ingests key/value records from stdin and populates an associative array.

## Important Symbols/Config
- Options: `-A ARRAY`, `-s SEPARATORS`, `-d RS` (record separator char).
- `kvsplit` separates key/value using delimiter set; binds to assoc array without shell expansion.
- `kvfile` streams input using `zgetline` and counts successful bindings.

## Dependencies
- Requires `ARRAY_VARS`, associative array APIs, stream helpers, and stat/lseek heuristics.

## Integration Role
Provides structured map ingestion primitive for shell ETL-style workflows.

## Risks
- No quote handling/trimming; raw separators and whitespace semantics may surprise users.
- Returns failure when zero pairs parsed, even if input was syntactically empty by design.

## Study Notes
Useful for simple config-like formats where key and value are delimiter-separated.

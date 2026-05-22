# Research: sources/base-system/bash/examples/loadables/cut.c

## Purpose
Modern `cut`/`lcut` loadable builtins for selecting byte/char/field subsets from strings or files, optionally storing output in arrays.

## Important Symbols/Config
- Core structs: `cutpos` (range specs), `cutop` (execution options).
- Supported modes: `-b`, `-c`, `-f`; delimiter via `-d`; suppress nondelimited lines with `-s`.
- Array output via `-a ARRAY`.
- `cut_internal` dispatches between single-line `lcut` and file-stream `cut`.
- `cutchars` includes multibyte-aware path with UTF-8/`mbstowcs` fallback to byte slicing.

## Dependencies
- Bash stream helper `zgetline`, array APIs, getopt wrappers, multibyte helper `shmbutil.h`.

## Integration Role
High-throughput text slicing primitive entirely inside Bash process.

## Risks
- Field parsing is destructive on input line (`strsep`), so callers must tolerate mutation.
- Delimiter is single byte; multi-character delimiters rejected.
- Multibyte conversion fallbacks may produce byte-based behavior on invalid sequences.

## Study Notes
This file supersedes older `ocut.c` behavior and has cleaner array-assignment semantics.

# Research: sources/base-system/bash/builtins/psize.c

## Purpose
Auxiliary utility to estimate system pipe capacity by writing fixed-size chunks until SIGPIPE/EPIPE.

## Important symbols and config
- Global counter: `int nw` bytes written.
- Signal handler: `sigpipe` prints `nw` to stderr and exits.
- Main loop writes 128-byte blocks forever to stdout.

## Dependencies
- Standalone helper binary (`psize.aux` in build flow) used by `psize.sh`.
- Uses basic POSIX signals/write; includes Bash portability headers.

## Integration role
Supports generation of `pipesize.h` constant used by Bash code (historically in `ulimit`/pipe buffering assumptions).

## Risks and edge cases
- No explicit handling of `write` returning `-1` before SIGPIPE; `nw += n` can corrupt count on errors other than SIGPIPE.
- Assumes blocked consumer pattern (`| sleep 3`) approximates kernel pipe size.

## Study notes
- This is heuristic tooling; modern kernels may have dynamic pipe sizing, so value may be approximate.

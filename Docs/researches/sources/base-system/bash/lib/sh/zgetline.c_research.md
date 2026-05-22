# File Research: sources/base-system/bash/lib/sh/zgetline.c

## Purpose
`getline`-like reader for file descriptors with delimiter and buffered/unbuffered modes.

## Important Symbols/Config
- `zgetline(int fd, char **lineptr, size_t *n, int delim, int unbuffered_read)`
- `GET_LINE_INITIAL_ALLOCATION` growth baseline
- Reads via `zread` or `zreadc`

## Dependencies
- Shell allocation wrappers (`xrealloc`)
- zread family (`zread`, `zreadc`, etc.)

## Integration Role
Used where shell needs dynamic line reads from raw file descriptors rather than `FILE*`.

## Risks
- Return convention is nonstandard (`nr - 1`), so callers must interpret carefully.
- Allocation failure path truncates and preserves partial data.

## Study Notes
Review delimiter semantics and EOF/error handling at callsites for correct usage.

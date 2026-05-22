# Research: sources/base-system/attr/libmisc/next_line.c

## Purpose
Implements `next_line(FILE *file)`, a line reader that supports arbitrarily long lines using a persistent auto-growing buffer.

## Important Symbols / Config
- `#define LINE_SIZE getpagesize()`: initial allocation target.
- `static char *line; static size_t line_size;`: shared retained buffer across calls.
- Reads with `fgets`, trims trailing `\n` and `\r`, and if the line is incomplete doubles buffer size via `high_water_alloc`.

## Dependencies
- Standard I/O and string functions: `fgets`, `strrchr`, `feof`.
- `high_water_alloc` via `misc.h`.

## Integration Role
Used by parsers (notably `setfattr`) to consume restore/input files robustly without fixed-length truncation.

## Risks
- Static internal storage makes function non-reentrant and non-thread-safe.
- Returns `NULL` for both EOF and allocation/read failure; caller must use stream state to disambiguate if needed.
- Very large single lines can drive memory growth and keep that memory resident.

## Study Notes
- Handles CRLF and LF uniformly by stripping both `\r` and `\n` at end.
- Growth logic preserves already-read partial data while extending capacity.

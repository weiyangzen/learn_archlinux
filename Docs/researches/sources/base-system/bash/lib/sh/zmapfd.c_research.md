# File Research: sources/base-system/bash/lib/sh/zmapfd.c

## Purpose
Reads entire file descriptor content into a newly allocated string buffer.

## Important Symbols/Config
- `zmapfd(int fd, char **ostr, const char *fn)`
- Dynamic growth via `RESIZE_MALLOCED_BUFFER`
- Block read size from `ZBUFSIZ`

## Dependencies
- `zread` for robust reads
- Shell allocation/resize macros from included shell headers

## Integration Role
Convenience primitive for "slurp fd" behavior in shell features needing full payload in memory.

## Risks
- Unbounded memory growth for large inputs.
- `fn` is currently unused for diagnostics.

## Study Notes
Returns byte count and ensures NUL-terminated result for string consumers.

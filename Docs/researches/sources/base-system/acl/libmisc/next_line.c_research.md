# Research: sources/base-system/acl/libmisc/next_line.c

## Purpose
Implements `__acl_next_line(FILE *file)`, a line reader that strips trailing CR/LF and dynamically grows a static buffer for long lines.

## Important symbols/config
- `#define LINE_SIZE getpagesize()`: initial buffer size uses system page size.
- Static state:
  - `static char *line;`
  - `static size_t line_size;`
- Read loop:
  - Uses `fgets` into remaining tail space.
  - Trims trailing `\n` and `\r` characters.
  - If line continuation detected (`!eol`), doubles buffer via `__acl_high_water_alloc` and continues.
- Returns:
  - Pointer to static buffer on success
  - `NULL` on EOF/error or allocation failure

## Dependencies
- `FILE`, `fgets`, `feof` from stdio.
- `strrchr`, `strlen`-style C string operations.
- `getpagesize()` and local allocator helper `__acl_high_water_alloc`.

## Integration role
Used by ACL tooling parsers to consume text input robustly, including long lines and DOS/Unix line endings, without repeated caller-managed allocations.

## Risks
- Not thread-safe or re-entrant due to static shared buffer.
- EOF and read-error both surface as `NULL`; caller must inspect stream state if differentiation is needed.
- Buffer grows but never shrinks during process lifetime.

## Study notes
- Good example of amortized growth + normalization (line ending cleanup) in one utility.
- Relies on caller to copy returned string if persistence across later calls is required.

# Research: sources/base-system/bash/support/man2html.c

## Purpose
Large C converter that parses troff/mandoc manpages and emits HTML with formatting, links, tables, and generated index sections.

## Important symbols/config
- Compile/runtime constants: `NROFF`, string buffer limits (`HUGE_STR_MAX` etc.), `TIMEFORMAT`.
- Core processing pipeline:
  - `read_man_page()` loads file into buffer.
  - `scan_troff()` tokenizes and interprets troff escapes/requests.
  - `scan_request()` handles macros (including BSD mandoc variants).
  - `add_links()` auto-links URL/email/include patterns.
  - Table parsing via `scan_table()`/`scan_format()`.
- State machinery: font/size handling (`change_to_font`, `change_to_size`), string/char/int registers (`STRDEF`, `INTDEF`), list depth and index label tracking.
- Output framing: `outputPageHeader/Footer`, signature from `print_sig()`.

## Dependencies
- libc and system headers (`stdio`, `ctype`, `time`, `stat`, etc.).
- Optionally `MAKEINDEX` mode writes `/tmp/manindex.list`.

## Integration role
Only compiled support binary in this subtree; used for documentation conversion in bash build/docs workflow.

## Risks
- Very large legacy parser with global mutable state; high maintenance complexity.
- Manual buffer management and pointer arithmetic increase bug surface.
- Security hardening is limited for hostile input scenarios (designed for trusted man pages).

## Study notes
- Best approached by functional zones: escapes, requests, tables, mandoc compatibility.
- Any refactor should include corpus-based regression tests against representative manpages.

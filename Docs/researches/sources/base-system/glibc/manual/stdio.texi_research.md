# Research: sources/base-system/glibc/manual/stdio.texi

Source group: `group-002424-c043aa9d6a25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/manual/stdio.texi`

**Purpose**
- Canonical GNU libc manual chapter for high-level stream I/O (`FILE *`) covering lifecycle, buffering, formatted/unformatted I/O, wide-char orientation, thread behavior, custom streams, and GNU/System V extensions.
- Acts as both API reference and behavior contract (including standards tags and safety annotations) for `stdio`/`wchar` interfaces.

**Important Symbols / Configuration**
- Core stream types/macros: `FILE`, `EOF`, `WEOF`, `FOPEN_MAX`, `BUFSIZ`, `_IOFBF`, `_IOLBF`, `_IONBF`, `SEEK_SET/CUR/END`, `fpos_t`, `fpos64_t`.
- Open modes and modifiers: `r/w/a`, `+`, `b`, GNU flags `c/e/m/x`, and `,ccs=...` for stream orientation/encoding.
- Large File Support mapping: many APIs transparently map to `*64` variants when `_FILE_OFFSET_BITS == 64` on 32-bit systems.
- Safety metadata (`@safety{...}`) is pervasive and important: MT-safety, async-signal safety, async-cancel safety, race/corruption caveats.
- Extension surfaces:
  - GNU: `getline`, `getdelim`, `_unlocked` variants, `stdio_ext.h` helpers (`__freadable`, `__fsetlocking`, `__fpurge`, etc.), `fopencookie`, `open_memstream`, `asprintf`, printf extension hooks.
  - System V/XPG: `fmtmsg`, `addseverity`.

**Dependencies**
- Primary headers: `stdio.h`, `wchar.h`, `stdio_ext.h`, `printf.h`, plus interactions with locale and errno facilities.
- Cross-subsystem dependencies: low-level FD I/O (`open/write/lseek`), file descriptor flags (`FD_CLOEXEC`), resource limits (`RLIMIT_NOFILE`), locale categories (`LC_CTYPE`, `LC_NUMERIC`), variadic machinery (`va_list`), memory allocation (`malloc/realloc/free`).

**Integration Role**
- Serves as the bridge between libc implementation details and user-facing contract: behavior, portability notes, standards conformance, and GNU-specific deltas.
- Central reference for safe usage patterns across runtime/library code: lock discipline, orientation discipline, buffering/flush behavior, error/EOF handling, formatted I/O contracts.
- Connects stdio APIs to related manual chapters (low-level I/O, file positioning, localization, resources, process exec, locking).

**Risks / Pitfalls Highlighted**
- Mixing read/write on update streams without `fflush`/seek barrier causes undefined or surprising behavior.
- Mixing narrow and wide operations on one stream after orientation is set can break behavior silently.
- `_unlocked` APIs are race-prone without external locking.
- `sprintf`, `gets`, unbounded `%s`/`%[` in `scanf` are explicitly dangerous.
- `freopen` and multithreaded descriptor races (`EBUSY` case) and stream consistency hazards are documented.
- `fclose`/buffer flush errors can surface late (data-loss risk if ignored).
- Non-portable assumptions: assigning `stdin/stdout/stderr`, text-vs-binary semantics, pointer formatting, GNU-only extensions.

**Study Notes**
- Prioritize these sections for architectural understanding: stream lifecycle (`fopen`/`freopen`/`fclose`), thread locking (`flockfile` + `_unlocked`), orientation (`fwide` + `,ccs=`), buffering (`fflush`/`setvbuf`), formatted I/O contracts (`printf`/`scanf` families), and custom streams (`fopencookie`).
- Treat `@standards{...}` and `@safety{...}` as high-signal metadata when evaluating portability and correctness.
- Note this file includes historical/compatibility APIs (SVID/BSD/System V); not all are recommended for new code.


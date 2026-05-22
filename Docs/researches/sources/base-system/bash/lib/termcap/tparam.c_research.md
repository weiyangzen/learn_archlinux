# Research: sources/base-system/bash/lib/termcap/tparam.c

## Purpose
Expands parameterized termcap control strings (`%` sequences) into concrete escape sequences; also implements `tgoto` cursor-motion expansion.

## Important Symbols / Config
- Exported entry points:
  - `tparam(...)` (legacy fixed-arg wrapper feeding up to four integer args)
  - `tgoto(char *cm, int hpos, int vpos)`
- Global symbols:
  - `char *BC`, `char *UP`
  - `static char tgoto_buf[50]`
- Core engine: `tparam1(...)`.
- Supported formatting operators include `%d`, `%2`, `%3`, `%C`, `%+x`, `%.`, `%f`, `%b`, `%r`, `%>xy`, `%a`, `%i`, `%%`, `%n`, `%m`, `%B`, `%D`.

## Dependencies
- Local header: `ltcap.h`.
- Runtime helpers: `malloc`, `realloc`, `memcpy`, `strcat`, `strlen`, and `write`/`exit` in OOM path.

## Integration Role
Provides the final string expansion layer used after fetching termcap capabilities (for example cursor movement `cm`), bridging raw capability templates to device-ready control output.

## Risks
- `tgoto` may return heap-allocated memory when `tparam1` grows beyond `tgoto_buf`; this legacy API does not expose ownership clearly and can leak in callers that assume static storage.
- Uses shared/static state (`tgoto_buf`, globals `UP`/`BC`), so behavior is not thread-safe.
- `tparam` implementation uses a fixed four-argument intake despite variadic declaration expectations in public headers, limiting robustness for broader vararg use.

## Study Notes
- Growth strategy in `tparam1` doubles output buffer size when nearing capacity, preserving existing content.
- When emitting character-form parameters, it can avoid NUL/newline/tab by incrementing and appending `UP`/`BC` compensation sequences.

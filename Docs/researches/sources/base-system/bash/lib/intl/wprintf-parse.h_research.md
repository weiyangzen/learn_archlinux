# Research: sources/base-system/bash/lib/intl/wprintf-parse.h

## Purpose
Declares wide-format parse structures and parser entry point used to analyze `wchar_t` printf format strings before argument fetching/rendering.

## Important Symbols and Configuration
- Flag bitmasks:
  - `FLAG_GROUP`, `FLAG_LEFT`, `FLAG_SHOWSIGN`, `FLAG_SPACE`, `FLAG_ALT`, `FLAG_ZERO`
  - optional `FLAG_LOCALIZED` under glibc non-uClibc.
- Sentinel for “no consumed argument”: `ARG_NONE`.
- Parsed directive container:
  - `wchar_t_directive` (ranges for directive/width/precision, flags, conversion, arg indices)
  - `wchar_t_directives` (count, max width/precision lengths, direct-alloc small buffer).
- Small-buffer optimization constant: `N_DIRECT_ALLOC_DIRECTIVES` (7).
- Parser API: `int wprintf_parse(const wchar_t *format, wchar_t_directives *d, arguments *a);`

## Dependencies
- Optional `<features.h>` for libc flavor checks.
- Local dependency `printf-args.h` for `arguments` and arg typing.

## Integration Role
- Front-end parser feeding `vasnwprintf`/wide parametrization of formatting engine.
- Supplies directive metadata and argument type requirements used by fetch/emit stages.

## Risks and Edge Cases
- Correctness depends on keeping conversion/flag expectations synchronized with formatter backend.
- Any mismatch between parsed arg types and fetch/emit logic can cause undefined behavior.

## Study Notes
- Structural design mirrors narrow parser headers, enabling shared formatter implementation through macro parametrization.

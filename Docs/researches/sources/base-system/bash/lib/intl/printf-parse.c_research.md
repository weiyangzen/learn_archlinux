# Research: sources/base-system/bash/lib/intl/printf-parse.c

## Purpose
Parses `printf` format strings into directive metadata and required argument types, including positional arguments.

## Important Symbols / Config
- Entry: `PRINTF_PARSE(const CHAR_T *format, DIRECTIVES *d, arguments *a)` (macro-parameterized for narrow/wide use).
- Builds directive array (`dir_start/end`, flags, width/precision spans, conversion, argument indices).
- `REGISTER_ARG` macro grows/validates typed argument table and detects positional-type conflicts.
- Supports length modifiers (`h`, `l`, `L`, `j`, `z`, `t`, platform-specific `q`/`I64`).
- Tracks `max_width_length` and `max_precision_length` for later formatting buffers.

## Dependencies
- Uses `printf-parse.h`, `printf-args.h`, checked-size helpers `xsize.h`, and optional ASCII validation (`c-ctype.h`).
- Feature macros gate wchar/long long/unistdio/platform behavior.

## Integration Role
Front-end parser feeding argument typing and directive decomposition for replacement `vasnprintf` formatting.

## Risks / Edge Cases
- Invalid/ambiguous positional specs return `EINVAL`.
- Allocation growth failures return `ENOMEM`.
- Unsupported/unknown conversions abort parse path.

## Study Notes
- This is reused for both `char` and `wchar_t` parsing via macro re-inclusion.

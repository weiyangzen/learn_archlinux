# File Research: sources/base-system/bash/lib/sh/strvis.c

## Purpose
Renders non-printing/unsafe bytes into visible forms (e.g., `^X`, `M-x`) for diagnostics or safe display.

## Important Symbols/Config
- `sh_charvis(...)` per-character conversion engine
- `sh_strvis(const char *string)` full-string converter
- Macros: `SAFECHAR`, `CTRL_CHAR`, `META_CHAR`, `UNCTRL`, `UNMETA`

## Dependencies
- `chartypes.h` classification
- Multibyte copy helpers from `shmbutil.h` when `HANDLE_MULTIBYTE`

## Integration Role
Supports shell output paths that need printable diagnostics without altering underlying byte payload semantics.

## Risks
- Output buffer sizing uses `3 * slen + 1`; safe for this mapping but easy to mis-assume for extensions.
- Encoding-dependent paths require correct locale/multibyte state.

## Study Notes
`sh_charvis` is the key behavioral unit; `sh_strvis` is mostly allocation/loop wrapper.

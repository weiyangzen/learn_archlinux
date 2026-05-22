# Research: sources/base-system/bash/lib/intl/osdep.c

## Purpose
Tiny OS-dispatch compilation unit selecting platform-specific intl support source.

## Important Symbols / Config
- `#if __CYGWIN__ || __MINGW32__` -> includes `intl-exports.c`.
- `#elif __EMX__ && !__KLIBC__` -> includes `os2compat.c`.
- Else defines `typedef int dummy;` to keep file non-empty.

## Dependencies
- Compile-time platform macros only.

## Integration Role
Acts as build-time switchboard to pull in required OS glue without changing upstream build scripts heavily.

## Risks
- Directly including `.c` files can complicate debugging/symbol provenance.
- Behavior depends entirely on preprocessor environment correctness.

## Study Notes
- Minimal but important for packaging: wrong macro config silently selects wrong code path.

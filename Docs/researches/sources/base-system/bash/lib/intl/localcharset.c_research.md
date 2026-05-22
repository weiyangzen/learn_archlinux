# Research: sources/base-system/bash/lib/intl/localcharset.c

## Purpose
Implements `locale_charset()`, which returns a canonicalized character encoding name for the active locale across many OS families.

## Important Symbols / Config
- `locale_charset()`: main API.
- `alias_table[]` and `locale_table[]`: large static mapping tables used for canonicalization.
- Compile-time switches: `HAVE_LANGINFO_CODESET`, `WINDOWS_NATIVE`, `OS2`, `DARWIN7`, platform macros (`__sun`, `__APPLE__`, `__CYGWIN__`, etc.).
- Uses binary search over sorted alias/locale tables.

## Dependencies
- Header API: `localcharset.h`.
- System APIs: `nl_langinfo(CODESET)`, `setlocale`, Windows `GetACP()`, OS/2 `DosQueryCp`.
- libc string/stdio utilities.

## Integration Role
Core encoding discovery utility used by gettext/libintl internals where message/catalog encoding compatibility matters.

## Risks
- Very large hardcoded alias tables can age badly as platform locale naming evolves.
- Returns pointers to static buffers in some branches; concurrent locale/env mutation is still unsafe by contract.
- Platform-special handling (Cygwin, Darwin, OS/2) is brittle and maintenance-heavy.

## Study Notes
- Has careful comments about thread-safety of writes to static buffers (single `strcpy`/`memcpy` style updates).
- On Darwin, post-filter downgrades `UTF-8` to `ASCII` when `MB_CUR_MAX_L(...) <= 1`.
- Empty/unknown codesets are normalized away from `""` to avoid recursive/libiconv issues.

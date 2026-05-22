# Research: sources/base-system/bash/lib/intl/os2compat.h

## Purpose
Header-level OS/2 compatibility remaps for libintl configuration and libc quirks.

## Important Symbols / Config
- Rebinds `LIBDIR`, `LOCALEDIR`, `LOCALE_ALIAS_PATH` to runtime globals unless `OS2_AWARE`.
- Forces `HAVE_STRCASECMP 1`, maps `strcasecmp/strncasecmp` to `stricmp/strnicmp`.
- Replaces `getenv` with `_nl_getenv` for DLL-safe env access.
- Defines `LC_MESSAGES_COMPAT (-1)` for older gettext expectations.

## Dependencies
- Expected inclusion from generated `config.h` on OS/2 builds.

## Integration Role
Aligns generic libintl code with OS/2 runtime/linking behavior using preprocessor indirection.

## Risks
- Macro replacement of common libc names can introduce surprising side effects in mixed code.
- Assumes OS/2-specific symbols/functions are consistently available.

## Study Notes
- Pure preprocessor layer; no runtime behavior here besides what macros redirect.

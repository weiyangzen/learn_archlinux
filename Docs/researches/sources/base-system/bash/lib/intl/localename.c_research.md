# Research: sources/base-system/bash/lib/intl/localename.c

## Purpose
Primary locale-name resolver: determines current locale, canonicalizes syntax, and handles thread/global/default locale fallbacks across Unix, macOS, Windows, Cygwin, and Solaris/AIX variants.

## Important Symbols / Config
- Public flow: `gl_locale_name()` -> `gl_locale_name_thread()` -> `gl_locale_name_posix()` -> `gl_locale_name_default()`.
- Environment lookup: `gl_locale_name_environ()` (`LC_ALL`, category var, `LANG`).
- Windows mapping: `gl_locale_name_from_win32_LANGID()`, `gl_locale_name_from_win32_LCID()`, giant `LANG_*`/`SUBLANG_*` switch map.
- Canonicalizers:
  - macOS: table-driven legacy/langtag/script conversion in `gl_locale_name_canonicalize`.
  - Windows/Cygwin: dash-to-underscore + territory uppercasing.
- Thread-locale support: `gl_locale_name_thread_unsafe()` with platform-specific APIs (`nl_langinfo_l`, `querylocale`, `getlocalename_l`, etc.).
- Optional locale object enrichment (`LOCALENAME_ENHANCE_LOCALE_FUNCS`): overrides `newlocale`, `duplocale`, `freelocale` and stores per-category names via shared hash table.
- String interning cache: `struniq()` with lock-protected fixed hash set.

## Dependencies
- Internal helpers: `setlocale_null.h`, `thread-optim.h`, `flexmember.h`.
- Optional table module: `localename-table.h`.
- Platform APIs: CoreFoundation (AppleLocale), Win32 locale APIs, POSIX locale functions.

## Integration Role
Central source of truth for locale naming inside gettext/libintl; upstream components rely on it to pick catalogs and interpret category-specific locale state.

## Risks
- Massive static Windows language/sub-language mapping is hard to validate and maintain.
- Contains platform-structure peeks/fallback hacks (older glibc/Cygwin/Solaris internals), sensitive to libc internals.
- Cache/override behavior assumes consistent use of overridden locale APIs; mixed original/override calls can leave gaps (handled but imperfectly).

## Study Notes
- `struniq()` guarantees indefinite-lifetime strings for cached locale names.
- Design intentionally separates locale name retrieval from codeset retrieval (`locale_charset()` recommended for encodings).
- macOS default-locale path deliberately avoids `CFLocaleCopyCurrent` due historical incorrect behavior in some releases.

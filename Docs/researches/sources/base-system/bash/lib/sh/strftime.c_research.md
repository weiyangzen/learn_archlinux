# File Research: sources/base-system/bash/lib/sh/strftime.c

## Purpose
Provides Bash's fallback/extended `strftime()` implementation with POSIX/C99/C11 format handling, locale-aware names, and legacy platform extensions.

## Important Symbols/Config
- `strftime(char *s, size_t maxsize, const char *format, const struct tm *timeptr)`
- Helpers: `weeknumber`, `iso8601wknum`, `isleap`, `iso_8601_2000_year`
- Build flags/macros: `POSIX_SEMANTICS`, `POSIX_2008`, `SUNOS_EXT`, `HPUX_EXT`, `VMS_EXT`, `HAVE_NL_LANGINFO`
- Timezone state: static `first`, `savetz`, `savetzlen`

## Dependencies
- System time and locale APIs: `tzset`, `nl_langinfo`, `mktime`, `gettimeofday`
- Timezone globals/fields (`tzname`, `timezone`, `tm_zone`, `tm_gmtoff`) depending on platform macros
- Optional shell env lookup (`get_string_value("TZ")`) when built in shell mode

## Integration Role
Used as portability layer when libc behavior/features vary. It centralizes format semantics used by shell-facing date/time formatting paths.

## Risks
- Large, macro-heavy cross-platform logic is hard to reason about and test exhaustively.
- Static mutable timezone cache is process-global and not thread-safe.
- `%z/%Z` behavior depends on platform-specific timezone fields; subtle divergence is possible.

## Study Notes
Read this with focus on `%G/%g/%V` ISO week/year logic and `POSIX_2008` field-width handling first; those are the most behavior-sensitive branches.

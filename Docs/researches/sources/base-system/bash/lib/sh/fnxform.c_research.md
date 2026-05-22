# Research: sources/base-system/bash/lib/sh/fnxform.c

## Purpose
Filename encoding transformation bridge (notably macOS UTF-8-MAC normalization) via `iconv`.

## Important symbols/config
- `fnx_tofs(char *string, size_t len)`: current locale -> `UTF-8-MAC`.
- `fnx_fromfs(char *string, size_t len)`: `UTF-8-MAC` -> current locale.
- Conversion descriptors cached in static `iconv_t` handles.
- Non-macOS or no-iconv builds: both APIs return input unchanged.

## Dependencies
- `iconv` when `HAVE_ICONV`.
- Locale encoding lookup via `locale_charset()` or parsed `LC_CTYPE`.
- `xmalloc/xrealloc` for reusable output buffer.

## Integration role
Normalizes filenames crossing shell/user/filesystem boundaries where canonical composed/decomposed Unicode forms differ.

## Risks
- Static shared output buffer is not thread-safe/reentrant.
- Conversion failure silently returns original string.

## Study notes
Behavior is heavily conditional; on most non-macOS builds this is effectively a no-op adapter.

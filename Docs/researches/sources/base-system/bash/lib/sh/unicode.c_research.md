# File Research: sources/base-system/bash/lib/sh/unicode.c

## Purpose
Converts Unicode code points to runtime multibyte representations (UTF-8, UTF-16, locale charset, or C escapes).

## Important Symbols/Config
- State/reset: `u32reset`, static `u32init`, `utf8locale`, optional `iconv_t localconv`
- Converters: `u32tochar`, `u32tocesc`, `u32toutf8`, `u32toutf16`, `u32cconv`
- Gates: `HANDLE_MULTIBYTE`, `HAVE_ICONV`, `HAVE_LANGINFO_CODESET`

## Dependencies
- Optional iconv pipeline (`iconv_open`, `iconv`)
- Locale charset discovery (`nl_langinfo(CODESET)` / `locale_charset` / stub)
- Wide-char conversion APIs

## Integration Role
Key low-level bridge for shell multibyte/escape handling, especially when expanding `\u`/`\U` sequences.

## Risks
- Charset conversion failures can change output mode (escape fallback).
- Contains legacy handling for >4-byte UTF-8 sequences; modern Unicode uses up to 4.

## Study Notes
`u32cconv` is the operational entry point; study its initialization and fallback ladder closely.

# Research: sources/gaming/wine/dlls/ntdll/wcstring.c

Source group: `group-019245-ab4028b389b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ntdll/wcstring.c`

### Purpose
Implements a broad set of `wchar_t`/Unicode string, classification, tokenization, parsing, formatting, and path split/make routines exported from Wine’s `ntdll` (many mirroring CRT APIs). It provides low-level behavior compatibility for Windows-style wide-char utilities without relying on full libc semantics.

### Important symbols and behavior
- Core string ops: `_wcsicmp`, `_wcsnicmp`, `_wcslwr(_s)`, `_wcsupr(_s)`, `wcscpy(_s)`, `wcscat(_s)`, `wcsncpy(_s)`, `wcsncat(_s)`, `wcslen`, `wcsnlen`, `wcschr`, `wcsrchr`, `wcsstr`, `wcspbrk`, `wcsspn`, `wcscspn`, `wcscmp`, `wcsncmp`.
- Tokenizers:
  - `wcstok`: uses static internal state (`next`), not reentrant/thread-safe.
  - `wcstok_s`: context-pointer-based safe variant.
- Encoding conversion:
  - `wcstombs` / `mbstowcs` delegate to `RtlUnicodeToMultiByte*` and `RtlMultiByteToUnicode*`.
- Wide-char classification:
  - `wctypes[256]` + `iswctype` and wrappers (`iswalpha`, `iswdigit`, etc.) only classify code points `<256`.
- Numeric parsing:
  - `wcstol`, `wcstoul`, `_wcstoi64`, `_wcstoui64` share `wctoint`.
  - Supports bases 2..36, `0x` prefix logic, saturation on overflow.
  - `wctoint` supports ASCII digits/letters plus selected Unicode decimal ranges (`zeros[]` table).
- Numeric formatting:
  - `_ltow`, `_ultow`, `_i64tow`, `_ui64tow`, `_itow` and `_..._s` variants.
  - `_s` variants validate buffer/radix and return `EINVAL`/`ERANGE`/`STRUNCATE` patterns.
- Path helpers:
  - `_wsplitpath_s` splits drive/dir/fname/ext with explicit buffer checks.
  - `_wmakepath_s` constructs full path with separator/period insertion and range failure handling.

### Dependencies
- Standard C headers: `errno.h`, `limits.h`, `stdlib.h`, `string.h`, etc.
- Wine/Windows headers: `windef.h`, `winbase.h`, `winnls.h`, `winternl.h`, `ntdll_misc.h`.
- Relies on Windows-style types/macros/constants: `WCHAR`, `DWORD`, `BOOL`, `MAXLONG`, `MINLONG`, `MAXDWORD`, `I64_MAX`, `UI64_MAX`, `C1_*`, `_TRUNCATE`, `STRUNCATE`, `ARRAY_SIZE`, `min`.
- Uses NTDLL RTL conversion helpers for multibyte/unicode conversion.

### Integration role
Acts as foundational compatibility glue in `ntdll`: many higher-level Wine modules and Windows-targeted binaries expect these exact APIs/edge behaviors. It centralizes wide-char and conversion semantics that native code often assumes are always available very early in process/runtime setup.

### Risks and edge cases
- Classification/case handling is mostly ASCII/Latin-1 oriented in places:
  - `_wcsicmp`/`_wcsnicmp` and `_wcslwr`/`_wcsupr` only transform `A-Z`/`a-z`.
  - `iswctype` returns 0 for `wc >= 256`.
- `wcstok` static state is global and unsafe for concurrent use.
- Several routines intentionally preserve native quirks (including crash-like/null behavior in docs for `_wtol`/`_wtoi`/`_wtoi64`), which can surprise callers expecting defensive behavior.
- Overflow handling saturates results but generally does not set `errno`.
- `_s` functions mix `EINVAL` vs `ERANGE` semantics; callers must check return codes carefully.

### Study notes
- Compare each function against MSVCRT/UCRT expectations when debugging app compatibility; many differences are intentional compatibility choices.
- For Unicode-sensitive bugs, inspect `wctoint`, `wctypes`, and the ASCII-only case conversion first.
- For thread-related tokenization issues, verify callers use `wcstok_s` instead of `wcstok`.
- Path issues often come from size accounting and separator/extension insertion in `_wmakepath_s` and `_wsplitpath_s`.


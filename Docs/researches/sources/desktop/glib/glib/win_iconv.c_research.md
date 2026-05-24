# Research: sources/desktop/glib/glib/win_iconv.c

Source group: `group-009855-164b1c65f8ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/glib/glib/win_iconv.c`

**Purpose**
- Implements an `iconv`-compatible conversion layer for Windows using Win32 APIs, with optional runtime delegation to an external `libiconv` DLL.
- Provides best-effort charset conversion across many aliases/code pages, including stateful encodings (notably ISO-2022-JP).
- Explicitly warns it is not suitable for strict encoding validation because some Windows conversion paths normalize/drop/replace invalid input.

**Important symbols and configuration**
- Public API surface: `iconv_open`, `iconv`, `iconv_close` with `iconv_t` handle semantics.
- Core context struct: `rec_iconv_t` holds function pointers for backend (`win_iconv_*` or DLL), error source (`_errno`), and source/target conversion descriptors.
- Per-charset descriptor: `csconv_t` with codepage, flags, state `mode`, compatibility table, and function pointers (`mbtowc`, `wctomb`, `mblen`, `flush`).
- Options parsed from encoding names: `//IGNORE`, `//TRANSLIT`, `//NOCOMPAT`.
- Unicode mode flags: `UNICODE_MODE_BOM_DONE`, `UNICODE_MODE_SWAPPED`; encoding flags include `FLAG_USE_BOM`.
- Large `codepage_alias[]` table maps many encoding names/synonyms to Windows code pages.
- Compatibility remap tables (`cp932_compat`, `cp20932_compat`, etc.) normalize known SJIS/EUC/ISO-2022 mapping differences.
- Compile-time switches:
  - `USE_LIBICONV_DLL` enables dynamic external libiconv loading.
  - `GLIB_COMPILATION` changes UTF-16/UTF-32 default endianness alias behavior.
  - `MAKE_DLL`/`MAKE_EXE` expose DLL/test CLI code paths.

**Dependencies**
- Win32 APIs: `MultiByteToWideChar`, `WideCharToMultiByte`, `GetCPInfo`, `IsValidCodePage`, `LoadLibrary`, `GetProcAddress`, etc.
- Optional MLang (`mlang.dll`) APIs loaded dynamically for ISO-2022-JP/EUC-JP conversion routines.
- Optional imported `libiconv` DLL exports (`iconv_open/iconv_close/iconv` or `libiconv_*`) plus `_errno` symbol discovery via PE import-table scanning.
- C runtime: `errno`, `malloc/calloc/free`, string utilities.

**Integration role**
- Acts as Windows-specific charset bridge in GLib-adjacent source tree where POSIX `iconv` semantics are expected.
- Runtime strategy:
  - Try external `libiconv` first (if configured via `WINICONV_LIBICONV_DLL` or default list).
  - Fallback to internal Win32-based conversion engine.
- Maintains iconv-like streaming/state behavior:
  - Stateful encodings keep mode across calls.
  - `iconv(..., inbuf=NULL, ...)` flushes terminal escape/shift sequences via `flush` hook.

**Behavioral details**
- `make_csconv()` selects conversion backend per codepage:
  - UTF-16/UTF-32 handled manually with BOM/endian logic.
  - UTF-8 and most code pages via kernel APIs.
  - ISO-2022-JP / EUC-JP use MLang-specific handling when available.
- Error handling attempts iconv-style results:
  - `EILSEQ` invalid sequence, `EINVAL` incomplete sequence, `E2BIG` output buffer too small.
  - `//IGNORE` can suppress non-`E2BIG` conversion failures by skipping problematic units.
- Output validation includes post-checking multibyte length for some paths.

**Risks and caveats**
- Not strict-validation-safe by design; Windows APIs may accept/alter invalid data.
- Semantics differ by Windows version/API path (comments mention XP/Vista behavior divergence, especially ISO-2022-JP).
- Alias table is large/manual; typo/duplication risk (e.g., misspellings like `SHIFFT_JIS` preserved intentionally or accidentally).
- Thread-safety concerns around global function pointers for MLang loading and static state initialization patterns.
- Complex stateful code (ISO-2022 shifts/escapes, BOM swapping) has high regression risk in edge cases.
- `libiconv` dynamic path includes low-level PE import parsing to locate `_errno`, which is fragile across toolchains/build variations.

**Study notes**
- Trace main flow first: `iconv_open` -> `make_csconv` (for from/to) -> `win_iconv` loop.
- Then review stateful converters: `iso2022jp_mbtowc`, `iso2022jp_wctomb`, `iso2022jp_flush`.
- Compare kernel vs MLang conversion paths and when each is selected.
- Pay attention to compatibility remap tables; they are key to Japanese encoding interoperability behavior.
- If auditing correctness, build focused tests for:
  - BOM handling (UTF-16/32 with/without BOM),
  - partial multibyte boundaries across calls,
  - `//IGNORE` and `//TRANSLIT` behavior,
  - ISO-2022-JP state resets/flush output.


# Research: sources/gaming/wine/dlls/ntdll/tests/string.c

Source group: `group-019253-e873d1eb3efd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ntdll/tests/rtlstr.c`

**Purpose**
- Large conformance test suite for NTDLL `Rtl*` string/text helpers, focused on behavioral parity with Windows across edge cases.
- Covers ANSI/Unicode string init/copy/append, case mapping, integer parsing/formatting, GUID conversion, Unicode detection, hashing, UTF-8 conversion, and `RtlFormatMessage`.

**Important symbols and configuration**
- Dynamic imports via `LoadLibraryA("ntdll.dll")` + `GetProcAddress` into many `pRtl*` function pointers; allows running without a static NTDLL import lib.
- `AtoW()` helper for ACP->UTF-16 conversion in test setup.
- Massive table-driven fixtures:
  - `dupl_ustr`, `ustr2astr`, `app_*`, `find_ch_in_ustr`, `str2int`, `int2str`, `unicode_to_utf8`, `utf8_to_unicode`, `hash_test`.
- Compatibility annotations:
  - `broken(...)`, `todo_wine`, `win_skip(...)` for version/platform deltas.
  - Architecture-specific `#ifdef _WIN64` branches in `RtlFormatMessage` tests.

**Dependencies**
- Windows/Wine headers: `winternl.h`, `winnls.h`, `ntstatus.h`, etc.
- Wine test framework macros (`ok`, `win_skip`, `todo_wine`, `START_TEST`).
- Win32 APIs used as references or setup helpers: `MultiByteToWideChar`, `WideCharToMultiByte`, heap APIs, string helpers.

**Integration role**
- Acts as a regression and spec-capture file for Wine’s NTDLL string behavior.
- `START_TEST(rtlstr)` sequences all test groups, gating some on function availability to keep cross-version runs stable.
- Encodes subtle native behaviors (including bugs/quirks) so future NTDLL changes can be validated against expected Windows behavior.

**Risks / fragility**
- High sensitivity to OS version and locale; many assertions allow alternative outcomes.
- Some tests intentionally probe undefined/crashy parameter combos; guarded but still brittle if harness behavior changes.
- Very large combinational loops and fixtures increase maintenance cost and can hide failures in noisy output.
- A few tests document native overflow/overrun quirks; these can be misread as desired behavior rather than compatibility constraints.

**Study notes**
- Best entry points: `test_RtlUnicodeStringToInteger`, `test_RtlUnicodeToUTF8N`, `test_RtlUTF8ToUnicodeN`, `test_RtlFormatMessage`.
- Table-driven cases are the core spec artifact; reading fixtures first gives expected semantics quickly.
- `broken(...)`/`todo_wine` markers are key to understanding current Wine-vs-Windows gaps.

---

## FILE: `sources/gaming/wine/dlls/ntdll/tests/string.c`

**Purpose**
- Companion conformance suite for C-runtime-like string/ctype/format APIs exported through NTDLL in Wine/Windows environments.
- Validates integer/string conversions (`_itoa/_i64toa/_wtoi/...`), wide-char casing/comparison, `qsort`/`bsearch`, `snprintf` variants, `sscanf`, ctype/iswctype families, and basic memory/string primitives.

**Important symbols and configuration**
- Same dynamic binding pattern (`LoadLibraryA("ntdll.dll")`, `GetProcAddress`) for CRT-style exports and a few `Rtl*` helpers.
- Core fixture tables:
  - `ulong2str`, `ulonglong2str` for numeric formatting expectations across bases/sign handling.
  - `str2long`, `str2longlong` for parsing behavior and overflow handling.
  - `wctypes`/`ctypes` for expected classification bitmasks.
- Uses comparison callbacks (`intcomparefunc`, `charcomparefunc`, `strcomparefunc`, `istrcomparefunc`) to validate `qsort`/`bsearch`.

**Dependencies**
- Same Wine test framework and Win32/NT headers.
- Runtime behavior references through NTDLL-exported CRT entry points (`atoi`, `_snprintf`, `_wcsicmp`, etc.).
- Some checks rely on locale/codepage assumptions and pointer-size branches (`sizeof(void*)` paths).

**Integration role**
- Provides broad runtime-compat safety net for Wine’s NTDLL-exported libc-like surface.
- Complements `rtlstr.c`: `rtlstr.c` targets `Rtl*` semantics; `string.c` focuses on CRT-style function contracts and formatting/parsing edge cases.
- `START_TEST(string)` runs a full suite to catch regressions in low-level text/numeric infrastructure used across many DLLs.

**Risks / fragility**
- Locale-sensitive expectations in formatting/case/character conversion tests can fail outside expected environment.
- Overflow and sign-conversion behavior differs by platform/compiler/version; tests include tolerated alternates but still delicate.
- Some APIs have historically crashing NULL-path behavior (documented in disabled blocks), reflecting hazardous native contracts.
- Format-string tests include many nonstandard modifier combinations; easy to break when parser logic is refactored.

**Study notes**
- High-value areas: `test_printf_format`, `test__snprintf/_snwprintf` families, `test_wcstol`, and `test_wctype/test_ctype`.
- The mask fields in conversion tables encode which API variants should share behavior; useful for quickly spotting intentional divergences.
- When debugging failures, check architecture branch (`32/64-bit`) and locale assumptions first.


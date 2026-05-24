# Research: sources/gaming/wine/dlls/bcp47langs/tests/bcp47langs.c

Source group: `group-018496-0470484278e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/bcp47langs/tests/Makefile.in`
- **Purpose:** Defines the Wine test module for `bcp47langs` DLL behavior checks.
- **Important configuration:**
  - `TESTDLL = bcp47langs.dll` binds this test to the `bcp47langs` test DLL target.
  - `IMPORTS = combase bcp47langs` links COM base support and the DLL under test.
  - `SOURCES = bcp47langs.c` makes this a single-test-source unit.
- **Dependencies:** Wine test build system (`Makefile.in` conventions), `combase`, and `bcp47langs`.
- **Integration role:** Registers this test binary in Wine’s DLL test suite so API conformance runs with the rest of Wine tests.
- **Risks / notes:**
  - Tight coupling to module naming/imports; rename or link changes in `bcp47langs` can silently break test build integration.
  - No per-platform guards here; behavior variability is handled in C test logic (`todo_wine`, crash-disabled block).

### `sources/gaming/wine/dlls/bcp47langs/tests/bcp47langs.c`
- **Purpose:** API conformance tests for `GetFontFallbackLanguageList` and `GetUserLanguages` exported by `bcp47langs`.
- **Important symbols / checks:**
  - Local function declarations:
    - `HRESULT WINAPI GetFontFallbackLanguageList(const WCHAR *, size_t, WCHAR *, size_t *);`
    - `DWORD WINAPI GetUserLanguages(WCHAR, HSTRING *);`
  - `test_GetFontFallbackLanguageList()` validates argument handling (`NULL`, zero buffer, invalid locale) and normal success path for `"en-US"`.
  - `test_GetUserLanguages()` validates call success, expects non-null `HSTRING` (`todo_wine`), tokenizes returned language list by `';'`, asserts non-empty count (`todo_wine`).
  - `START_TEST(bcp47langs)` is the Wine test entrypoint.
- **Dependencies:**
  - Win32 headers (`windows.h`) and WinRT string API (`winstring.h`).
  - Wine test framework (`wine/test.h`) for `ok`, `todo_wine`, `START_TEST`, `wine_dbgstr_w`.
  - CRT wide-string/token APIs (`wcslen`, `wcsncmp`, `wcstok`, `wcsdup`).
- **Integration role:** Captures expected Windows-compatible semantics for `bcp47langs` exports, guiding Wine implementation parity and regression detection.
- **Risks / edge cases:**
  - `if (0)` block documents a known Windows crash for `required_size == NULL`; this case is intentionally not exercised.
  - Locale/user-environment dependence in `GetUserLanguages` output can make assertions brittle if over-specified (current test keeps it loose with `count > 0`).
  - `wcstok(wcsdup(langs), ...)` leaks the duplicated buffer in test code (small leak, test-only, but still notable).
  - Several expectations are marked `todo_wine`, indicating known divergence from current Wine behavior.
- **Study notes:**
  - This file is primarily about **parameter contract mapping** and **minimum success guarantees**, not exact full output matching.
  - `todo_wine` markers identify likely implementation gaps in Wine’s `bcp47langs` behavior to prioritize during source study.


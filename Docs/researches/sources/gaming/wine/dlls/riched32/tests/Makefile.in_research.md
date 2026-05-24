# Research: sources/gaming/wine/dlls/riched32/tests/Makefile.in

Source group: `group-019380-84ead286106e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/riched32/tests/Makefile.in`

**Purpose**
- Defines the Wine test module for `riched32` rich edit v1.0 behavior tests.

**Important symbols/configuration**
- `TESTDLL = riched32.dll`: binds tests to the `riched32` test target.
- `IMPORTS = ole32 user32`: links test runtime dependencies used by the test code.
- `SOURCES = editor.c`: single test source file for this suite.

**Dependencies**
- Build/test harness expects Wine test infrastructure and import libs for `ole32` and `user32`.

**Integration role**
- Entry point for building and registering this test binary in Wine’s DLL test tree.

**Risks**
- Minimal file, but incorrect `IMPORTS` or source listing would silently drop runtime coverage or break test linkage.

**Study notes**
- This file confirms scope: all substantive behavior coverage lives in `editor.c`.


## `sources/gaming/wine/dlls/riched32/tests/editor.c`

**Purpose**
- Comprehensive conformance suite for Rich Edit 1.0 (`RICHEDIT_CLASS10A`) in Wine, focusing on newline semantics, text retrieval, selection APIs, streaming, find behavior, layout/positioning, wrapping, and option flags.

**Important symbols/configuration**
- Globals:
- `hmoduleRichEdit`: explicitly loaded `riched32.dll` handle (required since no direct symbol refs).
- `is_lang_japanese`: gates multibyte/Japanese-specific assertions.
- Helpers:
- `new_window`, `new_richedit`: window/control creation with multiline + scroll styles.
- `is_rtl`: locale font-signature check to adjust RTL-specific expectations.
- `test_EM_STREAMIN_esCallback`, `test_WM_SETTEXT_esCallback`: EDITSTREAM callbacks for stream tests.
- `simulate_typing_characters`, `format_test_result`: input simulation and hex-debug formatting.
- Major test blocks:
- `test_WM_SETTEXT`, `test_WM_GETTEXTLENGTH`
- `test_EM_STREAMIN`, `test_EM_STREAMOUT`
- `test_EM_GETLINE`, `test_EM_LINELENGTH`
- `test_EM_GETTEXTRANGE`, `test_EM_GETSELTEXT`
- `test_EM_FINDTEXT` (+ `EM_FINDTEXTEX` via helpers)
- `test_EM_POSFROMCHAR`, `test_word_wrap`
- `test_EM_GETOPTIONS`, `test_autoscroll`
- `test_enter`
- `test_EM_EXSETSEL`, `test_EM_SETSEL`
- `START_TEST(editor)`: orchestrates all tests, optional 30s message loop via `WINETEST_RICHED32`, cleanup via `OleFlushClipboard` and `FreeLibrary`.

**Dependencies**
- Win32/UI and RichEdit headers/APIs (`winuser`, `richedit`, messages like `EM_*`, `WM_*`).
- OLE (`OleFlushClipboard`) and locale/NLS APIs.
- Wine test framework macros (`ok`, `todo_wine`, `broken`, `win_skip`, `skip`).

**Integration role**
- Acts as behavioral spec for Wine’s `riched32` implementation, including documented native quirks (NT4/Win9x/WinME differences), and marks known Wine gaps with `todo_wine`.

**Risks**
- Platform/locale sensitivity: assertions branch on RTL and Japanese locales; non-matching environments can mask or skip coverage.
- Legacy-compat complexity: many `broken(...)` and old-OS branches may hide regressions if expectations drift.
- Message-level behavioral assumptions (e.g., `WM_CHAR` vs `WM_KEYDOWN`, scrolling effects) can be fragile under control-style or rendering changes.
- Large monolithic test file increases maintenance cost and makes targeted failures harder to isolate quickly.

**Study notes**
- Newline handling is a central theme: this suite codifies `riched32`-specific CR/LF behavior that intentionally differs from `riched20`.
- `EM_FINDTEXT/EX` cases include boundary and bug-regression scenarios (notably bug 4479-style end-range matches).
- Selection tests (`EM_SETSEL`/`EM_EXSETSEL`) heavily exercise edge ranges (`<0`, `>len`, reversed bounds), useful for caret/selection logic audits.
- `WINETEST_RICHED32` debug loop is an intentional interactive aid when diagnosing GUI test behavior.


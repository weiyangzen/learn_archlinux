# Research: sources/gaming/wine/programs/explorer/tests/Makefile.in

Source group: `group-020358-a85f0ba4efa5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/programs/explorer/tests/Makefile.in`

### Purpose
Defines the Wine test module build inputs for `explorer.exe` tests.

### Important Symbols / Configuration
- `TESTDLL = explorer.exe`
  - Registers this test binary as belonging to the `explorer.exe` test target.
- `IMPORTS = user32`
  - Declares dependency on `user32` APIs (windowing/taskbar-related calls).
- `SOURCES = explorer.c`
  - Single test source file in this test module.

### Dependencies
- Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES`).
- Win32 `user32` import usage from `explorer.c`.

### Integration Role
Acts as the manifest wiring this test into Wine’s test infrastructure so the `explorer.c` test gets compiled and linked with needed UI APIs.

### Risks
- Minimal file, but misdeclared imports/sources would silently break build/test coverage.
- Only `user32` is declared; future test expansion may need additional imports.

### Study Notes
- This file is purely declarative; behavior is in `explorer.c`.
- Good entry point for understanding how Wine maps per-program tests into its harness.

---

## FILE: `sources/gaming/wine/programs/explorer/tests/explorer.c`

### Purpose
Implements a focused regression/behavior test for taskbar geometry in Wine’s `explorer.exe` environment.

### Important Symbols / Configuration
- `test_taskbar()`
  - Core test routine.
- `FindWindowA("Shell_TrayWnd", NULL)`
  - Locates the taskbar window by class name.
- `GetWindowRect()`
  - Captures actual taskbar rectangle.
- `SystemParametersInfoW(SPI_GETWORKAREA, ...)`
  - Retrieves work area (desktop minus taskbar-reserved space).
- `GetSystemMetrics(SM_CXSCREEN/SM_CYSCREEN)`
  - Builds primary monitor full-screen rectangle.
- `SubtractRect(&expected_rect, &primary_rect, &work_rect)`
  - Derives expected taskbar rectangle.
- `todo_wine_if(!(GetWindowLongW(hwnd, GWL_STYLE) & WS_POPUP))`
  - Marks assertion as TODO under a specific Wine mode distinction.
- `ok(EqualRect(...))`
  - Final geometry assertion.
- `START_TEST(explorer)`
  - Test entry point invoking `test_taskbar()`.

### Dependencies
- Win32 APIs from `windows.h` (`user32`-heavy).
- Wine test framework (`wine/test.h`): `ok`, `skip`, `todo_wine_if`, `wine_dbgstr_rect`.

### Integration Role
Validates explorer/taskbar placement behavior against work-area semantics, helping ensure Wine shell behavior matches expected Windows desktop/taskbar layout logic.

### Risks
- Environment-sensitive:
  - Skips entirely if `Shell_TrayWnd` does not exist.
  - Behavior may differ with shell mode/configuration (explicit standalone-mode note).
- Assumes primary screen/work-area model; multi-monitor/taskbar variants are not covered.
- Reliance on style flag (`WS_POPUP`) for TODO gating may miss other mode distinctions.

### Study Notes
- The test compares **actual taskbar rect** vs **(screen rect - work area)**, a concise geometric invariant.
- TODO usage documents known Wine divergence without turning the whole test into hard failure in that mode.
- This is a narrow smoke test, not a full shell/taskbar behavior suite.


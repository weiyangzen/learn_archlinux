# Research: sources/gaming/wine/dlls/comdlg32/tests/Makefile.in

Source group: `group-018546-28eeed30f205`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/comdlg32/tests/Makefile.in`
- **Purpose:** Build definition for the `comdlg32` test DLL.
- **Important symbols/configuration:**
  - `TESTDLL = comdlg32.dll`
  - `IMPORTS = uuid shell32 ole32 comdlg32 winspool user32 gdi32`
  - `EXTRADLLFLAGS = -Wl,--subsystem,console:5.2` (forces console subsystem target)
  - `SOURCES` includes `filedlg.c`, `finddlg.c`, `fontdlg.c`, `itemdlg.c`, `printdlg.c`, `rsrc.rc`
- **Dependencies:** Core Win32 UI/printing/shell libs plus Wine test harness runtime.
- **Integration role:** Aggregates all common-dialog test modules and shared test resources into one test binary.
- **Risks:** Changing imports/flags can silently break tests on older Windows compatibility targets or alter runtime behavior.
- **Study notes:** Treat this as the canonical map of test coverage areas for `comdlg32` in this directory.

## FILE: `sources/gaming/wine/dlls/comdlg32/tests/filedlg.c`
- **Purpose:** Extensive behavioral test suite for classic file dialogs (`GetOpenFileName*`, `GetSaveFileName*`) and related shell/dialog integration.
- **Important symbols/configuration:**
  - Hook procs drive automation: `OFNHookProc`, `create_view_window2_hook`, `template_hook`, `resize_template_hook`, `test_ok_wndproc`, etc.
  - Global feature gate: `resizesupported`.
  - Heavy use of `OPENFILENAMEA/W` with `OPENFILENAME_SIZE_VERSION_400*`.
  - Many scenario tables: `resize_testcases`, `ok_testcases`, `arrange_tests`.
  - Tests include extension resolution logic (`lpstrDefExt` + filter parsing), MRU behavior, null filename handling, directory-path input handling, OLE init timing.
- **Dependencies:** `commdlg.h`, `cderr.h`, `dlgs.h`, shell COM interfaces (`IShellBrowser`, `IShellView2`), window messages (`CDN_*`, `CDM_*`), dialog resources from `rsrc.rc`.
- **Integration role:** Regression net for historical bugs and cross-version quirks in legacy common file dialogs, including message ordering and control-layout behavior.
- **Risks:**
  - Timing-sensitive tests (timers, posted commands) can be flaky under load.
  - Platform/version divergence is significant; many `broken()`/`todo_wine` branches.
  - Some tests rely on interactive mode (`WINETEST_INTERACTIVE`) and environment state (current dir, temp files).
- **Study notes:** Focus first on table-driven parts (`resize_testcases`, `arrange_tests`, `ok_testcases`) to understand expected behavior matrix; then track each hook’s message flow.

## FILE: `sources/gaming/wine/dlls/comdlg32/tests/finddlg.c`
- **Purpose:** Parameter-validation tests for `FindTextA` / `ReplaceTextA`.
- **Important symbols/configuration:**
  - Registers owner window class (`OwnerWndProc`) and `FINDMSGSTRINGA` message.
  - Macroized assertions: `CHECK_FIND_*`, `CHECK_REPLACE_*`, `CHECK_FINDREPLACE_FAIL`.
  - Validates error codes: `CDERR_INITIALIZATION`, `CDERR_STRUCTSIZE`, `CDERR_DIALOGFAILURE`, `FRERR_BUFFERLENGTHZERO`, `CDERR_NOHOOK`, `CDERR_FINDRESFAILURE`, `CDERR_NOHINSTANCE`.
- **Dependencies:** Win32 windowing, `commdlg.h`, `cderr.h`, Wine `ok()` harness.
- **Integration role:** Guards strict API contract for `FINDREPLACEA` structure fields/flags.
- **Risks:** Mostly low-risk; limited to ANSI path and does not deeply validate runtime dialog interactions.
- **Study notes:** This file is a compact reference for required/optional `FINDREPLACEA` fields by flag combination.

## FILE: `sources/gaming/wine/dlls/comdlg32/tests/fontdlg.c`
- **Purpose:** Validates `ChooseFontA` behavior for screen/printer fonts and point-size/logfont conversions.
- **Important symbols/configuration:**
  - `get_dpiy()` computes runtime DPI (`LOGPIXELSY`) for expected size math.
  - `get_printer_ic()` enumerates local printers and creates printer IC.
  - Hook `CFHookProcOK` auto-confirms dialog with `IDOK`.
  - Tests `CF_INITTOLOGFONTSTRUCT`, `CF_SCREENFONTS`, `CF_PRINTERFONTS`, `CF_NOSCRIPTSEL`.
- **Dependencies:** GDI, Winspool printer APIs, `commdlg`, Wine test harness.
- **Integration role:** Ensures dialog output (`iPointSize`, `LOGFONT` fields, charset handling) matches Windows semantics under both screen and printer contexts.
- **Risks:** Printer-dependent branch may be skipped or vary by driver capabilities.
- **Study notes:** Core invariant is conversion consistency: logical height ↔ point size based on current DPI.

## FILE: `sources/gaming/wine/dlls/comdlg32/tests/itemdlg.c`
- **Purpose:** Large COM-based test suite for Vista+ Common Item Dialog (`IFileOpenDialog` / `IFileSaveDialog`) APIs, events, customization, filename logic, and overwrite behavior.
- **Important symbols/configuration:**
  - Dynamic shell entry points: `pSHCreateShellItem`, `pSHGetIDListFromObject`, `pSHCreateItemFromParsingName`.
  - Custom `IFileDialogEvents` implementation (`IFileDialogEventsImpl`) tracks callback counts and drives automated actions.
  - Extensive API-surface tests: instantiation/QI matrix, options validation, filetype management, folder/defaults/title/labels, `IFileDialog2`.
  - Advising lifecycle/cookie tests (`test_advise_helper`).
  - Filename/extension decision tests for open/save dialogs with filter specs and default ext interactions.
  - `IFileDialogCustomize` coverage: control creation/state/selection/removal semantics, visual groups, control-event bridge (`IFileDialogControlEvents`).
  - Behavioral tests: overwrite prompt semantics, double-show (`E_UNEXPECTED`), persistent client GUID, control-event selection query via `IFolderView2`.
- **Dependencies:** COM/OLE (`OleInitialize`), Shell COM interfaces, window subclassing/timers/messages, filesystem (temp/current directory, create/delete files).
- **Integration role:** Primary compatibility contract for modern common item dialog behavior in Wine’s `comdlg32` + shell integration layer.
- **Risks:**
  - High complexity and cross-version drift; many `todo_wine`, `broken()`, and crash-guarded `if(0)` paths.
  - Timing/UI-message coupling can be flaky.
  - Relies on host shell behavior and filesystem state, increasing nondeterminism.
- **Study notes:** Read by test clusters: `test_instantiation` → `test_basics` → `test_advise/events` → `test_filename` → `test_customize` → overwrite/control-event edge cases.

## FILE: `sources/gaming/wine/dlls/comdlg32/tests/printdlg.c`
- **Purpose:** Tests print-related common dialogs: `PageSetupDlgA`, `PrintDlgA/W`, `PrintDlgExW`, and print DC abort-proc behavior.
- **Important symbols/configuration:**
  - Loads `PrintDlgExW` dynamically from `comdlg32`.
  - Hooks:
    - `print_hook_proc` sets copy count and auto-OK.
    - `printer_properties_hook_procA/W` mutates `DEVMODE` via properties button flow.
  - Validates structure size checks and expected error codes (`CDERR_*`, `PDERR_NODEFAULTPRN`, `E_INVALIDARG`, `E_HANDLE`).
  - Confirms `DEVNAMES` content and printer profile consistency (`PrinterPorts`, `DeviceCapabilitiesA`).
  - `PrintDlgExW` tests argument contract (`nStartPage`, page range constraints), return handles (`hDevMode`, `hDevNames`, `hDC`), and interactive callback path.
  - `test_abort_proc` ensures `SetAbortProc` and print job lifecycle behave safely.
- **Dependencies:** Winspool/printer drivers, GDI print pipeline, optional interactive mode.
- **Integration role:** Validates printer-dialog contract details and printer-driver interaction boundary conditions.
- **Risks:**
  - Environment-sensitive: requires configured/default printer; driver-specific behavior can differ.
  - Interactive branch skipped unless `WINETEST_INTERACTIVE=1`.
  - Some expectations intentionally tolerate broken driver behavior.
- **Study notes:** Separate pure API validation from hardware/driver-dependent behavior when triaging failures.

## FILE: `sources/gaming/wine/dlls/comdlg32/tests/rsrc.rc`
- **Purpose:** Resource templates used by file dialog hook/template tests.
- **Important symbols/configuration:**
  - `TEMPLATE1`: base child dialog with labels/edit controls used in template-hook tests.
  - `TEMPLATE_SZ`: compact template for resize tests; comment notes 640x480 constraint.
  - `TEMPLATE_STC32`: special template with sentinel coordinates/IDs (`11111`, `22222`, `12345`) intentionally mutated at runtime by tests.
- **Dependencies:** Consumed by `filedlg.c` via `OFN_ENABLETEMPLATE` / `OFN_ENABLETEMPLATEHANDLE` and resource APIs (`FindResource`, `LoadResource`, `LockResource`).
- **Integration role:** Provides deterministic UI fixtures for custom-template layout/resizing behavior checks.
- **Risks:** Seemingly minor coordinate/id edits can invalidate runtime template-parsing assumptions and cause cascading test failures.
- **Study notes:** Sentinel values are contractual with parser logic in `test_arrange`; keep them stable unless corresponding test code is updated.


# Research: sources/gaming/wine/dlls/compstui/tests/Makefile.in

Source group: `group-018552-33318f37b35d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/compstui/tests/Makefile.in`
- **Purpose**: Defines the Wine test module for `compstui` and its build inputs.
- **Important symbols/configuration**:
  - `TESTDLL = compstui.dll`: test target is tied to the `compstui` DLL test harness.
  - `IMPORTS = comctl32 compstui user32`: runtime/import dependencies needed by the test binary.
  - `SOURCES = compstui.c rsrc.rc`: C test logic plus dialog resource script.
- **Dependencies**: Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES`) and linked Windows-style UI libraries.
- **Integration role**: Registers this test suite into Wine’s DLL test pipeline; ensures resource file is compiled into the test artifact.
- **Risks**: Missing/incorrect `IMPORTS` can cause link/runtime failures; resource omission would break page-template tests.
- **Study notes**: This file is minimal but crucial for wiring UI-resource-backed tests into automated runs.

### `sources/gaming/wine/dlls/compstui/tests/compstui.c`
- **Purpose**: Behavioral test coverage for `CommonPropertySheetUIW` callback lifecycle, page addition paths, and `PROPSHEETUI_INFO` contract details.
- **Important symbols/configuration**:
  - Expectation macros (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_EXPECT`, `CHECK_CALLED`, etc.) implement strict call-order/assertion tracking.
  - Local `PROPSHEETUI_INFO_HEADERW` struct definition used to validate and mutate header fields during `GET_INFO_HEADER`.
  - `prop_page_proc` and `prop_page_proc2`: dialog procs asserting init state; trigger navigation/actions (`PSM_PRESSBUTTON`, `PSM_SETCURSEL`).
  - `device_property_sheets`: callback used with `CPSFUNC_ADD_PFNPROPSHEETUIA/W`; validates `INIT`/`DESTROY` semantics and returns `lparam`.
  - `propsheetui_callback`: central state-machine test for reasons:
    - `BEFORE_INIT`, `INIT`, `GET_INFO_HEADER`, `DESTROY`
    - optional page injection when `ADD_PAGES` flag set.
  - `test_CommonPropertySheetUI`: executes 3 scenarios:
    1. Null callback path -> expects `ERR_CPSUI_GETLASTERROR`.
    2. Callback without pages -> expects `ERR_CPSUI_NO_PROPSHEETPAGE`.
    3. Callback with `ADD_PAGES` -> expects `CPSUI_OK` and both page init calls.
- **Dependencies**:
  - Headers: `windows.h`, `prsht.h`, `ddk/compstui.h`, `wine/test.h`.
  - APIs/messages: `CommonPropertySheetUIW`, `CreatePropertySheetPageW`, `PostMessageW`, `PSM_*`, `CPSFUNC_*`, `PROPSHEETUI_REASON_*`.
  - Resource template `prop_page1` from `rsrc.rc`.
- **Integration role**: Validates Wine’s `compstui` implementation against expected Windows callback/data behavior, including Unicode path and composited page APIs.
- **Risks**:
  - Brittle to call-order or message-sequencing differences across implementations.
  - Hard-coded handle sentinel values (`(HWND)0x4321`) assume no normalization side effects.
  - Tests rely on specific struct layout assumptions (manual header struct), which can drift if headers/contracts change.
- **Study notes**:
  - Key learning is callback lifecycle and how `pfnComPropSheet` is used to inject pages/functions.
  - The `ADD_PAGES` branch is the highest-value path: it exercises both PFN-based and HPROPSHEETPAGE-based additions and verifies destroy propagation.

### `sources/gaming/wine/dlls/compstui/tests/rsrc.rc`
- **Purpose**: Supplies dialog resource template used by property-sheet page tests.
- **Important symbols/configuration**:
  - Defines `PROP_PAGE1 DIALOG 0,0,120,60`.
  - Style flags include `WS_POPUP | WS_CAPTION | WS_CLIPSIBLINGS | WS_VISIBLE`.
  - Caption/font set (`"Page1"`, `MS Shell Dlg`, size 8).
  - Contains one `LTEXT "Test"` control.
- **Dependencies**: `windef.h`, `winuser.h`; referenced by `compstui.c` via `psp.pszTemplate = L"prop_page1"`.
- **Integration role**: Provides concrete dialog template needed for `CreatePropertySheetPageW` / `CPSFUNC_ADD_PROPSHEETPAGEW` test paths.
- **Risks**:
  - Name coupling (`PROP_PAGE1` vs `"prop_page1"`) depends on resource identifier conventions/case handling.
  - Resource edits can silently alter UI behavior and break init-message expectations.
- **Study notes**: Minimal UI is intentional; resource exists primarily to trigger `WM_INITDIALOG` and page-flow behavior rather than visual validation.


# Research: sources/gaming/wine/dlls/dataexchange/tests/dataexchange.c

Source group: `group-018707-7fbb0f237a19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/dataexchange/tests/Makefile.in`
- **Purpose**: Declares the Wine test module build inputs for `dataexchange.dll` tests.
- **Important configuration**
  - `TESTDLL = dataexchange.dll`: binds this test set to the `dataexchange` DLL test target.
  - `IMPORTS = combase uuid user32`: links against COM/WinRT base APIs, GUID support, and windowing APIs required by the test code.
  - `SOURCES = dataexchange.c`: single test source file.
- **Dependencies**: Build-time dependency on Wine test harness conventions plus imported Win32/COM libs.
- **Integration role**: Minimal wiring layer that makes `dataexchange.c` part of Wine’s automated DLL conformance tests.
- **Risks**: If imports drift from actual API usage, build/link failures appear quickly; otherwise low risk.
- **Study notes**: Use this file to confirm module scope and external libraries before tracing test behavior.

### `sources/gaming/wine/dlls/dataexchange/tests/dataexchange.c`
- **Purpose**: Conformance tests for WinRT drag-drop manager behavior (`CoreDragDropManager`) and `IDragDropManagerInterop` window binding behavior in Wine.
- **Important symbols/configuration**
  - `test_ICoreDragDropManagerStatics()`: validates activation, COM identity/QI behavior, and interop `GetForWindow()` error/success cases.
  - `test_ICoreDragDropManager()`: validates event registration/removal and concurrent-operations property get/set on a manager instance.
  - `class_name = "Windows.ApplicationModel.DataTransfer.DragDrop.Core.CoreDragDropManager"`: runtime class under test.
  - Custom handler:
    - `target_requested_handler_*` + vtable used to attach to `TargetRequested`; `Invoke` intentionally fails test if called unexpectedly.
    - Stub refcount (`AddRef` returns 2, `Release` returns 1) is test-oriented, not production-style lifetime management.
  - `todo_wine` markers: known Wine/Windows behavior mismatches expected to be fixed later.
  - Disabled `if (0)` block: documents parameter tests that crash on Windows, kept as non-executed reference.
- **Dependencies**
  - WinRT/COM APIs: `RoInitialize`, `RoGetActivationFactory`, `WindowsCreateString`, `IActivationFactory`, `IInspectable`, `IAgileObject`.
  - Drag-drop interfaces from `dragdropinterop.h` and WinRT headers.
  - Windowing APIs: `CreateWindowA`, `DestroyWindow`, `GetDesktopWindow`.
  - Wine test framework macros: `ok`, `win_skip`, `todo_wine`, `broken`.
- **Integration role**: Acts as regression/spec-alignment coverage for Wine’s `dataexchange` implementation, especially activation/QI identity semantics and HWND-based drag-drop manager retrieval.
- **Risks**
  - Environment-dependent outcomes (`REGDB_E_CLASSNOTREG`) cause skipped tests.
  - GUI/window requirements can make headless/CI environments flaky if not configured.
  - Crash-prone Windows parameter paths are intentionally untested at runtime, leaving behavior partially uncovered.
  - `todo_wine` expectations may mask regressions if not revisited as implementation evolves.
- **Study notes**
  - Focus on COM identity assertions (`tmp_* == original`) to verify shared object identity across interfaces.
  - Interop behavior matrix here is explicit and useful as a spec proxy: `NULL hwnd` -> invalid handle, desktop window -> access denied, created popup window -> success.
  - Track `todo_wine` lines as implementation backlog for event token removal and concurrent operation property semantics.


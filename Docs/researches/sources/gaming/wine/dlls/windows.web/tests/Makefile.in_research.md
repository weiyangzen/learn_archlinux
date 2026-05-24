# Research: sources/gaming/wine/dlls/windows.web/tests/Makefile.in

Source group: `group-019708-86e464b9960e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/windows.web/tests/Makefile.in`

- **Purpose:** Defines the Wine test module build inputs for `windows.web` tests.
- **Important symbols/configuration:** `TESTDLL = windows.web.dll`; `IMPORTS = combase`; `SOURCES = web.c`.
- **Dependencies:** Pulls in COM base support via `combase`; compiles only `web.c`.
- **Integration role:** Registers this test into Wine’s test harness for the `windows.web` DLL area, ensuring `web.c` is built/run as part of the suite.
- **Risks:** Minimal file, but dependency drift is possible if `web.c` starts requiring additional imports and `IMPORTS` is not updated.
- **Study notes:** Treat this as the test entrypoint manifest; all behavior coverage is in `web.c`.

## FILE: `sources/gaming/wine/dlls/windows.web/tests/web.c`

- **Purpose:** Validates WinRT `Windows.Data.Json` behavior in Wine, especially activation, interface exposure, parsing, typed accessors, error codes, and refcount/lifetime behavior.
- **Important symbols/configuration:**  
  `check_interface_()` (QI contract checks), `test_JsonArrayStatics()`, `test_JsonObjectStatics()`, `test_JsonValueStatics()`, `check_json_()` (data-driven parse/assert helper), `create_non_null_terminated()` + `check_non_null_terminated_json_()` (buffer termination edge-case tests), `START_TEST(web)` (RoInitialize/RoUninitialize + test orchestration).
- **Dependencies:**  
  WinRT/COM APIs (`RoInitialize`, `RoGetActivationFactory`, `RoActivateInstance`, `IActivationFactory`, `IInspectable`), Windows string APIs (`HSTRING`, `WindowsCreateString`, trim/compare/delete helpers), WinRT JSON interfaces (`IJsonValueStatics`, `IJsonValue`, `IJsonArray`, `IJsonObject`), Wine test framework (`ok`, `win_skip`, `broken`).
- **Integration role:** Acts as conformance coverage for Wine’s `windows.web` JSON implementation and class registration. It codifies expected HRESULT semantics (`S_OK`, `E_POINTER`, `E_INVALIDARG`, `E_BOUNDS`, `E_ILLEGAL_METHOD_CALL`, `WEB_E_INVALID_JSON_*`, `WEB_E_JSON_VALUE_NOT_FOUND`) and interface contracts (`IUnknown`, `IInspectable`, `IAgileObject`).
- **Risks:**  
  Strongly coupled to exact HRESULT/refcount behavior, so small implementation changes can break tests; runtime-class registration gaps cause skips (`REGDB_E_CLASSNOTREG`); some expectations rely on precise WinRT parsing/Unicode handling and can be platform-sensitive.
- **Study notes:**  
  Use this file as a behavioral spec for Wine JSON APIs: it covers empty container access, type mismatch behavior, valid/invalid JSON matrices, escaped/unicode string parsing, and null/non-null-terminated input robustness. The helper-driven structure makes it useful for mapping failures back to specific JSON value categories quickly.


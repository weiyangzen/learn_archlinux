# Research: sources/gaming/wine/dlls/wshom.ocx/tests/Makefile.in

Source group: `group-019847-80eb48b3d305`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wshom.ocx/tests/Makefile.in`
- **Purpose:** Declares the Wine test module for `wshom.ocx` and its test sources.
- **Important symbols/config:** `TESTDLL = wshom.ocx`; `IMPORTS = oleaut32 ole32 advapi32`; `SOURCES = wshom.c wshom.idl`.
- **Dependencies:**  
  - `ole32` for COM activation/runtime used by tests.  
  - `oleaut32` for `BSTR`, `VARIANT`, `SAFEARRAY` automation behavior.  
  - `advapi32` for registry API coverage in tests.
- **Integration role:** Wires C tests plus IDL-generated interface definitions into Wine’s test harness build for this DLL.
- **Risks:** Missing/changed imports can fail link or silently reduce exercised surface; IDL/C mismatch can break interface constants or marshaling assumptions.
- **Study notes:** This file is the build contract for test coverage scope; if adding interface tests, source additions likely start here.

### `sources/gaming/wine/dlls/wshom.ocx/tests/wshom.c`
- **Purpose:** End-to-end COM conformance tests for WSH object model implementation (`WshShell`, `WshNetwork`, `WshShortcut`, registry helpers, popup/exec/run behavior).
- **Important symbols/config:**  
  - Helpers: `check_interface_`, `_test_provideclassinfo`, `check_bstr_length`, `delete_key`.  
  - Main suites: `test_wshshell`, `test_registry`, `test_popup`, `test_wshnetwork`, `test_wshshortcut`.  
  - Entry: `START_TEST(wshom)` with `CoInitialize`/`CoUninitialize`.
- **Dependencies:**  
  - COM + Automation (`IUnknown/IDispatch`, `BSTR`, `VARIANT`, `ITypeInfo`, `SAFEARRAY`).  
  - WSH interfaces from `wshom.h`/IDL (`IWshShell3`, `IWshEnvironment`, `IWshNetwork2`, `IWshShortcut`, etc.).  
  - Win32 filesystem/process/user/computer/registry APIs (`CreateFileW`, `GetUserNameW`, `Reg*`, etc.).
- **Integration role:** Validates Wine’s runtime behavior vs native WSH semantics, including HRESULTs, type info GUIDs, DISPIDs, optional argument handling, and string normalization.
- **Risks:**  
  - Environment-sensitive assertions (user/domain/computer names, `cmd.exe`, temp paths, registry access).  
  - Known divergence tracked by `todo_wine` (exit-code expectations).  
  - Some behavior intentionally avoids native crash paths (`if (0)` guard).
- **Study notes:** Prioritize HRESULT/VARIANT shape checks and DISPATCH-vs-direct-call differences; these are compatibility-critical and easy to regress.

### `sources/gaming/wine/dlls/wshom.ocx/tests/wshom.idl`
- **Purpose:** Defines the WSH Runtime type library (`IWshRuntimeLibrary`) used by tests and implementation contracts.
- **Important symbols/config:**  
  - Library UUID/version: `f935dc20-1cf0-11d0-adb9-00c04fd58a0b`, `1.0`.  
  - Core enums: `WshExecStatus`, `DriveTypeConst`, `FileAttribute`, `IOMode`, `Tristate`.  
  - Key interfaces: `IWshShell/IWshShell2/IWshShell3`, `IWshNetwork/IWshNetwork2`, `IWshCollection`, `IWshEnvironment`, `IWshExec`, `IWshShortcut`, plus filesystem/text-stream interfaces.  
  - Coclasses/progids: `WshShell` (`WScript.Shell`), `WshNetwork` (`WScript.Network`), `WshExec`.
- **Dependencies:** Imports `oaidl.idl`, `stdole2.tlb`; uses OLE Automation-compatible `dual` interfaces with explicit DISPIDs and UUIDs.
- **Integration role:** Source of truth for COM ABI (IIDs, DISPIDs, method signatures, optional/default params) that `wshom.c` tests against via `IProvideClassInfo`/type info checks.
- **Risks:** Any IID/DISPID/signature/default-value drift is a binary/script compatibility break; hidden/dual interface details affect late binding behavior.
- **Study notes:** Treat this as ABI spec, not just declarations; test failures in `wshom.c` often map directly to IDL contract mismatches.


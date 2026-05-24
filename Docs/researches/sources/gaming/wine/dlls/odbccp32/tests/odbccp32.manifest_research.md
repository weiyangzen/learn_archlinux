# Research: sources/gaming/wine/dlls/odbccp32/tests/odbccp32.manifest

Source group: `group-019279-75c1676c4824`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/odbccp32/tests/Makefile.in`
- **Purpose**: Defines the Wine test module build inputs for `odbccp32` tests.
- **Important symbols/configuration**:
  - `TESTDLL = odbccp32.dll`: test target bound to the ODBC installer/configuration DLL.
  - `IMPORTS = odbccp32 advapi32`: links test binary against ODBC config APIs and registry/security Win32 APIs.
  - `SOURCES = misc.c odbccp32.rc`: test logic + resource/manifest embedding.
- **Dependencies**: Wine test framework build system, `odbccp32`, `advapi32`.
- **Integration role**: Entry point for compiling this test suite into Wine’s DLL test harness.
- **Risks**: Minimal; correctness depends on imported DLL behavior and runtime privileges.
- **Study notes**: Confirms this is an integration-style API/registry test, not isolated unit logic.

### FILE: `sources/gaming/wine/dlls/odbccp32/tests/misc.c`
- **Purpose**: Comprehensive behavioral test suite for ODBC installer/configuration APIs in `odbccp32` (ANSI + Unicode), especially registry-backed DSN/driver/translator operations.
- **Important symbols/configuration**:
  - Static registry paths:
    - `abcd_key = L"Software\\ODBC\\abcd.INI\\wineodbc"`
    - `abcdini_key = L"Software\\ODBC\\abcd.INI"`
  - Helper:
    - `check_error_()` / `check_error()` wrapper validates installer error stack via `SQLInstallerError`.
  - Test coverage functions:
    - `test_SQLConfigMode()`: validates `SQLSetConfigMode`/`SQLGetConfigMode` and invalid mode error semantics.
    - `test_SQLInstallerError()`: boundary checks for error index and null outputs.
    - `test_SQLInstallDriverManager()`: buffer-length contracts and privilege-sensitive outcomes.
    - `test_SQLWritePrivateProfileString()`, `test_SQLGetPrivateProfileString()`, `test_SQLGetPrivateProfileStringW()`: INI abstraction behavior, truncation semantics, null handling, DSN-mode routing (USER/SYSTEM/BOTH), and cleanup.
    - `test_SQLInstallDriverEx()`, `test_SQLInstallTranslatorEx()`: install/config/remove flows, parameter parsing, registry value verification.
    - `test_SQLGetInstalledDrivers()`: multi-string buffer formatting and size edge cases.
    - `test_SQLValidDSN()`, `test_SQLValidDSNW()`: DSN character and length validation.
    - `test_SQLConfigDataSource()`: add/remove DSN behavior, including `todo_wine` expectations.
    - `test_SQLWriteDSNToIni()`: DSN creation/removal across HKLM/HKCU and mode-specific behavior.
  - `START_TEST(misc)`: orchestrates all cases.
- **Dependencies**:
  - Headers/APIs: `wine/test.h`, `windef.h`, `winbase.h`, `winreg.h`, `odbcinst.h`.
  - Runtime APIs: `SQL*` installer/config APIs and Win32 registry (`RegOpenKeyEx*`, `RegQueryValueEx*`, `RegDeleteKey*`).
- **Integration role**: Acts as conformance/regression suite for Wine’s `odbccp32` implementation versus expected Windows-like behavior, including error codes and registry side effects.
- **Risks**:
  - Privilege-sensitive paths (`HKEY_LOCAL_MACHINE`) can skip or vary (`ODBC_ERROR_WRITING_SYSINFO_FAILED`).
  - Heavy reliance on registry state; failures can cascade if cleanup does not run.
  - `todo_wine` marks known divergence, so pass/fail interpretation requires Wine context.
  - Behavior is sensitive to config mode global state; tests restore mode, but interruptions could leak state.
- **Study notes**:
  - Good map of expected contract details: buffer semantics, double-NUL lists, truncation rules, DSN search precedence.
  - Useful for understanding where Wine intentionally differs or is incomplete (`todo_wine`, comments about uncertain MSDN edge cases).

### FILE: `sources/gaming/wine/dlls/odbccp32/tests/odbccp32.manifest`
- **Purpose**: Embedded application manifest for the test binary.
- **Important symbols/configuration**:
  - `assemblyIdentity`: `Wine.odbccp32.Test`, version `1.0.0.0`, `processorArchitecture="*"`.
  - `requestedExecutionLevel level="asInvoker"`: no elevation request.
- **Dependencies**: Win32 side-by-side manifest schema namespaces (`asm.v1`, `asm.v2`).
- **Integration role**: Controls runtime privilege model and identity metadata for test execution.
- **Risks**:
  - Since elevation is not requested, HKLM-writing tests may fail/skip under limited rights.
- **Study notes**: Explains why code includes explicit privilege-skip branches instead of assuming admin context.

### FILE: `sources/gaming/wine/dlls/odbccp32/tests/odbccp32.rc`
- **Purpose**: Resource script embedding the manifest into the test binary.
- **Important symbols/configuration**:
  - `#include "winuser.h"`
  - `/* @makedep: odbccp32.manifest */` build dependency hint.
  - `1 RT_MANIFEST odbccp32.manifest`: binds manifest as resource ID 1.
- **Dependencies**: Resource compiler, manifest file.
- **Integration role**: Ensures test executable runs with the intended manifest settings from `odbccp32.manifest`.
- **Risks**: If manifest embedding breaks, privilege/runtime behavior may differ from intended test assumptions.
- **Study notes**: Small but critical linkage point between build and runtime privilege semantics.


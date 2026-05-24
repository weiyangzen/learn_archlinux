# Research: sources/gaming/wine/dlls/setupapi/tests/coinst.spec

Source group: `group-019425-1b6b3cd921db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/setupapi/tests/Makefile.in`
- **Purpose:** Build config for `setupapi` test binaries in Wine’s test suite.
- **Important symbols/config:**
  - `TESTDLL = setupapi.dll` ties tests to SetupAPI behavior.
  - `IMPORTS = advapi32 cabinet crypt32 ole32 setupapi shell32 uuid user32 wintrust` shows broad Windows API surface under test.
  - `selfreg_IMPORTS = uuid advapi32 ole32` indicates a separate self-registration test module dependency set.
  - `SOURCES` includes `devinst.c` (major API behavior tests), plus parser/install/cabinet/stringtable/etc. test files.
- **Integration role:** Central manifest wiring all setupapi test source units into Wine test build.
- **Risks:** Missing/import mismatch here can silently drop test coverage or break linkage across many subsystems.

## `sources/gaming/wine/dlls/setupapi/tests/coinst.c`
- **Purpose:** Minimal fake class-installer / co-installer DLL used by tests to validate callback dispatch and error propagation.
- **Important symbols:**
  - Globals: `callback_count`, `last_message` (shared state observed by tests).
  - Class installer exports: `class_success`, `ClassInstall` (default entry), `class_default` (`ERROR_DI_DO_DEFAULT`), `class_error` (`0xdeadc0de`).
  - Co-installer exports: `co_success`, `CoDeviceInstall` (default entry), `co_error`.
- **Dependencies:** `setupapi.h` types (`DI_FUNCTION`, `SP_DEVINFO_DATA`, `COINSTALLER_CONTEXT_DATA`) and Win32 basics.
- **Integration role:** Loaded by `devinst.c` and bound via registry (`Installer32`, `CoDeviceInstallers`) to test `SetupDiCallClassInstaller` behavior.
- **Risks:** Global mutable state; assumes single-threaded/sequenced invocation in test flow.

## `sources/gaming/wine/dlls/setupapi/tests/coinst.spec`
- **Purpose:** Export table for the test DLL in `coinst.c`.
- **Important symbols/config:**
  - Exports callable entry points with stdcall signatures (`ClassInstall`, `CoDeviceInstall`, plus explicit variant functions).
  - Exports globals (`callback_count`, `last_message`) for direct inspection by the test harness.
- **Integration role:** Ensures Wine loader exposes exact function names/signatures expected by SetupAPI and test code.
- **Risks:** Signature/name drift here would break dynamic lookup and invalidate installer/co-installer path tests.

## `sources/gaming/wine/dlls/setupapi/tests/devinst.c`
- **Purpose:** Large, high-coverage conformance suite for SetupAPI/CfgMgr32 device installation flows, registry/property semantics, INF handling, class/co-installer dispatch, and driver store behavior.
- **Important symbols/config:**
  - Test GUIDs: `guid`, `guid2`, `iface_guid`, `iface_guid2` isolate test-created classes/interfaces.
  - Dynamic API pointers gate version-specific tests: `DriverStore*`, `SetupDi{Set,Get}DevicePropertyW`, `SetupQueryInfOriginalFileInformationA`, `SetupDiGetDevicePropertyKeys`.
  - `wow64` flag controls expected behavior and skips (`SetupDiCallClassInstaller` caveat on WoW64).
  - Arch macros (`MYEXT`, `WOWEXT`, `WRONGEXT`) drive INF section-resolution tests.
  - Certificate/signing helpers (`testsign_create_cert`, `testsign_sign`, catalog helpers) support signed INF/driver-store scenarios.
  - Cabinet/FCI helpers create test `.cab` payloads for installation paths.
- **Dependencies:**
  - Win32 APIs across setupapi/cfgmgr32/registry/crypto/catalog/signing/file I/O.
  - Wine test framework (`ok`, `todo_wine`, `win_skip`, context helpers).
  - Administrative HKLM/system-store access for many cases.
- **Integration role:**
  - Core behavioral oracle for Wine SetupAPI implementation.
  - Uses `coinst.dll` resource + exported counters to validate class installer and class co-installer callback contracts.
  - Exercises end-to-end paths: create/register/remove devices, interfaces, reg keys/properties, INF parsing/selection, driver list selection, OEM INF copy/uninstall, driver store add/find/delete.
- **Risks / fragility:**
  - High privilege and machine-state sensitivity: writes HKLM, cert stores (`root`, `trustedpublisher`), `C:\windows\inf`, `system32`, DriverStore.
  - OS-version divergence is explicit (`todo_wine`, `broken`, conditional expectations); behavior differs across Win7/Win10+/Server/WoW64.
  - Cleanup failure can leave residual devices/files/keys/certs and cause cascading test pollution.
  - Some paths are intentionally skipped/disabled due to hangs on specific Windows builds.
- **Study notes:**
  - Best read by test group: device list/info lifecycle, device/interface properties, registry keys, INF/class parsing, driver list/store, installer/co-installer dispatch.
  - `START_TEST(devinst)` is the execution map: confirms admin capability, runs broad API tests first, then signed-INF/driver-store tests guarded by cert creation.


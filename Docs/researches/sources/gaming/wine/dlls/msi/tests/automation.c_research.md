# Research: sources/gaming/wine/dlls/msi/tests/automation.c

Source group: `group-019105-cc18fc07911a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/msi/tests/automation.c`

- **Purpose:** End-to-end Wine MSI OLE automation conformance test for `WindowsInstaller.Installer` (`IDispatch`) behavior, including method/property invocation semantics, type coercion, exceptions, and install/session/database object models.
- **Core setup:** Builds a synthetic MSI (`winetest-automation.msi`) from inline `.idt` tables plus summary info (`summary_info[]`), then exercises automation APIs against both invalid and valid package paths.
- **Important symbols:**
  - `pInstaller` global `IDispatch*` root automation object.
  - `invoke()` generic late-bound helper (`GetIDsOfNames` + `Invoke` + result coercion + argument cleanup).
  - Wrappers like `Installer_OpenPackage`, `Session_PropertyGet`, `Database_OpenView`, `View_Fetch`, `Record_StringDataPut`, `SummaryInfo_PropertyGet`.
  - `ok_exception` validates COM exception payload (`excepinfo`) shape/content.
  - `test_dispid`, `test_dispatch`, `test_Installer`, `test_Installer_InstallProduct` are major coverage blocks.
- **Dependencies:** Win32 MSI APIs (`msi.h`, `msiquery.h`), COM/OLE (`oaidl.h`, `OleInitialize`, `IDispatch`), Wine test macros (`wine/test.h`), local helpers from `utils.h` (elevation restart, file creation, Program Files helpers).
- **Integration role:** Primary behavioral contract test between Wine’s MSI automation implementation and native Windows behavior; `todo_wine` markers document known deltas.
- **Risks/fragility:**
  - Requires elevation for full install/cleanup paths; touches HKLM/HKCU and Program Files.
  - OS/version/WOW64 differences explicitly handled but still a flake surface (registry view, enum order, exception differences).
  - Large side-effect cleanup logic is critical; partial failures can pollute machine state.
  - Contains compatibility quirks and intentional odd test inputs (e.g., malformed variants) that are easy to misread as bugs.
- **Study notes:** Read as layered architecture: dataset construction → COM dispatch harness → object-specific wrappers → scenario tests (session/db/summary/registry/install). This file is also a good reference for expected MSI automation DISPIDs and error codes.

---

### FILE: `sources/gaming/wine/dlls/msi/tests/custom.c`

- **Purpose:** Test DLL for MSI **type 1 custom actions**; runs inside installer context and reports assertions back via `MsiProcessMessage(INSTALLMESSAGE_USER, ...)`.
- **Core harness:** `ok_()` creates MSI records carrying assertion metadata; `todo_wine` state machine mirrors Wine test semantics inside a custom-action DLL.
- **Important symbols:**
  - `main_test()` orchestrates API-focused tests (`test_props`, `test_db`, `test_targetpath`, `test_costs`, etc.).
  - `test_retval()` returns configurable status via `TEST_RETVAL` property.
  - `da_immediate()` / `da_deferred()` validate immediate vs deferred CA context/property visibility/modes.
  - `process1`/`process2`, `async1`/`async2` validate process isolation and async CA behavior.
  - Large set of `*_present` / `*_absent` exports check install side effects (files, services, ODBC drivers, COM/class keys, product registration, env vars, INI, typelib, MIME, etc.).
- **Dependencies:** MSI C APIs, Win32 registry/service/file APIs, shell path APIs (`SHGetFolderPath`), ODBC (`SQLGetInstalledDrivers`), COM (`msxml` class creation, typelib loading).
- **Integration role:** Acts as executable probe logic called by MSI packages in the test suite; verifies runtime behavior impossible to assert from outside installer process alone.
- **Risks/fragility:**
  - Heavy machine-state dependence (services like Spooler, HKLM/HKCR keys, Program Files writes, ODBC setup).
  - WOW64 registry-view assumptions (`KEY_WOW64_*`) can vary by host.
  - Named global events in async tests can collide if tests run concurrently.
  - Several assertions intentionally encode Windows quirks (notably A/W size semantics in CA RPC path), so refactors must preserve those expectations.
- **Study notes:** Naming is systematic: `test_*` functions validate MSI API contracts; exported `*_present/*_absent` functions are post-action state verifiers. Keep this mental split when tracing failures.

---

### FILE: `sources/gaming/wine/dlls/msi/tests/custom.spec`

- **Purpose:** Export map for the custom-action test DLL; exposes `stdcall` entry points consumed by MSI custom action definitions.
- **Important symbols/config:** One line per exported function (e.g., `main_test`, `da_immediate`, `da_deferred`, `*_present`, `*_absent`), each taking `long` (MSI handle).
- **Dependencies:** Must stay synchronized with function names/signatures implemented in `custom.c`; MSI engine resolves these exports at runtime.
- **Integration role:** Binding contract between MSI tables/custom action declarations and test DLL code.
- **Risks:** Any drift (missing export, renamed symbol, signature mismatch) causes runtime CA load/invocation failures that can look like installer logic bugs.
- **Study notes:** Treat this as authoritative surface area of the DLL. When adding/removing CA tests, update `custom.c` and `custom.spec` together.


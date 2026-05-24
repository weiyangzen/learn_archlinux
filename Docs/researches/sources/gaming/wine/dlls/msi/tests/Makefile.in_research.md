# Research: sources/gaming/wine/dlls/msi/tests/Makefile.in

Source group: `group-019104-4e0460d94567`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msi/tests/Makefile.in`

- **Purpose**
  - Build definition for the `msi` Wine test module (`TESTDLL = msi.dll`) and its test sources.
- **Important symbols/config**
  - `IMPORTS`: links test DLL against MSI-related runtime deps (`msi`, `cabinet`, `shell32`, `ole32`, `advapi32`, `odbccp32`, etc.).
  - `custom_IMPORTS`: separate import list for the custom action helper binary used by tests.
  - `SOURCES`: includes major test units plus helper binary specs/resources (`custom.spec`, `selfreg.spec`, `typelib.idl`).
- **Dependencies**
  - MSI APIs and many Win32 subsystems (registry/service/shell/ODBC/COM), reflected by import libs.
- **Integration role**
  - Wires together all MSI action-focused tests and helper artifacts consumed at runtime by `action.c`.
- **Risks / notes**
  - Import list indicates broad system-touching behavior; test execution environment must provide these DLL APIs.

## `sources/gaming/wine/dlls/msi/tests/action.c`

- **Purpose**
  - Large end-to-end conformance suite for **MSI standard actions** in Wine, validating install/uninstall behavior across filesystem, registry, services, ODBC, typelibs, fonts, shortcuts, ProgID/class/extension/MIME, assemblies, and source publishing.

- **Important symbols/configuration**
  - Core globals: `msifile = "msitest.msi"`, `is_wow64`, `is_64bit`, `MEDIA_SIZE`.
  - Massive static MSI table payloads (`*_dat`) model synthetic packages for specific actions.
  - Scenario table bundles (`env_tables`, `pp_tables`, `wrv_tables`, `pa_tables`, etc.) select table combinations per test.
  - Registry assertion helpers: `check_reg_*` + macros (`CHECK_REG_STR`, `CHECK_REG_MULTI`, `CHECK_REG_DWORD`, todo variants).
  - Environment/setup helpers: `create_test_files`, `delete_test_files`, `delete_pfmsitest_files`, `extract_resource`, `get_estimated_size`.
  - Elevation flow: `restart_as_admin_elevated()` relaunches with linked admin token if available.

- **Dependencies**
  - Win32/MSI headers (`msiquery.h`, `msi.h`, `msidefs.h`) and APIs (`MsiInstallProductA`, query APIs, source list APIs).
  - Registry APIs (`Reg*`), service control APIs (`OpenSCManager`, `CreateService`, `ControlService`), shell file ops, ODBC (`SQLGetInstalledDrivers`), COM typelibs (`LoadRegTypeLib`), SID/token APIs.
  - Wine test harness (`wine/test.h`) + local helpers (`utils.h`, `typelib.h`).

- **Integration role in suite**
  - `START_TEST(action)` is orchestration entry:
    - ensures elevation,
    - moves to temp directory,
    - initializes system/user directory globals,
    - enables MSI logging,
    - runs all `test_*` functions serially.
  - Works with companion test artifacts (`custom.dll`, `selfreg.dll`, typelib resource) to verify immediate vs deferred custom action timing and registration side effects.

- **Risk areas / behavioral caveats**
  - **High system side effects**: touches HKLM/HKCR/HKCU, service manager (`Spooler`, test services), ODBC driver registry, font registry, COM registration.
  - **Privilege sensitivity**: many tests skip/fail without admin/elevation.
  - **Architecture variance**: explicit WOW64/64-bit branching (`KEY_WOW64_*`, `Wow6432Node`, x64 package template paths).
  - **Version variance**: guarded branches for old installer behavior and Windows-version quirks (`todo_wine`, `win_skip`).
  - **Time/nondeterminism**: `InstallDate` day rollover handling; `LocalPackage` path treated as nondeterministic and removed before checks.
  - **Cleanup fragility**: tests aggressively delete values/keys/files; failed mid-run can leave residue.

- **Study notes**
  - Fastest way to understand coverage is by **prefix mapping**:
    - `pp*` publish/register product, `wrv*` registry values, `env*` env vars, `sds/sis/sss` services, `odbc*`, `tl*`, `rci/rei/rpi/rmi` COM/file-association families, `pa*` assemblies.
  - `CustomAction` tables (`Type=1` immediate, `Type=1025` deferred) paired with `custom.dll` targets are key for sequencing assertions.
  - Many expected installer key names use MSI “packed GUID” forms; this file is a good reference for expected key layout under `Installer\\UserData` / `Installer\\Products` / `Installer\\UpgradeCodes`.


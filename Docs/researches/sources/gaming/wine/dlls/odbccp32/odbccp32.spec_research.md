# Research: sources/gaming/wine/dlls/odbccp32/odbccp32.spec

Source group: `group-019278-3a20139a31f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/odbccp32/Makefile.in`
- **Purpose:** Builds Wine’s `odbccp32.dll` (ODBC installer/configuration library shim).
- **Important configuration:** `MODULE = odbccp32.dll`, `IMPORTLIB = odbccp32`, single translation unit `odbccp32.c`.
- **Dependencies:** Declares `IMPORTS = uuid advapi32`; `advapi32` is critical for registry operations used heavily in implementation.
- **Integration role:** This is the build wiring that turns ODBC installer API implementations into a DLL exported via the `.spec` file.
- **Risks:** Single-source compilation means all behavior (implemented + stubbed APIs) ships together; regressions in `odbccp32.c` affect entire module surface.
- **Study notes:** Cross-check this file with `odbccp32.spec` to understand ABI/export surface versus actual implemented behavior.

## `sources/gaming/wine/dlls/odbccp32/odbccp32.c`
- **Purpose:** Implements much of the Win32 ODBC installer/config APIs (`SQLInstall*`, `SQLConfig*`, DSN/profile helpers), with many APIs still stubbed.
- **Important symbols/configuration:** Global `config_mode` (`ODBC_BOTH_DSN` default, process-wide) controls HKCU/HKLM routing; global installer error stack (`num_errors`, `error_code[8]`, `error_msg[8]`) populated via `push_error()` and read through `SQLInstallerError/W`.
- **Dependencies:** Heavy use of Win32 registry APIs (`RegOpenKey*`, `RegCreateKey*`, `RegGetValue*`, `RegSetValueEx*`, `RegDelete*`), DLL loading (`LoadLibraryExW`, `GetProcAddress`, `FreeLibrary`) to call driver setup entry points (`ConfigDSN/W`, `ConfigDriver/W`), and ANSI/Wide conversions (`MultiByteToWideChar`, `WideCharToMultiByte`).
- **Integration role:** Acts as Wine’s compatibility layer between ODBC installer callers and registry-based driver/DSN metadata; delegates driver-specific configuration to driver-provided setup DLLs located from `HKLM\Software\ODBC\ODBCINST.INI\<driver>\Setup`.
- **Risks:** `config_mode` and error stack are global and not thread-safe; broad ANSI/Unicode conversion paths and multi-string handling are easy truncation/error points; many APIs return `ERROR_CALL_NOT_IMPLEMENTED`, so app compatibility is partial.
- **Code-quality risk spots:** `SQLWriteDSNToIniW()` appears to write `"driver"` using `sources` after `RegCloseKey(sources)` (likely wrong handle; expected DSN key handle), and `RegCloseKey(hkey)` is called in some “probe open” branches even when open may fail, which is fragile.
- **Study notes:** Focus on call chains `SQLConfigDataSource* -> load_config_driver -> ConfigDSN/W`; registry schema expectations under `ODBCINST.INI` and `ODBC.INI`; and behavior differences between A/W wrappers and core W implementations.

## `sources/gaming/wine/dlls/odbccp32/odbccp32.spec`
- **Purpose:** Defines exported `odbccp32.dll` ABI: ordinals, calling convention, ANSI/Wide variants, and stub markers.
- **Important symbols/configuration:** Exports core ODBC installer APIs (`SQLInstallDriver*`, `SQLConfigDataSource*`, `SQLWriteDSNToIni*`, `SQLInstallerError*`, etc.); several entries explicitly `stub` (`SQLCreateDataSourceEx`, `SelectTransDlg`, `SQLLoadDriverListBox`, `SQLLoadDataSourcesListBox`).
- **Dependencies:** Tightly coupled to function names/signatures implemented in `odbccp32.c`; mismatch here would break runtime linking.
- **Integration role:** ABI contract for Wine loader and Windows applications expecting native `odbccp32` exports by ordinal/name.
- **Risks:** Large export surface with mixed implemented/stubbed functions can cause runtime feature gaps; ordinal stability is critical for compatibility.
- **Study notes:** Use this as the authoritative checklist for implementation completeness and for prioritizing which stubs most impact target apps.


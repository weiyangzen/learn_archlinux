# Research: sources/gaming/wine/programs/regsvr32/regsvr32.manifest

Source group: `group-020405-0b81468d307a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/regsvr32/Makefile.in`
- **Purpose:** Build definition for Wine’s `regsvr32.exe` utility.
- **Important symbols/configuration:**
  - `MODULE = regsvr32.exe`
  - `IMPORTS = ole32 user32 kernelbase`
  - `EXTRADLLFLAGS = -mwindows -municode` (GUI subsystem + Unicode entrypoint)
  - Version metadata via `VER_FILEDESCRIPTION_STR` and `VER_PRODUCTVERSION`.
  - `SOURCES` ties together C logic, manpage template, and resources.
- **Dependencies:** Links against COM/Win32 user/kernel APIs used by runtime code.
- **Integration role:** Declares how this tool is built within Wine’s `programs` tree and which artifacts are packaged.
- **Risks:** Wrong import list or flags would break runtime behavior (e.g., message/UI path, COM calls).
- **Study notes:** This file is the quickest map of binary identity + linkage assumptions before reading implementation.

### `sources/gaming/wine/programs/regsvr32/regsvr32.c`
- **Purpose:** Implements command-line DLL registration/unregistration/install flow compatible with Windows `regsvr32`.
- **Important symbols/configuration:**
  - Function-pointer typedefs: `DLLREGISTER`, `DLLUNREGISTER`, `DLLINSTALL`.
  - Global `Silent` controls console/log vs `MessageBoxW` output.
  - Core functions: `LoadProc`, `RegisterDll`, `UnregisterDll`, `InstallDll`, `parse_command_line`, `wmain`.
  - Cross-arch retry path: `reexec_self(machine)` on first DLL `ERROR_BAD_EXE_FORMAT`.
- **Dependencies:**
  - Win32 APIs (`LoadLibraryExW`, `GetProcAddress`, `CreateProcessW`, `MessageBoxW`, locale/thread APIs).
  - NTDLL/internal-ish interfaces (`NtQuerySystemInformationEx`, `RtlImageNtHeader`) for machine-type re-exec.
  - COM init lifecycle via `OleInitialize`/`OleUninitialize`.
  - Resource strings from `regsvr32.rc` via `LoadStringW`.
- **Integration role:** Runtime engine for the executable; binds CLI flags to exported DLL entrypoints (`DllRegisterServer`, `DllUnregisterServer`, `DllInstall`).
- **Risks:**
  - Failure paths in `RegisterDll`/`UnregisterDll`/`InstallDll` return before `FreeLibrary`, causing per-failure module leaks.
  - `OleUninitialize()` is skipped on early `return` paths; usually harmless at process exit but structurally inconsistent.
  - `reexec_self` has minimal error checking (`NtQuerySystemInformationEx`, attribute-list sizing, path concatenation bounds).
  - Behavioral nuance: `/u /i` maps to `DllInstall(FALSE, ...)` (uninstall mode), not a separate `DllUninstall` export.
- **Study notes:** Most compatibility logic is in argument parsing and “first DLL” architecture fallback; start there for behavior diffs vs native Windows.

### `sources/gaming/wine/programs/regsvr32/regsvr32.h`
- **Purpose:** Shared constants for exit codes and localized string resource IDs.
- **Important symbols/configuration:**
  - Exit codes: `INVALID_ARG`, `LOADLIBRARY_FAILED`, `GETPROCADDRESS_FAILED`, `DLLSERVER_FAILED`.
  - String IDs: `STRING_HEADER` through `STRING_UNINSTALL_SUCCESSFUL`.
- **Dependencies:** Included by both C source and `.rc` to keep message IDs synchronized.
- **Integration role:** Contract layer between runtime logic and resource table.
- **Risks:** ID drift would break message lookup or produce wrong diagnostics.
- **Study notes:** Use this as canonical mapping for return-code semantics and message intent.

### `sources/gaming/wine/programs/regsvr32/regsvr32.man.in`
- **Purpose:** Manpage template documenting CLI behavior for Unix/Wine environments.
- **Important symbols/configuration:**
  - Synopsis/options for `/u`, `/s`, `/i[:cmdline]`, `/n`.
  - States compatibility intent with Microsoft `regsvr32`.
  - Includes Wine bug-report/support links.
- **Dependencies:** Processed with `@PACKAGE_STRING@` substitution during build.
- **Integration role:** User-facing documentation shipped with Wine programs.
- **Risks:** Potential doc/implementation mismatch (text says `/u` + `/i` “calls DllUninstall”; code uses `DllInstall(FALSE, ...)`).
- **Study notes:** Good for expected UX and option contracts; verify edge cases against `wmain`.

### `sources/gaming/wine/programs/regsvr32/regsvr32.manifest`
- **Purpose:** Application manifest for the executable.
- **Important symbols/configuration:**
  - `assemblyIdentity` name `Wine.Regsvr32`.
  - Common Controls v6 dependency (`Microsoft.Windows.Common-Controls`).
- **Dependencies:** Manifest consumed by loader/resource system; embedded via `.rc`.
- **Integration role:** Enables modern common-controls context and formal assembly identity.
- **Risks:** If missing/malformed, visual/style behavior may differ and compatibility can regress in UI paths.
- **Study notes:** Minimal but standard Wine program manifest; mostly infrastructure-level metadata.

### `sources/gaming/wine/programs/regsvr32/regsvr32.rc`
- **Purpose:** Defines localized string resources and embeds manifest resource.
- **Important symbols/configuration:**
  - `STRINGTABLE` entries for all status/error/usage messages.
  - Language blocks: English defaults + neutral section.
  - Manifest embedding: `1 RT_MANIFEST regsvr32.manifest`.
- **Dependencies:** Includes `regsvr32.h` for ID alignment; consumed by `output_write()` in C code.
- **Integration role:** Centralizes user-visible text and resource packaging for the executable.
- **Risks:**
  - Format-string placeholders (`%1`, `%2`, `%1!S!`) must match `FormatMessageW` arguments.
  - English-only table may limit localization unless translated resources exist elsewhere.
- **Study notes:** Resource text reveals intended exact UX/error phrasing and helps validate parser/return-path behavior quickly.


# Research: sources/gaming/wine/dlls/advpack/advpack_private.h

Source group: `group-018429-9049e8113b6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/advpack/Makefile.in`
- **Purpose:** Build definition for `advpack.dll` in Wine.
- **Important config:** `MODULE=advpack.dll`, `IMPORTLIB=advpack`, source split across `advpack.c`, `files.c`, `install.c`, `reg.c`.
- **Dependencies declared:** `ole32`, `setupapi`, `version`, `advapi32` (matches COM init, INF/setup operations, version querying, registry/security work).
- **Integration role:** Top-level module wiring; confirms advpack is implemented as one DLL with multiple functional slices.
- **Risks:** Import list is minimal; any future symbol use outside these DLLs can silently break link/runtime if not reflected.
- **Study notes:** Use this file to quickly map which C unit likely owns which exported APIs before deep reading.

### FILE: `sources/gaming/wine/dlls/advpack/advpack.c`
- **Purpose:** Core advpack entrypoints for INF engine open/close, INF string translation, per-user stub setup, OCX registration wrappers, reboot/admin helpers.
- **Important symbols/configuration:** `set_ldids()`, `get_dest_dir()`, `strip_quotes()`, `setup_key` (`Active Setup\\Installed Components`), `OpenINFEngine*`, `TranslateInfString*`, `SetPerUserSecValues*`, `UserInstStubWrapper*`.
- **Dependencies:** Heavy `setupapi` use (`SetupOpenInfFileW`, `SetupGetLineTextW`, `SetupSetDirectoryIdW`), registry APIs, token/SID APIs, and helper hooks from `advpack_private.h` (`get_parameter`, `launch_exe`).
- **Integration role:** Provides reusable INF-handle translation path (`OpenINFEngine` + `TranslateInfStringEx`) and per-user Active Setup registry writes consumed by installer flows.
- **Risks:** Multiple stubs (`NeedReboot*`, `RebootCheckOnInstallW`, `UserUnInstStubWrapperW`) return non-native behavior; `RegisterOCX`/`do_ocx_reg` ignore documented flags (`DllInstall` path not implemented); error mapping is sometimes coarse.
- **Study notes:** `set_ldids()` is key for INF macro expansion correctness and is reused across open/install paths; understanding its parsing assumptions is central to debugging INF behavior.

### FILE: `sources/gaming/wine/dlls/advpack/advpack.spec`
- **Purpose:** Export table and calling conventions for advpack public API surface.
- **Important symbols/configuration:** Declares stdcall exports for file, INF, registry, cab, OCX, per-user stub, and backup/restore APIs; many undecorated names alias to `A` variants.
- **Dependencies:** Tightly coupled to implementations across the four C units and to `advpub.h` ABI expectations.
- **Integration role:** ABI contract layer between Wine advpack and Windows callers; determines symbol visibility and ANSI/Unicode routing.
- **Risks:** Spec can expose functions that are stubbed/incomplete in code, creating compatibility gaps despite successful symbol resolution.
- **Study notes:** Use alongside code to identify “implemented vs exported” deltas; it is the authoritative exported-function checklist.

### FILE: `sources/gaming/wine/dlls/advpack/advpack_private.h`
- **Purpose:** Internal cross-file helper declarations and small utility conversion helper.
- **Important symbols/configuration:** `do_ocx_reg`, `get_parameter`, `set_ldids`, `launch_exe`, inline `strdupWtoA`.
- **Dependencies:** Pulls Win32 types and codepage conversion (`WideCharToMultiByte`).
- **Integration role:** Contract between `advpack.c`, `files.c`, and `install.c`; keeps parsing/process-launch logic shared.
- **Risks:** Inline `strdupWtoA` allocates without caller-size guard beyond API return; callers must handle `NULL` on OOM consistently.
- **Study notes:** This header is the quickest map of non-exported “glue” functions and where cross-unit coupling exists.

### FILE: `sources/gaming/wine/dlls/advpack/files.c`
- **Purpose:** File-oriented advpack APIs: backup-entry INI edits, file install queue copy, recursive deletion, cab extraction, version metadata read.
- **Important symbols/configuration:** `AddDelBackupEntry*`, `AdvInstallFile*`, `DelNode*`, `ExtractFiles*`, `GetVersionFromFileEx*`; extraction uses copied `SESSION/FILELIST` model and dynamic `cabinet.dll` `Extract` lookup.
- **Dependencies:** `setupapi` queue APIs, Win32 file APIs, `cabinet.dll`, version APIs (`GetFileVersionInfo*`, `VerQueryValueW`), shared parser `get_parameter`.
- **Integration role:** Supplies core file/cab primitives used directly by installers (`ExecuteCabW` path in `install.c`) and by legacy callers expecting advpack backup semantics.
- **Risks:** Several unimplemented stubs (`FileSaveRestore*`, `FileSaveRestoreOnINF*`); `AdvInstallFileW` assumes drive-root style source path (`ROOT_LENGTH=3`); `DelNodeW` intentionally skips safety checks against dangerous directories.
- **Study notes:** `ExtractFilesW` is intentionally W->A bridge because cabinet extraction backend is ANSI; version query fallback copies target file into Windows temp path when direct version lookup fails.

### FILE: `sources/gaming/wine/dlls/advpack/install.c`
- **Purpose:** INF/cab installation orchestration: parse command lines, initialize install context, run SetupAPI install passes, execute advanced INF actions.
- **Important symbols/configuration:** `ADVInfo` context, `install_init()`, `spapi_install()`, `adv_install()`, callbacks (`RunPre/PostSetupCommands`, `RegisterOCXs`, `PerUserInstall`, `DelDirs`), entrypoints `RunSetupCommand*`, `LaunchINFSection*`, `ExecuteCab*`, `DoInfInstall`.
- **Dependencies:** `setupapi`, `ole32` (OCX registration phase), shared helpers (`set_ldids`, `get_parameter`, `launch_exe`), and file APIs (`ExtractFilesW`).
- **Integration role:** Central execution engine tying together INF parsing, file/registry install, OCX registration, per-user Active Setup setup, and command execution.
- **Risks:** `launch_exe` passes writable command line requirement via cast (`CreateProcessW` may modify buffer); reboot semantics largely not implemented; `install_release()` is called unconditionally by callers and assumes context is fully initialized.
- **Study notes:** Flow is two-phase: SetupAPI install first (`SPINST_FILES`, then INI/REG/REGSVR), then “advanced INF” custom sections. Debugging should follow that order.

### FILE: `sources/gaming/wine/dlls/advpack/reg.c`
- **Purpose:** Registry-install and registry-backup API surface, especially `RegInstall*` based on embedded `REGINST` resource.
- **Important symbols/configuration:** temp ini creation (`create_tmp_ini_file`), predefined string injection (`_MOD_PATH`, `_SYS_MOD_PATH`), ANSI/Wide string-table conversion, `RegInstallW` -> `ExecuteCabW`.
- **Dependencies:** Win32 resource APIs, INI profile APIs, temp file APIs, `ExecuteCabW` from install layer, Unicode conversion APIs.
- **Integration role:** Bridges module-embedded install script resources into the same cab/INF execution pipeline used elsewhere.
- **Risks:** Most backup/restore APIs are stubs (`RegRestoreAll*`, `RegSaveRestore*`, `RegSaveRestoreOnINF*`); limited `_SYS_MOD_PATH` handling noted by FIXME; string conversion helpers have minimal allocation-failure handling.
- **Study notes:** `RegInstallW` is the meaningful implemented path here; the rest of the registry APIs are mostly placeholders for compatibility.


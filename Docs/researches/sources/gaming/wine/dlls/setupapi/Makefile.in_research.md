# Research: sources/gaming/wine/dlls/setupapi/Makefile.in

Source group: `group-019422-6152ecc43f9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/setupapi/Makefile.in`

**Purpose**
- Build definition for Wine’s `setupapi.dll` module and its import library.

**Important symbols/config**
- `EXTRADEFS = -D_SETUPAPI_`: enables setupapi-specific conditional compilation.
- `MODULE = setupapi.dll`, `IMPORTLIB = setupapi`.
- `IMPORTS`: core runtime dependencies (`cfgmgr32`, `uuid`, `advapi32`, `rpcrt4`, `kernelbase`).
- `DELAYIMPORTS`: lazily-loaded optional/UI/security pieces (`cabinet`, `shell32`, `wintrust`, `ole32`, `comdlg32`, `user32`).
- `SOURCES`: composition of DLL functionality (`devinst.c`, `dialog.c`, `dirid.c`, `diskspace.c`, etc.).

**Dependencies / integration role**
- Defines link-time contract for all setupapi source units.
- Delay-load choices suggest startup footprint optimization and optional-path behavior.

**Risks / study notes**
- Any missing API from listed imports breaks runtime behavior in broad installer/device flows.
- `SOURCES` list is a map for functional ownership; useful as entry index for deeper tracing.

---

## FILE: `sources/gaming/wine/dlls/setupapi/devinst.c`

**Purpose**
- Core SetupAPI device installer implementation: device sets, device/interface enumeration, registry-backed properties, driver selection/install, class installer dispatch, INF/driver store operations.

**Important symbols/config**
- Platform extension constants: `NtPlatformExtension` (`.NTx86`, `.NTamd64`, `.NTarm`, `.NTarm64`) used in section resolution.
- Registry roots: `ControlClass`, `DeviceClasses`, `Enum`.
- Core structs:
- `DeviceInfoSet` (magic-validated handle wrapper, class filter, device list).
- `device` (instance state, registry key, phantom/removed flags, interfaces, selected driver, install params).
- `device_iface` (symlink/refstr/class and registry keys).
- `driver` (rank, INF path, manufacturer/section metadata).
- Property mapping: `PropertyMap[]` bridges `SPDRP_*` to registry names/types; devprop translation handled in `get_device_property()` / `set_device_reg_property()`.
- Driver package helper model: `struct driver_package` + parse/copy/delete functions for store and OEM INF flows.

**Dependencies**
- Heavy Win32 + cfgmgr32 + SCM + registry + setupx APIs:
- `CM_*` class/device enumeration and class property retrieval.
- `Reg*` for persistent device/interface state.
- `Setup*` INF parsing/install/file queue APIs.
- `CryptCAT*` for catalog handling.
- `LoadLibraryExW`/`GetProcAddress` for class/co-installer callbacks.

**Integration role**
- Central coordinator for SetupAPI behavior exposed to callers:
- Device list lifecycle (`SetupDiCreateDeviceInfoListExW`, `SetupDiDestroyDeviceInfoList`).
- Enumeration (`SetupDiGetClassDevsExW`, interfaces/devices).
- Registry/property APIs (`SetupDiGet/SetDevicePropertyW`, interface property APIs).
- Driver pipeline (`BuildDriverInfoList` → `SelectBestCompatDrv` → install files/interfaces/device).
- Installer callback routing (`SetupDiCallClassInstaller` default DIF dispatch).
- Driver store/OEM INF APIs (`SetupCopyOEMInf*`, `SetupUninstallOEMInf*`, `DriverStore*`).

**Risks**
- Many `FIXME`/partial behaviors: remote machine access unsupported; several DIF handlers unimplemented; class install path marked incomplete.
- Global/static mutable state and registry-heavy logic are not obviously synchronized.
- Memory/error-path complexity is high (manual allocations, many early returns) and prone to leaks or inconsistent `LastError` if modified carelessly.
- Security/compat risk zones: dynamic co-installer loading, service control/start, driver store file comparisons and deletes.

**Study notes**
- Best entry path for install flow: `SetupDiBuildDriverInfoList` → `SetupDiSelectBestCompatDrv` → `SetupDiInstallDevice`.
- For interface behavior, follow `SETUPDI_CreateDeviceInterface()` and `SetupDiGetDeviceInterfaceDetail*()`.
- For property model, trace default DEVPKEY handling before registry fallback.
- For driver store logic, read `parse_inf()` + `driver_package_install_to_store()` + `copy_inf()` together as one subsystem.

---

## FILE: `sources/gaming/wine/dlls/setupapi/dialog.c`

**Purpose**
- Implements SetupAPI disk-prompt UI (`SetupPromptForDiskA/W`) and dialog event handling.

**Important symbols/config**
- `struct promptdisk_params`: normalized input/output state passed through dialog.
- Core helpers:
- `promptdisk_init()` populates title/text/path and style-dependent UI.
- `promptdisk_ok()` validates/copies selected path and returns `DPROMPT_*` result codes.
- `promptdisk_browse()` uses `GetOpenFileNameW` to choose file then writes directory back.
- `promptdisk_proc()` dispatches `WM_INITDIALOG`/`WM_COMMAND`.
- `SetupPromptForDiskW()` supports `IDF_CHECKFIRST` fast path (skip dialog if source already has file).

**Dependencies**
- `user32` dialog APIs, `commdlg` file picker, localized resources (`LoadStringW`, dialog/template IDs from setupapi resources).

**Integration role**
- User-facing fallback in file-copy/install workflows when source media path is needed.

**Risks**
- Path buffer sizing is strict; callers may get `DPROMPT_BUFFERTOOSMALL`.
- `TagFile` is stored but not used in this code path.
- ANSI wrapper uses fixed `MAX_PATH` temp buffer; long paths are constrained.

**Study notes**
- Behavior split: pre-check path (`IDF_CHECKFIRST`) vs modal dialog flow.
- Return codes are SetupAPI prompt codes, not plain Win32 BOOL semantics.

---

## FILE: `sources/gaming/wine/dlls/setupapi/dirid.c`

**Purpose**
- Resolves SetupAPI directory IDs (`DIRID_*`, CSIDL-based ranges, printer-specific IDs, user-defined IDs) into filesystem paths.

**Important symbols/config**
- Ranges:
- System dirids up to `DIRID_PRINTPROCESSOR`.
- CSIDL dirids `0x4000..0x403f`.
- Printer dirids `66000..66004`.
- Caches:
- `system_dirids[]`, `csidl_dirids[]`, `printer_dirids[]`.
- Dynamic user mapping: `user_dirids` with `SetupSetDirectoryIdA/W`.
- `DIRID_get_string()` is central resolver; lazily initializes cached strings.

**Dependencies**
- Shell folder resolution (`SHGetSpecialFolderPathW`), environment (`USERPROFILE`), Windows/System directory APIs.

**Integration role**
- Shared path translation service for INF-driven install/copy operations elsewhere in setupapi.

**Risks**
- Uses process-global mutable caches without visible synchronization.
- Several placeholders/`FIXME` defaults map to `C:\` or `unknown`, which may diverge from native edge behavior.
- Lifetime is effectively process-long; no cleanup for cached system/printer/csidl strings.

**Study notes**
- Distinguish persistent caches vs user overrides (`SetupSetDirectoryId*` reset when `id==0`).
- Printer environment suffix (`w32x86`/`x64`/`arm`/`arm64`) is compile-target dependent.

---

## FILE: `sources/gaming/wine/dlls/setupapi/diskspace.c`

**Purpose**
- Implements SetupAPI disk space list accounting: create/duplicate/destroy list, add file operations, query per-drive required space.

**Important symbols/config**
- Data model:
- `disk_space_list` with flags/files/count/capacity.
- per-file record: absolute `path`, aligned `size`, `op` (`FILEOP_COPY`/`FILEOP_DELETE`).
- Public APIs:
- `SetupCreateDiskSpaceList*`, `SetupDuplicateDiskSpaceList*`, `SetupDestroyDiskSpaceList`.
- `SetupAddToDiskSpaceList*`, `SetupQuerySpaceRequiredOnDrive*`.
- `SPDSL_IGNORE_DISK` alters behavior by skipping existing-file size subtraction.
- Size alignment via `get_aligned_size()` to 4KB boundaries.

**Dependencies**
- Basic filesystem/path APIs (`GetFullPathNameW`, `GetFileAttributesExW`), char conversion in ANSI wrappers.
- Reuses shared `array_reserve()` allocator helper (from setupapi private utilities).

**Integration role**
- Provides planning/estimation backend for installation copy/delete operations before commit.

**Risks**
- `SetupAddInstallSectionToDiskSpaceListA` is stubbed (`FIXME`, always `TRUE`) -> incomplete behavior for INF section-driven estimation.
- Validation is strict (drive format, full path assumptions); unusual path forms may fail.
- No explicit handle/magic validation beyond pointer null checks in some APIs.

**Study notes**
- Query succeeds only if at least one tracked file matches requested drive; otherwise `ERROR_INVALID_DRIVE`.
- Existing-file subtraction can make net size smaller, matching “replace” semantics.


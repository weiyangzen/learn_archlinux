# Research: sources/gaming/wine/dlls/setupapi/tests/setupapi.manifest

Source group: `group-019426-77263b2e6e3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/setupapi/tests/dialog.c`
- **Purpose:** Verifies `SetupPromptForDiskA/W` behavior when `IDF_CHECKFIRST` finds `kernel32.dll` in system dir without UI.
- **Important symbols/config:** `test_SetupPromptForDiskA/W`, constants `DPROMPT_SUCCESS`, `DPROMPT_BUFFERTOOSMALL`, buffer length edge cases (`NULL/0`, exact, short by 1).
- **Dependencies:** Win32 directory/string APIs (`GetSystemDirectory*`, `lstrlen*`, `strcmp/lstrcmpW`) and SetupAPI.
- **Integration role:** Locks in ANSI/Unicode parity and output-length contract used by installer flows that probe source paths.
- **Risks:** Assumes `kernel32.dll` exists in reported system directory; environment oddities could cause brittle failures.
- **Study notes:** Good minimal reference for “required size includes NUL terminator” semantics.

## `sources/gaming/wine/dlls/setupapi/tests/diskspace.c`
- **Purpose:** Broad validation of disk-space-list APIs: creation, duplication, drive queries, file op accounting, and drive enumeration.
- **Important symbols/config:**  
  - Handles: `HDSKSPC` via `SetupCreateDiskSpaceList*`, `SetupDuplicateDiskSpaceList*`, `SetupDestroyDiskSpaceList`.
  - Flags/errors: `SPDSL_IGNORE_DISK`, `ERROR_INVALID_PARAMETER/HANDLE/DRIVE`, `ERROR_INSUFFICIENT_BUFFER`.
  - Ops: `SetupAddToDiskSpaceListA(..., FILEOP_COPY/DELETE, ...)`, `SetupQuerySpaceRequiredOnDrive*`, `SetupQueryDrivesInDiskSpaceList*`.
  - Uses `broken()` / `todo_wine` for historical/native divergence.
- **Dependencies:** SetupAPI + filesystem APIs (`CreateFile`, temp paths, delete).
- **Integration role:** Defines expected accounting behavior (cluster-rounding effects, copy/delete interactions, per-drive aggregation) for installer planning logic.
- **Risks:** Heavily OS-version-sensitive; many expected divergences. Tests with real filesystem state can vary by platform/permissions.
- **Study notes:** Especially valuable for understanding non-obvious semantics: existing-file delete effects, `SPDSL_IGNORE_DISK`, and accepted/rejected drive string formats.

## `sources/gaming/wine/dlls/setupapi/tests/install.c`
- **Purpose:** Main integration suite for install-time SetupAPI behavior: INF command-line install, registry actions, service install, file queues/callback notifications, copy/rename, self-reg DLL, include/needs behavior, architecture-specific source sections.
- **Important symbols/config:**  
  - Helper infra: temp file/dir creation, CAB creation via FCI (`FCICreate`, `FCIAddFile`, etc.), CBT hook to suppress popup UI.
  - Core APIs: `InstallHinfSectionW`, `SetupInstallFromInfSectionA`, `SetupInstallFilesFromInfSectionA`, `SetupQueueCopy*`, `SetupCommitFileQueueA`, `SetupInstallServicesFromInfSectionA`, `SetupInstallFileA`, `SetupGetInfFileList*`, `SetupSetDirectoryIdA`.
  - Callback-driven behavior: `SPFILENOTIFY_NEEDMEDIA`, `COPYERROR`, `STARTCOPY`, `STARTRENAME`; return codes `FILEOP_DOIT/NEWPATH/SKIP/ABORT`.
  - Service and COM paths: SCM APIs, `SPINST_REGSVR/SPINST_UNREGSVR`, test DLL resource extraction.
  - Architecture guards: `MYEXT` / `WRONGEXT` for source-disk section selection.
- **Dependencies:** SetupAPI, SCM (`winsvc`), shell paths (`shlobj`), CAB tooling (`fci.h`), registry, file I/O, COM.
- **Integration role:** Acts as behavioral specification for complex installer orchestration and callback contracts; catches regressions across parsing, queuing, media resolution, and service/selfreg flows.
- **Risks:** Very stateful and environment-dependent (admin rights, SCM availability, filesystem, OS-version quirks). Large surface area means failures can be hard to localize.
- **Study notes:** Start with `test_need_media()` and `test_install_files_queue()` to understand queue semantics; then service tests for privilege/SCM edge behavior.

## `sources/gaming/wine/dlls/setupapi/tests/misc.c`
- **Purpose:** Misc SetupAPI coverage: compression info, decompression/copy behavior, OEM INF uninstall params, default callback internals, logging, cfgmgr version, and device interface enumeration.
- **Important symbols/config:**  
  - Dynamic imports: `MyFree`, `SetupGetFileCompressionInfoExA`.
  - Compression fixtures (`comp_lzx`, `comp_zip`, CAB blobs) and `SetupDecompressOrCopyFileA` scenarios.
  - Default callback struct layout validation (`magic` `"SPQC"`).
  - Device checks with `SetupDiGetClassDevs*`, `SetupDiEnumDeviceInfo`, `SetupDiEnumDeviceInterfaces`.
- **Dependencies:** SetupAPI, cfgmgr32, SetupDi APIs, real hardware presence (GPU/monitor), filesystem.
- **Integration role:** Verifies utility/edge APIs and platform integration beyond INF install paths.
- **Risks:** Hardware-dependent expectations (`at least one GPU/monitor` with exceptions), version differences in behavior and errors.
- **Study notes:** The CAB multi-file decompression test documents an important quirk: extraction chooses first match/entry behavior rather than strict target-name mapping.

## `sources/gaming/wine/dlls/setupapi/tests/parser.c`
- **Purpose:** Deep parser conformance tests for INF syntax, section/key/field handling, substitution, limits, and error reporting.
- **Important symbols/config:**  
  - Dynamic/internal APIs: `pSetupGetField` (A/W dual behavior), `SetupEnumInfSectionsA`.
  - Stress constants (`A255/A256/.../A4097`) and `STR_SECTION` substitution cases.
  - Data-driven suites: `invalid_files`, `section_names`, `key_names`.
  - APIs under test: `SetupOpenInfFileA`, `SetupFindFirstLineA`, `SetupGetStringFieldA`, `SetupGetLineTextA`, `SetupGetIntField`, `SetupGetBinaryField`, GLE behavior.
- **Dependencies:** SetupAPI parser and Win32 file APIs.
- **Integration role:** Canonical regression guard for parser edge behavior and compatibility with native oddities.
- **Risks:** Includes many historical/version-specific truncation/behavior differences (`todo_wine`, conditional expectations).
- **Study notes:** Best source for exact INF tokenization rules (quotes, backslashes, empty fields, `%Strings%`, line continuation).

## `sources/gaming/wine/dlls/setupapi/tests/query.c`
- **Purpose:** Tests SetupAPI query helpers for INF metadata/source/target resolution.
- **Important symbols/config:**  
  - APIs: `SetupGetInfInformationA`, `SetupQueryInfFileInformationA`, `SetupGetSourceFileLocationA`, `SetupGetSourceInfoA`, `SetupGetTargetPathA`.
  - Search modes: `INFINFO_INF_NAME_IS_ABSOLUTE`, `INFINFO_INF_SPEC_IS_HINF`, `INFINFO_DEFAULT_SEARCH`, `INFINFO_REVERSE_DEFAULT_SEARCH`.
  - INF fixtures define `SourceDisksNames/Files`, `DestinationDirs`, `Strings`.
- **Dependencies:** SetupAPI + filesystem, `%windir%` and system directories.
- **Integration role:** Specifies how setup resolves source disks/subdirs and destination paths across INF constructs.
- **Risks:** Depends on ability to create files under system locations for some checks (admin-sensitive); behavior differs across Windows versions.
- **Study notes:** Highlights known `SetupGetSourceFileLocation()` quirk when source and destination names differ in copy entries.

## `sources/gaming/wine/dlls/setupapi/tests/selfreg.c`
- **Purpose:** Test DLL implementing `DllRegisterServer`/`DllUnregisterServer` used by install tests for self-registration flows.
- **Important symbols/config:** `DllRegisterServer`, `DllUnregisterServer`, COM probe via `CLSID_XMLDocument`, registry key `HKCU\winetest_setupapi_selfreg`.
- **Dependencies:** `msxml`, COM runtime, registry APIs.
- **Integration role:** External artifact consumed by `install.c` (`test_register_dlls`) to validate `SPINST_REGSVR` and `SPINST_UNREGSVR`.
- **Risks:** If COM activation fails, functions still return `S_OK`; test side effects rely on successful `CoCreateInstance`.
- **Study notes:** Minimal “side-effect-based” selfreg stub; useful for isolating setupapi regsvr pipeline from complex COM servers.

## `sources/gaming/wine/dlls/setupapi/tests/selfreg.spec`
- **Purpose:** Export definition for the self-registration test DLL.
- **Important symbols/config:** Private stdcall exports for `DllRegisterServer` and `DllUnregisterServer`.
- **Dependencies:** Wine build/spec system.
- **Integration role:** Ensures test DLL exposes exactly the entry points SetupAPI invokes.
- **Risks:** Mis-specified calling convention/export visibility would break `test_register_dlls`.
- **Study notes:** Tight coupling with `selfreg.c`; no extra exports keeps test surface focused.

## `sources/gaming/wine/dlls/setupapi/tests/setupapi.manifest`
- **Purpose:** Test assembly manifest with requested execution level.
- **Important symbols/config:** `assemblyIdentity` (`Wine.SetupapiTest`), `requestedExecutionLevel level="asInvoker"`.
- **Dependencies:** Windows manifest loader/UAC model.
- **Integration role:** Controls privilege model for test executable; supports predictable behavior around elevated/non-elevated operations.
- **Risks:** Some tests still require admin rights despite `asInvoker`; expected skips/failures depend on runtime token.
- **Study notes:** Manifest explains why many service/system-dir tests include access-denied branches.

## `sources/gaming/wine/dlls/setupapi/tests/setupapi.rc`
- **Purpose:** Resource script embedding test manifest.
- **Important symbols/config:** `1 RT_MANIFEST setupapi.manifest`, makedep comment for build dependency.
- **Dependencies:** Resource compiler and Wine build rules.
- **Integration role:** Binds manifest into test binary so runtime privileges/UAC behavior are consistent.
- **Risks:** Missing resource linkage would change runtime policy and test outcomes.
- **Study notes:** Small but critical build glue for environment-sensitive tests.

## `sources/gaming/wine/dlls/setupapi/tests/setupcab.c`
- **Purpose:** Validates `SetupIterateCabinetA/W` parameter handling and callback-driven cabinet enumeration/extraction.
- **Important symbols/config:**  
  - Fixture CAB bytes: `comp_cab_zip_multi`.
  - Negative tests for invalid args and nonexistent/invalid CABs.
  - Callback protocol checks for `SPFILENOTIFY_CABINETINFO`, `FILEINCABINET`, `FILEEXTRACTED`; verifies structures (`CABINET_INFO_*`, `FILE_IN_CABINET_INFO_*`, `FILEPATHS_*`).
  - Crash callbacks are intentionally disabled for unstable legacy platforms.
- **Dependencies:** SetupAPI cabinet iteration APIs + temp filesystem.
- **Integration role:** Contracts for extraction event sequencing and callback-populated target paths.
- **Risks:** Some expected errors are `todo_wine`; callback crash behavior is platform-fragile.
- **Study notes:** Useful reference for how target extraction path is provided (`FullTargetName`) and how cabinet metadata appears in callbacks.


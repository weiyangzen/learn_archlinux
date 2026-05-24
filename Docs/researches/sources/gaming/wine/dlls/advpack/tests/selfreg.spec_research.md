# Research: sources/gaming/wine/dlls/advpack/tests/selfreg.spec

Source group: `group-018430-fe4d71afa521`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/advpack/tests/Makefile.in`
- **Purpose**: Build definition for `advpack.dll` Wine tests in this directory.
- **Important symbols/config**: `TESTDLL = advpack.dll`; `IMPORTS = cabinet advapi32 advpack user32`; `SOURCES` lists `advpack.c`, `files.c`, `install.c`, plus `selfreg.c` + `selfreg.spec` helper test DLL.
- **Dependencies**: Pulls in core Win32/advpack APIs plus cabinet support for extraction tests.
- **Integration role**: Aggregates multiple test modules into one test target and includes a private registration helper DLL.
- **Risks**: If imports or source list drift from test code expectations, tests may compile but skip/fail at runtime due to missing entry points.
- **Study notes**: This file is the quick map of test surface area; `selfreg.*` indicates OCX/self-registration behavior is explicitly exercised.

### FILE: `sources/gaming/wine/dlls/advpack/tests/advpack.c`
- **Purpose**: Broad API conformance tests for advpack core functions: version retrieval, recursive deletion, INF translation, and per-user setup registry handling.
- **Important symbols/config**: Dynamic pointers for `CloseINFEngine`, `DelNode`, `GetVersionFromFile`, `OpenINFEngine`, `SetPerUserSecValues`, `TranslateInfString`, `TranslateInfStringEx`; macros `GUID_KEY`, `REG_VAL_EXISTS`, `OPEN_GUID_KEY`; generated `test.inf`.
- **Dependencies**: Win32 registry/file APIs, `advpub.h` structures (`PERUSERSECTIONA`), SetupAPI-style HRESULTs (`SPAPI_E_LINE_NOT_FOUND`), Wine test harness (`ok`, `skip`, `todo_wine`).
- **Integration role**: Serves as the main behavioral spec for advpack INF engine and Active Setup interactions, including many Windows-version compatibility branches.
- **Risks**: Heavy dependence on machine state and privileges (`HKLM`, Program Files, admin rights), OS-specific return-value variance (NT/9x/IE-era differences), and local filesystem side effects.
- **Study notes**: Pay attention to `todo_wine` blocks as known Wine gaps; INF content crafted in `create_inf_file()` is central to understanding translation edge cases (quoted keys, custom destinations, `%24%` expansion).

### FILE: `sources/gaming/wine/dlls/advpack/tests/files.c`
- **Purpose**: Tests advpack file-related APIs (`AddDelBackupEntry`, `ExtractFiles`/`ExtractFilesW`, `AdvInstallFile`) including cabinet extraction behavior.
- **Important symbols/config**: `MEDIA_SIZE`/`FOLDER_THRESHOLD` force single-cab creation; extensive FCI callback set (`fci_open/read/write/...`) used to build `extract.cab`; `CURR_DIR` normalized temp path.
- **Dependencies**: `advpub.h` for advpack API flags, `fci.h` for cabinet creation, Win32 file APIs, Wine harness.
- **Integration role**: Creates controlled on-disk fixtures (`a.txt`, `b.txt`, `testdir/*`, `dest`) and a synthetic CAB, then validates advpack extraction/copy semantics and error handling.
- **Risks**: File-attribute and path behavior vary by Windows versions (documented `broken()`/legacy comments), potential flakiness from temp/current-directory assumptions, and partial wide-char API availability (`ExtractFilesW` optional).
- **Study notes**: The file-list parsing tests in `test_ExtractFiles()` are especially useful for understanding accepted delimiter/whitespace grammar versus hard failures.

### FILE: `sources/gaming/wine/dlls/advpack/tests/install.c`
- **Purpose**: Tests install/launch workflows: `RunSetupCommand`, `LaunchINFSection`, `LaunchINFSectionEx`, and OCX registration sections.
- **Important symbols/config**: Function pointers for three launch APIs; helper `is_spapi_err()`; generated INF includes `AdvancedINF=2.5`, `CheckAdminRights=1`, and multiple `RegisterOCXs` variants (`Good`, `@Good`, bad targets).
- **Dependencies**: advpack APIs, SetupAPI-like error conventions, admin checks (`IsNTAdmin`), resource extraction (`load_resource()`), GUI hook (`SetWindowsHookExW`) to suppress registration error dialogs.
- **Integration role**: Validates how advpack resolves INF paths/working directories and how LaunchINF-driven OCX registration maps to registry side effects.
- **Risks**: Strong privilege/environment coupling (admin requirement, HKCR writes, interactive behavior), legacy Windows quirks, and UI-dependent branches (`winetest_interactive`).
- **Study notes**: `@filename` OCX entries intentionally differ from plain filenames in expected behavior; this test captures that semantic distinction.

### FILE: `sources/gaming/wine/dlls/advpack/tests/selfreg.c`
- **Purpose**: Minimal self-registering test DLL used by install tests.
- **Important symbols/config**: Exports `DllRegisterServer()` and `DllUnregisterServer()`; registry marker key is `HKCR\selfreg_test`.
- **Dependencies**: Basic Win32 registry APIs only (`RegCreateKeyA`, `RegDeleteKeyA`).
- **Integration role**: Acts as deterministic OCX payload for `RegisterOCXs`/`UnregisterOCXs` sections in `install.c`.
- **Risks**: Assumes HKCR write access and no conflicting preexisting key state.
- **Study notes**: Intentionally tiny to isolate advpack launch/registration logic from COM complexity.

### FILE: `sources/gaming/wine/dlls/advpack/tests/selfreg.spec`
- **Purpose**: Wine spec file declaring exported entry points for the helper self-registration DLL.
- **Important symbols/config**: Private stdcall exports for `DllRegisterServer` and `DllUnregisterServer`.
- **Dependencies**: Wine build/spec mechanism and matching implementations in `selfreg.c`.
- **Integration role**: Ensures the helper module can be loaded/invoked as expected during OCX registration tests.
- **Risks**: Signature/export mismatch would break registration test flow even if C implementation compiles.
- **Study notes**: `-private` scope is sufficient for test-internal usage and avoids exposing extra public API surface.


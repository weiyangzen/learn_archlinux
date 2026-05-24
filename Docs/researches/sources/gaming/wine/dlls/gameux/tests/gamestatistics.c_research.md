# Research: sources/gaming/wine/dlls/gameux/tests/gamestatistics.c

Source group: `group-018839-b9ce9ce6c0d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/gameux/tests/Makefile.in`
- **Purpose:** Builds the `gameux.dll` Wine test module for GameUX coverage.
- **Important config/symbols:** `TESTDLL = gameux.dll`; `SOURCES` includes `gameexplorer.c`, `gamestatistics.c`, `rsrc.rc`; `IMPORTS` pulls COM/shell/runtime libs (`uuid`, `shlwapi`, `oleaut32`, `ole32`, `advapi32`, `shell32`).
- **Dependencies:** Wine test harness build system plus imported Windows-compatible DLLs.
- **Integration role:** Aggregates functional COM tests and embedded resource data into one test binary.
- **Risks:** Missing import or source mis-order can cause link/runtime COM failures in tests.
- **Study notes:** This file is the dependency map for the whole test suite; use it first to understand test composition.

### `sources/gaming/wine/dlls/gameux/tests/gameexplorer.c`
- **Purpose:** Validates `IGameExplorer` (Vista+) and `IGameExplorer2` (Win7+) creation and basic game registration lifecycle.
- **Important symbols/configuration:** `test_create`, `test_add_remove_game`, `test_install_uninstall_game`, `run_tests`, `START_TEST(gameexplorer)`; uses `CLSID_GameExplorer`, `IID_IGameExplorer`, `IID_IGameExplorer2`, `GIS_CURRENT_USER`, `GUID_NULL`.
- **Dependencies:** COM init (`CoInitializeEx` both MTA and STA), `gameux.h`, `shlwapi` path helpers (`StrRChrW`), BSTR allocation (`SysAllocString`), Wine `ok()/win_skip()/trace()`.
- **Integration role:** Smoke/regression checks for Game Explorer object availability and add/remove/install/uninstall behavior in both threading models.
- **Risks:** Real system state is touched (register/unregister game entries); behavior is OS-version-dependent and may skip when GameUX unavailable/stubbed.
- **Study notes:** Good reference for expected `AddGame` GUID semantics (provided GUID preserved; null GUID can be filled and later removed) and threading expectations.

### `sources/gaming/wine/dlls/gameux/tests/gamestatistics.c`
- **Purpose:** Deep behavioral test of `IGameStatisticsMgr`/`IGameStatistics`, including creation modes, limits, persistence, retrieval, and cleanup.
- **Important symbols/configuration:** Globals `sExeName`, `gameInstanceId`; helpers `test_register_game`, `test_unregister_game`, `_buildStatisticsFilePath`, `_isFileExists`; main `test_gamestatisticsmgr`; `GAMESTATS_OPEN_OPENONLY` vs `OPENORCREATE`; hardcoded `guidApplicationId` matching GDF.
- **Dependencies:** `CLSID_GameStatistics`, `IID_IGameStatisticsMgr`, `CLSID_GameExplorer`; shell path APIs (`SHGetFolderPathW`, `PathRemoveFileSpecW`); COM task allocator (`CoTaskMemAlloc/Free`); filesystem API (`CreateFileW`).
- **Integration role:** Verifies end-to-end stats lifecycle: game registration prerequisite, stats write/save/load, expected max limits, file materialization under LocalAppData GameExplorer path, and removal.
- **Risks:** Assumes legacy GameUX availability; explicitly handles Win10 1803+ partial stubbing via `win_skip`. Uses fixed expected limits (60/30/30, 10/10) that could diverge if implementation changes. Path-building helper hardcodes storage layout.
- **Study notes:** Strong oracle for edge-case HRESULT behavior (`E_INVALIDARG`, `S_FALSE`, `ERROR_FILE_NOT_FOUND`) and for what is persisted only after `Save(FALSE)`.

### `sources/gaming/wine/dlls/gameux/tests/rsrc.rc`
- **Purpose:** Embeds test Game Definition File resource into test binary.
- **Important symbols/configuration:** `ID_GDF_XML DATA "test.gdf.xml"`; neutral language setting; `@makedep` comment ties build dependency to XML file.
- **Dependencies:** `gameux.h` for resource ID constants; resource compiler headers.
- **Integration role:** Supplies GDF payload expected by GameUX registration/statistics flows.
- **Risks:** If resource ID or embedded filename mismatches test expectations, registration/metadata-dependent flows may fail subtly.
- **Study notes:** Confirms tests rely on in-binary resource packaging, not only filesystem files.

### `sources/gaming/wine/dlls/gameux/tests/test.gdf.xml`
- **Purpose:** Minimal Game Definition File fixture used by tests.
- **Important symbols/configuration:** `GameDefinition gameID="{17A6558E-60BE-4078-B66F-9C3ADA2A32E6}"`; `<FileTask path="gameux_test.exe">`; GameDescription/BaseTypes namespaces; basic name/description/version.
- **Dependencies:** Consumed via GameUX GDF parsing conventions and resource embedding (`rsrc.rc`).
- **Integration role:** Provides stable application identity and metadata for registration and statistics mapping (GUID aligns with `gamestatistics.c` path checks).
- **Risks:** Executable path (`gameux_test.exe`) and hardcoded GUID couple fixture to build/test naming; changes must stay synchronized with C tests.
- **Study notes:** The GUID is a key cross-file anchor (XML identity ↔ stats file path expectations ↔ registration lifecycle).


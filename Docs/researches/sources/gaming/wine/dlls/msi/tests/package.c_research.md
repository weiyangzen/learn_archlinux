# Research: sources/gaming/wine/dlls/msi/tests/package.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msi/tests/package.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msi/tests/package.c/chunk-72575050dc86-00001-of-00002_research.md` |
| 2 | 262144-394049 | `Docs/researches/chunks/sources/gaming/wine/dlls/msi/tests/package.c/chunk-72575050dc86-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-72575050dc86-00001-of-00002`

## Chunk: `sources/gaming/wine/dlls/msi/tests/package.c` (bytes 0–262144, partial)

### Purpose
This chunk is a large Wine conformance test module for `msi.dll` package behavior. It programmatically builds temporary MSI databases, runs installer actions, and asserts Windows-compatible behavior across package opening, property handling, condition parsing, feature/component state resolution, source/target path logic, and AppSearch locator mechanisms (`RegLocator`, `CompLocator`, `IniLocator`, `DrLocator`, `CCPSearch`).

### Important symbols and configuration
- Global test context:
  - `msifile`/`msifileW`: temp MSI path.
  - `is_wow64`, `pIsWow64Process2`: architecture-sensitive behavior.
- Environment/setup helpers:
  - `create_package_db()`, `set_summary_info()`, `package_from_db()`.
  - `create_test_file()`, `create_file_with_version()` for file/version-signature scenarios.
  - Registry fixture helpers: `set_component_path()`, `delete_component_path()`, `package_RegDeleteTreeW()`.
- MSI schema/data builders:
  - `create_*_table()` family (Property, Feature, Component, File, sequences, locator tables, etc.).
  - `add_entry()` + many `add_*_entry` macros generate SQL inserts quickly.
- Assertion helpers:
  - `check_prop()`, `test_feature_states()`, `test_component_states()`, `find_prop_in_property()`.
- Major test groups in this chunk:
  - API parameter/error handling (`test_createpackage`, `test_doaction`, `test_gettargetpath_bad`, `test_msipackage`).
  - Path and formatting behavior (`test_settargetpath`, `test_formatrecord2`, `test_formatrecord_tables`, start of `test_MsiGetSourcePath`).
  - Condition evaluator coverage (`test_condition`) with extensive operator/typing precedence edge cases.
  - Property semantics and persistence (`test_props`, `test_property_table`, `test_installprops`).
  - Action/state pipelines (`test_states`, `test_featureparents`, `test_removefiles`, `test_launchconditions`).
  - Search actions (`test_appsearch*`, `test_ccpsearch`, `test_complocator`).

### Dependencies
- Windows APIs: MSI (`msi.h`, `msiquery.h`), registry (`advapi32`), token/SID, filesystem, version resources, system info.
- Wine test framework:
  - `wine/test.h` (`ok`, `todo_wine`, `skip`, `win_skip`, `trace`).
  - Local `utils.h` helpers (`run_query`, `create_file_data`, privilege checks, registry helpers).
- Assumes ability to create/delete files and HKLM/HKCU keys; many tests branch on access rights.

### Integration role
This file acts as a regression and compatibility spec for Wine MSI engine behavior. It encodes expected return codes, property values, and state transitions across action sequencing (`CostInitialize`/`FileCost`/`CostFinalize`/install actions), ensuring Wine tracks native MSI semantics, including obscure edge cases.

### Risks and fragility
- Highly environment-sensitive:
  - Requires elevation/admin for many registry/product-state scenarios.
  - WOW64 and native architecture alter expected properties and registry views.
  - Depends on host directories, PATH expansion, locale/language, and filesystem layout.
- Potential flakiness from platform differences:
  - `todo_wine` markers indicate known behavior divergence.
  - Version/resource editing and file probing can differ across OS versions.
- Heavy fixture complexity:
  - Large interdependent table setup; small schema/data mistakes can mask true failures.
  - Extensive cleanup paths are critical; partial failure can leak registry/files.

### Study notes
- Read this file by helper layers first:
  1. DB/table builders and `add_*` macros.
  2. Package/bootstrap helpers.
  3. Individual test groups by MSI subsystem.
- Treat `test_condition` as a parser semantics reference for MSI condition language.
- Treat `test_states` as the central state-transition reference (feature/component installed vs action states under different command-line properties).
- This chunk ends mid-`test_MsiGetSourcePath`; remaining behavior for that test is outside this partial view.

### Chunk 2: `chunk-72575050dc86-00002-of-00002`

## `sources/gaming/wine/dlls/msi/tests/package.c` (chunk `...00002-of-00002`)

**Purpose**
- This chunk is a dense MSI conformance suite for Wine, focused on late-stage package behavior: source path/property resolution, cost APIs, file sharing semantics, external UI messaging, control events, and top-level install actions.
- It asserts Windows-compatible return codes, buffer semantics, and message ordering across ANSI/Wide APIs and multiple execution phases (`CostInitialize`, `FileCost`, `CostFinalize`, `ResolveSource`, `InstallValidate`).

**Important symbols and configuration**
- Test blocks:
  - `test_shortlongsource()`: verifies short-vs-long directory token resolution (`short|long`) under normal vs SFN source modes (`PID_WORDCOUNT` / `msidbSumInfoSourceTypeSFN`).
  - `test_sourcedir()`: maps subtle differences between `MsiGetProperty("SourceDir"/"SOURCEDIR")` and `MsiGetSourcePath(...)`, including casing effects and side effects after action execution.
  - `test_access()` + `create/create_commit/create_close` matrices: validates file lock/share behavior around `MsiOpenDatabase*`, commit, and handle close.
  - `test_emptypackage()`: probes behavior of `MsiOpenPackageA("")`, virtual/internal tables (`_Property`, `#_FolderCache`), and summary info validity.
  - `test_MsiGetProductProperty()`: validates product property retrieval contract, registry-backed product open path, and buffer/error handling.
  - `test_MsiSetProperty()`: confirms runtime property bag behavior (not persisted into MSI tables).
  - `test_MsiApplyMultiplePatches()` / `test_MsiApplyPatch()`: parameter parsing and platform-sensitive error expectations.
  - `test_costs()`: checks required action ordering and outputs for `MsiEnumComponentCostsA` / `MsiGetFeatureCostA`.
  - External UI harness:
    - callbacks: `externalui_callback`, `externalui_record_callback`, `externalui_message_callback`
    - message capture/validation: `add_message`, `ok_sequence_`, many expected sequence arrays.
  - `test_externalui_message()`, `test_controlevent()`, `test_top_level_action()`: validate message streams for `MsiProcessMessage`, dialogs, `DoAction`, `ExecuteAction`, and `MsiInstallProduct`.
- Global orchestration:
  - `START_TEST(package)` runs all test functions, elevates if needed, switches to temp directory, then restores cwd.

**Dependencies**
- MSI APIs: database/package open, actions, properties, source path, cost APIs, UI APIs, record/view APIs.
- Win32 APIs: filesystem (`CreateDirectoryA`, `DeleteFileA`, `RemoveDirectoryA`, `CreateFileA`), registry (`RegCreateKeyExA`, `RegSetValueExA`, `RegDeleteKeyExA`), COM init, WOW64 detection.
- Wine test framework macros: `ok`, `todo_wine`, `skip`, `win_skip`.
- Helper functions/macros defined elsewhere in file: DB/table creation helpers, `package_from_db`, query helpers, GUID helpers.

**Integration role**
- Serves as a regression/spec lock for Wine MSI behavior against Windows across many edge cases.
- The message-sequence subsystem is especially important: it verifies not just return codes but observable installer UX/event contracts that higher-level tools depend on.

**Risks and fragility**
- High environment sensitivity:
  - Requires elevation in many paths.
  - Uses HKLM writes and filesystem mutations in temp/current directory.
  - Some expectations are OS/drive-type dependent (`DRIVE_FIXED`, WOW64).
- Many `todo_wine` expectations indicate known Wine divergence; behavior may intentionally differ today.
- Message sequence tests are brittle if event ordering or formatting changes.

**Study notes**
- Track state transitions first: source/path behavior changes meaningfully before vs after `CostInitialize`/`ResolveSource`.
- Distinguish property reads from source-path resolution: `MsiGetProperty` and `MsiGetSourcePath` are not interchangeable.
- For UI tests, understand the two-layer callback model (`MsiSetExternalUIA` + `MsiSetExternalUIRecord`) and how callback return values alter flow (`USEREXIT`, failure mapping).
- In cost tests, required action ordering in practice differs from some docs (noted by comments/todo assertions).

# Research: sources/desktop/qtbase/tests/auto/corelib/global/qlibraryinfo/tst_qlibraryinfo.cpp

Source group: `group-015085-120d25a747b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qlibraryinfo/CMakeLists.txt`

- **Purpose**: Defines the `tst_qlibraryinfo` auto-test target and embeds test `qt.conf` fixtures as Qt resources.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets `cmake_minimum_required(3.16)`, project, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qlibraryinfo ... )`.
  - Private dependency: links `Qt::CorePrivate`.
  - Resource bundle: `qt_add_resources(... PREFIX "/" FILES empty.qt.conf partial.qt.conf list.qt.conf merge.qt.conf)`.
- **Dependencies**: Qt test infrastructure (`qt_internal_add_test`), Qt resource system, Qt Core private API.
- **Integration role**: Ensures config fixtures are addressable via `:/...` paths used by the test code.
- **Risks**: Reliance on `Qt::CorePrivate` and private test macros can be brittle across Qt internal refactors.
- **Study notes**: Resource prefix `/` is key; test accesses fixtures as `:/file.qt.conf`.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qlibraryinfo/empty.qt.conf`

- **Purpose**: Empty `qt.conf` fixture to validate fallback-to-default behavior.
- **Important symbols/config**: None (intentionally blank).
- **Dependencies**: Parsed through Qt settings/config loader in `QLibraryInfoPrivate`.
- **Integration role**: Used by `path_data()` rows `empty_qmlimports` and `empty_Data`.
- **Risks**: Behavior depends on how Qt treats empty config vs missing entries.
- **Study notes**: Distinguishes “config exists but has no overrides” from explicit path values.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qlibraryinfo/list.qt.conf`

- **Purpose**: Fixture for multi-value path parsing and relative/resource path normalization.
- **Important symbols/config**:
  - `[Paths] Documentation = "/path/to/mydoc","/path/to/anotherdoc","relativePath"`
  - `[Paths] QmlImports = ":/a/resource/path", ":a/broken/path", "a/relative/path"`
- **Dependencies**: `QLibraryInfo::paths()` list parsing semantics; app-dir resolution for relative entries.
- **Integration role**: Drives `paths()` test coverage for list ordering and path transformation rules.
- **Risks**: Parsing edge cases (quoted lists, colon-prefixed tokens) are sensitive to settings parser behavior.
- **Study notes**: Test expects `:/...` and `:a/...` preserved, but plain relative path rebased to app dir.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qlibraryinfo/merge.qt.conf`

- **Purpose**: Fixture testing merge mode between custom `qt.conf` values and Qt defaults.
- **Important symbols/config**:
  - `[Paths] QmlImports = "/path/to/myqml"`
  - `[Config] MergeQtConf=true`
- **Dependencies**: Internal merge behavior in `QLibraryInfoPrivate` when `MergeQtConf` is enabled.
- **Integration role**: Used by `merge()` to verify custom-first plus default entries behavior.
- **Risks**: Merge semantics can vary by platform/default install layout; test avoids asserting full default path.
- **Study notes**: Expected QmlImports size is `2` (custom + default), and first element must be custom.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qlibraryinfo/partial.qt.conf`

- **Purpose**: Fixture for partial override behavior.
- **Important symbols/config**:
  - `[Paths] QmlImports = "/path/to/myqml"`
- **Dependencies**: Path fallback logic in `QLibraryInfo::path()` for unspecified keys.
- **Integration role**: Confirms override for one key (`QmlImportsPath`) while others (`DataPath`) stay default.
- **Risks**: Default path baseline depends on runtime app directory.
- **Study notes**: Complements `empty.qt.conf` by showing selective override, not full replacement.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qlibraryinfo/tst_qlibraryinfo.cpp`

- **Purpose**: Unit test suite for `QLibraryInfo` path/paths resolution from manual `qt.conf` fixtures, including fallback and merge behavior.
- **Important symbols/config**:
  - Test class: `tst_QLibraryInfo` with slots `initTestCase`, `cleanup`, `path_data`, `path`, `paths`, `merge`.
  - Internal hooks: `QLibraryInfoPrivate::setQtconfManualPath(...)`, `QLibraryInfoPrivate::reload()`.
  - Public API under test: `QLibraryInfo::path(...)`, `QLibraryInfo::paths(...)`.
  - Guard: `#if !QT_CONFIG(settings) QSKIP(...)`.
  - Entrypoint: `QTEST_GUILESS_MAIN(tst_QLibraryInfo)`.
- **Dependencies**: Qt Test, Qt Core, private header `qlibraryinfo_p.h`, `QStandardPaths`.
- **Integration role**: Validates runtime config interpretation for core path lookup, including consistency between singular and list APIs.
- **Risks**:
  - Uses private API (`QLibraryInfoPrivate`), tightly coupled to internals.
  - Assertions depend on runtime `applicationDirPath()` and writable app-data location.
  - Platform nuance noted by TODO (macOS bundle behavior not covered).
- **Study notes**:
  - `cleanup()` resets manual config path to avoid cross-test contamination.
  - `path()` verifies `paths().first()` matches `path()` for same key.
  - `merge()` intentionally uses negative assertion for doc path to avoid over-specifying platform defaults.


# Research: sources/desktop/qtbase/tests/auto/corelib/mimetypes/qmimedatabase/qmimedatabase-xml-builtin/tst_qmimedatabase-xml-builtin.cpp

Source group: `group-015311-55d589664e70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/mimetypes/qmimedatabase/qmimedatabase-xml-builtin/CMakeLists.txt`

**Purpose**
- Defines a Qt auto-test target `tst_qmimedatabase-xml-builtin` for `QMimeDatabase` behavior when using built-in MIME XML resources instead of external freedesktop XML/cache.

**Important symbols / configuration**
- Standalone bootstrap guard:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ... find_package(Qt6BuildInternals ... STANDALONE_TEST)`
- Private-test gate:
  - `if(NOT QT_FEATURE_private_tests) return()`
- Test target:
  - `qt_internal_add_test(tst_qmimedatabase-xml-builtin ... RUN_SERIAL ...)`
- Linked libs:
  - `Qt::Concurrent`, `Qt::CorePrivate`
- Resource setup:
  - `qt_internal_add_resource(... "testdata" ...)` for many XML/fixture files
  - `qt_internal_add_resource(... "testfiles" ...)` for sample files under `/files`
- Built-in MIME resource wiring:
  - `include(.../src/corelib/mimetypes/mimetypes_resources.cmake)`
  - `corelib_add_mimetypes_resources(tst_qmimedatabase-xml-builtin)`
- Platform/compiler scopes:
  - GCC warning flags via `qt_internal_extend_target(... CONDITION GCC ...)`
  - `USE_XDG_DATA_DIRS` define on `UNIX AND NOT APPLE AND NOT QNX`

**Dependencies**
- Qt internal CMake APIs (`qt_internal_add_test`, `qt_internal_add_resource`, `qt_internal_extend_target`)
- Corelib mimetype resource helper CMake (`mimetypes_resources.cmake`)
- Qt private test feature and `Qt::CorePrivate`

**Integration role**
- Acts as a specialized test configuration of shared `tst_qmimedatabase` logic, forcing a built-in-resource execution path and packaging test fixtures into resources.

**Risks / fragility**
- Relative paths (`../...`, deep `../../.../src/corelib`) are sensitive to tree layout changes.
- `RUN_SERIAL` indicates possible shared global/environment state; parallel execution may cause nondeterminism.
- `USE_XDG_DATA_DIRS` introduces OS-conditional behavior divergence.

**Study notes**
- Compare with sibling qmimedatabase test CMake variants to see what changes between cache/XML/builtin modes.
- Trace `corelib_add_mimetypes_resources` in `mimetypes_resources.cmake` to understand exactly which built-in MIME definitions are embedded.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/mimetypes/qmimedatabase/qmimedatabase-xml-builtin/tst_qmimedatabase-xml-builtin.cpp`

**Purpose**
- Provides a thin variant of the shared `tst_qmimedatabase` test implementation tuned for “XML built-in” mode.

**Important symbols / configuration**
- `#include "../tst_qmimedatabase.cpp"`: reuses the common full test body directly.
- Overrides on `tst_QMimeDatabase`:
  - `initTestCaseInternal()` sets `QT_NO_MIME_CACHE=1` via `qputenv` (disables MIME cache usage).
  - `useCacheProvider() const -> false`
  - `useFreeDesktopOrgXml() const -> false`

**Dependencies**
- Depends entirely on symbols defined in included `../tst_qmimedatabase.cpp` / corresponding header.
- Runtime behavior depends on environment variable handling in Qt MIME subsystem.

**Integration role**
- Selects a specific provider/input strategy (no cache, no freedesktop external XML), aligning with CMake-added built-in MIME resources for deterministic test coverage of that path.

**Risks / fragility**
- Including a `.cpp` file couples tightly to internal structure/signatures of the shared test source.
- Environment-variable-based behavior can be order-sensitive if test setup/teardown is not isolated.
- If base class virtual contract changes, these overrides may silently drift or fail at compile time.

**Study notes**
- Review `../tst_qmimedatabase.cpp` for how `useCacheProvider()` / `useFreeDesktopOrgXml()` gate code paths.
- Confirm where `initTestCaseInternal()` is invoked in test lifecycle to ensure `QT_NO_MIME_CACHE` is set before MIME database initialization.


# Research: sources/desktop/qtbase/tests/auto/corelib/io/qdiriterator/tst_qdiriterator.cpp

Source group: `group-015129-ae3203e52400`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/io/qdiriterator/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qdiriterator` in this test directory.
- **Important symbols/configuration**: Single ignore entry: `tst_qdiriterator`.
- **Dependencies**: Git ignore behavior only; no runtime/build dependency.
- **Integration role**: Keeps local/build artifacts out of version control for this specific Qt autotest target.
- **Risks**: Minimal. If binary naming changes, ignore rule may become stale.
- **Study notes**: Confirms expected test target name aligns with CMake target.

### `sources/desktop/qtbase/tests/auto/corelib/io/qdiriterator/CMakeLists.txt`
- **Purpose**: Defines and configures the `tst_qdiriterator` Qt autotest, including filesystem test data and qrc resource embedding.
- **Important symbols/configuration**:
  - Standalone-test bootstrap: `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qdiriterator ...)`.
  - Linked private API: `Qt::CorePrivate`.
  - Test data folder list: `test_data = entrylist`.
  - Embedded resource prefix: `"/testdata/"` with files `entrylist/directory/dummy`, `entrylist/file`.
  - Conditional define: `BUILTIN_TESTDATA` when `CONFIG___contains___builtin_testdata`.
- **Dependencies**:
  - Qt internal CMake APIs (`qt_internal_add_test`, `qt_internal_add_resource`, `qt_internal_extend_target`).
  - Qt Core private library.
- **Integration role**: Wires test source + data provisioning so tests can run either from filesystem testdata or extracted built-in resources.
- **Risks**:
  - Uses private Qt internals (`Qt::CorePrivate`), so tighter coupling to Qt internals.
  - Resource/file testdata parity must stay consistent with test expectations.
- **Study notes**: Key to understand `initTestCase()` behavior branches in C++ (`ANDROID`, `BUILTIN_TESTDATA`, temp dir) and why both physical and qrc data paths are exercised.

### `sources/desktop/qtbase/tests/auto/corelib/io/qdiriterator/tst_qdiriterator.cpp`
- **Purpose**: Comprehensive regression/behavior test suite for `QDirIterator` across relative paths, resources, recursion, filters, symlinks, hidden files, UNC paths, long paths, and end-of-iteration safety.
- **Important symbols/configuration**:
  - Test class: `tst_QDirIterator` (`Q_OBJECT`) with `initTestCase()` and many data-driven slots.
  - Registered metatypes: `QDirIterator::IteratorFlags`, `QDir::Filters`.
  - Data setup helpers: `createDirectory`, `createFile`, `createLink`; state via `createdDirectories`, `createdFiles`, `m_dataDir`.
  - Platform gates:
    - `Q_NO_SYMLINKS` on VxWorks/OHOS.
    - Android path/resource copy branch.
    - Windows UNC and symlink-path differences.
    - Non-Windows hidden-file tests.
    - Internal-only tests under `QT_BUILD_INTERNAL`.
  - Internal engine test doubles:
    - `EngineWithNoIterator` + handler (returns null iterator).
    - `CustomEngineHandler` (forces `QFSFileEngine`).
  - Bug guard: `hasNextFalseNoCrash()` for `QTBUG-130142` (`next()` after end should be empty, no crash).
- **Dependencies**:
  - Qt Test (`QTest`, `QFETCH`, `QCOMPARE`, etc.).
  - Qt Core I/O/path classes (`QDirIterator`, `QDir`, `QFileInfo`, `QFile`, `QTemporaryDir`, `QSet`).
  - Private header: `QtCore/private/qfsfileengine_p.h`.
  - Shared test utility include: `../../../../shared/filesystem.h`.
- **Integration role**:
  - Validates `QDirIterator` semantics against expected entries under many flag/filter combinations.
  - Ensures robustness against symlink loops and edge conditions.
  - Exercises both filesystem-backed and qrc-backed iteration paths.
- **Risks**:
  - Platform-sensitive assertions (symlink behavior, hidden files, UNC availability) can be flaky across environments.
  - Canonical-path comparisons depend on filesystem/link resolution behavior.
  - Long-path test can be environment-dependent (path limits, filesystem policies, runtime cost).
  - Private API usage in internal tests may break with internal refactors.
- **Study notes**:
  - `iterateRelativeDirectory_data()` is the central matrix for flags/filters expectations.
  - Results are intentionally sorted before compare because iteration order is unspecified.
  - Resource iteration filters out `:/qt-project.org` internal entries to stabilize expectations.
  - `stopLinkLoop()` is safety-focused: bounded iteration ensures no infinite traversal with `FollowSymlinks`.


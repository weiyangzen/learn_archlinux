# Research: sources/desktop/qtbase/tests/auto/corelib/io/qfileselector/tst_qfileselector.cpp

Source group: `group-015140-b7acf77cb27b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qfileselector/CMakeLists.txt`

- **Purpose**: Defines and wires the `tst_qfileselectors` autotest target for `QFileSelector`, including resource-like test data used to validate selector resolution behavior across platforms and custom selectors.
- **Important symbols/configuration**:
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then local `project(...)` + `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `set(qfileselector_resource_files ...)`: exhaustive test fixture list with selector-directory naming (`+customX`, `+linux`, `+unix/+darwin/+ios`, etc.).
  - `qt_internal_add_test(tst_qfileselectors ...)`:
    - `SOURCES tst_qfileselector.cpp`
    - `LIBRARIES Qt::CorePrivate`
    - `TESTDATA ${qfileselector_resource_files}`
    - `BUILTIN_TESTDATA` (embeds testdata for runtime availability).
- **Dependencies**:
  - Qt internal test infra (`qt_internal_add_test`, `Qt6BuildInternals`).
  - Private Core library linkage (`Qt::CorePrivate`) indicating private API usage by the test.
- **Integration role**:
  - Serves as test harness configuration for corelib I/O selector behavior; ensures platform/custom selector file trees are present for deterministic unit tests.
- **Risks**:
  - Fixture drift risk: if platform selector logic changes but file list is not updated, tests may fail or lose coverage.
  - Private library dependency can make this test sensitive to internal refactors.
- **Study notes**:
  - Cross-check the fixture tree against `QFileSelectorPrivate::platformSelectors()` evolution.
  - Verify whether all currently supported OS selector families still have representative files here.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qfileselector/tst_qfileselector.cpp`

- **Purpose**: Validates `QFileSelector` path/URL selection logic, including platform selector chains, custom extra selectors, query/fragment preservation, relative file handling, and static selector mutation.
- **Important symbols/configuration**:
  - `const ushort selectorIndicator = '+';` mirrors selector directory convention.
  - Test class `tst_QFileSelector` slots:
    - `basicTest_data()` / `basicTest()`: table-driven path selection assertions.
    - `urlConvenience_data()` / `urlConvenience()`: `QUrl` overload behavior and scheme-specific expectations.
    - `addAndRemoveStatics()`: tests `QFileSelectorPrivate::addStatics/removeStatics`.
  - Platform logic:
    - Uses `QFileSelectorPrivate::platformSelectors()`.
    - Special-case handling for Unix variants and Linux/FreeBSD distribution names from `QSysInfo::productType()`.
  - Uses `QFINDTESTDATA(...)` for filesystem test fixtures in addition to qrc paths.
- **Dependencies**:
  - Public Qt APIs: `QFileSelector`, `QUrl`, `QTest`, `QSysInfo`, `QCoreApplication`.
  - Private APIs/headers:
    - `qfileselector_p.h`
    - `qabstractfileengine_p.h`
    - `qfsfileengine_p.h`
    - `qfilesystemengine_p.h`
- **Integration role**:
  - Acts as regression coverage for selector precedence and fallback semantics in Qt Core I/O.
  - Confirms behavior for both resource (`qrc`) and local file URLs, and that non-file/non-qrc URLs are not rewritten.
- **Risks**:
  - **Platform brittleness**: expected strings are tightly coupled to selector ordering and OS macro combinations.
  - **Private API coupling**: direct testing of `QFileSelectorPrivate` statics can break with internal API reshaping.
  - **Environment variance**: distro/product-type selectors may differ across CI environments; code mitigates by skipping distro-name expectation in one path.
- **Study notes**:
  - Map expected precedence rules from these rows to current `QFileSelector` implementation for drift detection.
  - Review whether newer platforms/selectors (post-test creation) require additional rows/fixtures.
  - Confirm static selector global-state behavior is isolated across tests in parallel test execution contexts.


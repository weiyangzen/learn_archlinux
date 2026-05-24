# Research: sources/desktop/qtbase/tests/auto/gui/painting/qpagesize/tst_qpagesize.cpp

Source group: `group-016237-5b223e73be72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/painting/qpagesize/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qpagesize` in this directory.
- **Important symbols/config**: Single entry `tst_qpagesize`.
- **Dependencies**: None (Git ignore rule only).
- **Integration role**: Keeps build artifacts out of source control for this specific auto-test folder.
- **Risks**: If binary name changes, ignore rule can become stale and artifacts may be accidentally tracked.
- **Study notes**: Confirms expected test target name used by build scripts.

### `sources/desktop/qtbase/tests/auto/gui/painting/qpagesize/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qpagesize` Qt auto-test target.
- **Important symbols/configuration**:
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`  
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Test registration via `qt_internal_add_test(tst_qpagesize ...)`
  - Source: `tst_qpagesize.cpp`
  - Compile define: `QT_USE_USING_NAMESPACE`
  - Link dependency: `Qt::Gui`
- **Dependencies**: CMake (>=3.16 in standalone path), Qt build internals, Qt Gui module.
- **Integration role**: Makes this test runnable both inside Qt’s monorepo test build and as a standalone test package.
- **Risks**: Build behavior differs by `QT_BUILD_*` flags; misconfigured standalone environment can fail discovery of `Qt6BuildInternals`.
- **Study notes**: Useful pattern for dual-mode Qt tests (in-tree + standalone).

### `sources/desktop/qtbase/tests/auto/gui/painting/qpagesize/tst_qpagesize.cpp`
- **Purpose**: Validates `QPageSize` behavior across construction modes, matching policies, unit conversion, static lookup helpers, and platform-specific Windows paper ID mappings.
- **Important symbols/configuration**:
  - Test class `tst_QPageSize` with slots: `basics`, `fuzzy`, `custom`, `statics`.
  - Uses `QTEST_APPLESS_MAIN`.
  - Matching policies exercised:
    - default fuzzy behavior,
    - `QPageSize::FuzzyOrientationMatch`,
    - `QPageSize::ExactMatch`.
  - Platform gating:
    - `#ifdef Q_OS_WIN` with `qt_windows.h`,
    - checks against constants like `DMPAPER_A4`, `DMPAPER_JENV_YOU4`, `DMPAPER_A4_ROTATED`,
    - non-Windows uses literal numeric equivalents.
- **Dependencies**:
  - Qt Test (`QTest`, `QCOMPARE`)
  - Qt Core/Global/Algorithms
  - `QtGui/QPageSize`
  - Windows headers when on Windows.
- **Integration role**: Regression coverage for paper-size identity, conversion rounding, static ID/name/key mappings, and cross-platform consistency for printing-related enums.
- **Risks**:
  - Assertions depend on exact rounding/truncation results (`sizePixels(600)` etc.), so conversion logic changes can break many checks.
  - String expectations (`name()`, custom format text) are strict; formatting changes can cause failures.
  - Hardcoded non-Windows Windows-ID numeric values rely on stable mapping table.
- **Study notes**:
  - `==` vs `isEquivalentTo()` distinction is explicitly tested (name affects equality, not equivalence).
  - Orientation-sensitive matching is a key behavior: landscape A4 is custom unless fuzzy-orientation match is requested.
  - Custom sizes are validated for key/name generation and unit conversion pathways.


# Research: sources/desktop/qtbase/tests/auto/corelib/global/q_func_info/tst_q_func_info.cpp

Source group: `group-015074-9e8295a5c1f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/global/q_func_info/.gitignore`
- **Purpose:** Ignores the generated test binary `tst_q_func_info` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_q_func_info`.
- **Dependencies:** None (Git metadata behavior only).
- **Integration role:** Keeps local/build artifacts out of version control for this specific autotest.
- **Risks:** If build output name changes, stale artifacts may stop being ignored.
- **Study notes:** Verify whether Qt’s out-of-source build layout makes this entry mostly legacy or still needed for in-tree builds.

### `sources/desktop/qtbase/tests/auto/corelib/global/q_func_info/CMakeLists.txt`
- **Purpose:** Defines and wires the `tst_q_func_info` autotest target.
- **Important symbols/config:**
  - Conditional standalone setup when not building inside full Qt: `cmake_minimum_required`, `project(...)`, `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test registration via `qt_internal_add_test(tst_q_func_info SOURCES tst_q_func_info.cpp)`.
- **Dependencies:** CMake, Qt internal build macros, `Qt6BuildInternals` package for standalone mode.
- **Integration role:** Bridges this test source into Qt’s test infrastructure in both in-tree and standalone test builds.
- **Risks:** Reliance on internal Qt CMake APIs (`qt_internal_add_test`) can be sensitive to Qt build-system refactors.
- **Study notes:** Compare with neighboring Qt tests to confirm expected minimum CMake version and standalone pattern consistency.

### `sources/desktop/qtbase/tests/auto/corelib/global/q_func_info/tst_q_func_info.cpp`
- **Purpose:** Validates basic usability and availability of `Q_FUNC_INFO` across function forms and debug/non-debug macro states.
- **Important symbols/config:**
  - Test class `tst_q_func_info` with slots: `callFunctions`, `isOfTypeConstChar`, `availableWithoutDebug`.
  - Exercised function types: free functions, static member, const member, function with args, template function, value-template function.
  - Uses `qDebug() << Q_FUNC_INFO;` to force macro expansion in multiple contexts.
  - `isOfTypeConstChar`: guarded by `#ifndef QT_NO_DEBUG`, checks conversion path `QString::fromLatin1(Q_FUNC_INFO)`.
  - `availableWithoutDebug`: temporarily defines `QT_NO_DEBUG` inside function scope and verifies `Q_FUNC_INFO` remains non-empty.
  - Harness macros: `QTEST_MAIN(tst_q_func_info)` and generated MOC include.
- **Dependencies:** `QString`, `QTest`, `QtDebug`, Qt meta-object system (`Q_OBJECT`, MOC).
- **Integration role:** Regression/safety test for core global macro behavior (`Q_FUNC_INFO`) within Qt Core test suite.
- **Risks:**
  - Test does not assert exact `Q_FUNC_INFO` text format, so compiler/platform-specific formatting regressions may go unnoticed.
  - Macro redefinition of `QT_NO_DEBUG` inside a function is unusual and could be fragile with stricter toolchains/warnings.
- **Study notes:** If deeper research is needed, inspect Qt’s `Q_FUNC_INFO` macro definition paths per compiler and how `QT_NO_DEBUG` gates related debug macros.


# Research: sources/desktop/qtbase/tests/auto/other/languagechange/tst_languagechange.cpp

Source group: `group-016428-8919293ce1a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/other/languagechange/.gitignore`
- **Purpose**: Ignores local test binary artifact `tst_languagechange`.
- **Important config**: Single ignore entry keeps generated executable out of VCS.
- **Dependencies**: None.
- **Integration role**: Supports clean working tree when building this auto test.
- **Risks**: If build output name changes, ignore rule can go stale.
- **Study notes**: Confirms test target name alignment with CMake target.

## FILE: `sources/desktop/qtbase/tests/auto/other/languagechange/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_languagechange` Qt auto test target.
- **Important symbols/configuration**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_languagechange ...)`.
  - Source: `tst_languagechange.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`.
- **Dependencies**: Qt internal test infrastructure plus private Qt modules (not just public API).
- **Integration role**: Registers this test in QtBase test suite and enables both in-tree and standalone test builds.
- **Risks**: Reliance on private modules (`*Private`) increases fragility across internal API changes.
- **Study notes**: This test is intentionally coupled to platform/theme internals, so private linkage is expected.

## FILE: `sources/desktop/qtbase/tests/auto/other/languagechange/tst_languagechange.cpp`
- **Purpose**: Verifies that runtime language change triggers translation of expected UI strings in key dialogs (`QInputDialog`, `QColorDialog`, `QFileDialog`).
- **Important symbols/configuration**:
  - `tst_languageChange`: main test class with data-driven test (`retranslatability_data` / `retranslatability`).
  - `m_layout`: initialized from `QPlatformTheme::DialogButtonBoxLayout`; skips GNOME layout due to unsuitable expected set.
  - `TransformTranslator` (`QTranslator` subclass):
    - Overrides `translate(...)` to record translation keys in `m_translations`.
    - Returns case-flipped output to ensure translation path is active.
    - `isEmpty() -> false` to force translator participation.
  - `LanguageTestStateMachine`:
    - Timer-driven state machine: install translator, then repeatedly close windows.
    - Avoids hanging modal dialogs during test.
  - Test data: explicit expected translation key sets per dialog type; includes OS-conditional expectations (`Q_OS_WIN`, `Q_OS_MACOS`).
  - File dialog branch uses `DontUseNativeDialog`, temp dir/files setup (`QTemporaryDir`, `QFile`) for deterministic widget path.
  - Global expected key always added for layout direction string (`QGuiApplication::QT_LAYOUT_DIRECTION...`).
- **Dependencies**:
  - Qt Test (`QTest`, `QTEST_MAIN`), Qt Core/Gui/Widgets.
  - Private headers: `qguiapplication_p.h`, `qthread_p.h`, `qplatformtheme.h`.
  - Runtime screen size affects color dialog expectation pruning.
- **Integration role**: Regression guard for i18n/retranslation behavior in Qt widget dialogs and platform theme text paths.
- **Risks**:
  - Platform variability: native dialogs, theme layouts, OS-specific strings, and screen geometry can affect outcomes.
  - Timing sensitivity: fixed waits (`500ms`, `2500ms`, `qWait(3000)`) may cause flakiness on slow/loaded CI.
  - String exactness: brittle against wording changes in Qt internals.
- **Study notes**:
  - Test validates **presence of expected translation lookups**, not full exhaustiveness.
  - `expected.subtract(commonTranslations)` mutates expected set; final `QVERIFY(expected.isEmpty())` asserts no missing required keys.
  - Good example of instrumenting translation calls without shipping `.qm` resources.


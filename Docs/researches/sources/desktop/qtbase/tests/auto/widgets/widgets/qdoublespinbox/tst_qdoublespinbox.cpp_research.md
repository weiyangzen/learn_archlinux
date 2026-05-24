# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qdoublespinbox/tst_qdoublespinbox.cpp

Source group: `group-016803-2ad68519a8ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qdoublespinbox/.gitignore`

- **Purpose**: Ignores the built test executable `tst_qdoublespinbox` in this test directory.
- **Important symbols/configuration**: Single ignore entry: `tst_qdoublespinbox`.
- **Dependencies**: Tied to local build artifact naming from Qt test build system.
- **Integration role**: Keeps generated binary out of version control during local/CI builds.
- **Risks**: If executable name changes, stale artifacts may no longer be ignored.
- **Study notes**: Minimal file; confirms this directory builds a standalone test target with that exact name.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qdoublespinbox/BLACKLIST`

- **Purpose**: Marks specific test(s) as excluded on specific platform(s).
- **Important symbols/configuration**:
  - Section `[editingFinished]`
  - Platform entry: `macos`
- **Dependencies**: Consumed by Qt test infrastructure’s blacklist/skip mechanism.
- **Integration role**: Prevents known-problematic `editingFinished` case from failing on macOS.
- **Risks**: Can hide regressions if the underlying issue is fixed but blacklist remains.
- **Study notes**: Aligns with focus/window-activation sensitivity visible in the test source.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qdoublespinbox/CMakeLists.txt`

- **Purpose**: Defines build configuration for `tst_qdoublespinbox`.
- **Important symbols/configuration**:
  - Conditional standalone setup (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`)
  - `find_package(Qt6BuildInternals ... STANDALONE_TEST)`
  - `qt_internal_add_test(tst_qdoublespinbox ...)`
  - Sources: `tst_qdoublespinbox.cpp`
  - Linked libs: `Qt::Gui`, `Qt::Widgets`, `Qt::WidgetsPrivate`
- **Dependencies**: Qt internal test macros and private Widgets API.
- **Integration role**: Registers this auto-test in QtBase’s widget test suite.
- **Risks**: Use of `Qt::WidgetsPrivate` couples test to internal behavior; breakage risk with private API changes.
- **Study notes**: Private linkage suggests this test intentionally validates behavior not exposed purely through public API.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qdoublespinbox/tst_qdoublespinbox.cpp`

- **Purpose**: Comprehensive behavioral regression suite for `QDoubleSpinBox` covering formatting, validation, input handling, stepping, locale behavior, and signal semantics.
- **Important symbols/configuration**:
  - `DoubleSpinBox`: test helper subclass exposing protected members (`validate`, `valueFromText`, `textFromValue`, `initStyleOption`, `lineEdit`, optionally `wheelEvent`).
  - `PressAndHoldStyle`: overrides spinbox auto-repeat style hints for deterministic press-and-hold tests.
  - `StepModifierStyle`: overrides `SH_SpinBox_StepModifier` to test modifier-driven step scaling.
  - `tst_QDoubleSpinBox`: main QObject test class with large data-driven and scenario tests.
  - `Q_DECLARE_METATYPE(QLocale::Language/Country)` for test data transport.
  - `initTestCase()`: skips all tests on Wayland due to known failures.
  - `cleanup()`: asserts no leaked top-level widgets and locale reset to `QLocale::c()`.
- **Dependencies**:
  - Qt Test (`QTest`, `QTestEventList`, `QSignalSpy`, `QTRY_VERIFY`), Widgets (`QDoubleSpinBox`, `QLineEdit`, `QStyle`), locale (`QLocale`, internal `QSystemLocale` path under build guards), and platform conditionals (`Q_OS_MACOS`, `QT_CONFIG(...)`).
- **Integration role**:
  - Guards widget correctness across:
    - Value/range/decimals/prefix-suffix/special text behavior.
    - Keyboard tracking, wrapping, read-only behavior.
    - Locale-sensitive parsing/formatting (C, German, Norwegian, custom/system locale).
    - Undo/redo, focus-loss and `editingFinished`, `returnPressed`.
    - Wheel and button stepping with configurable modifier semantics.
    - Adaptive decimal stepping over positive/negative magnitudes.
    - Historical bug regressions (`task*`, `taskQTBUG_*` methods).
- **Risks**:
  - **Platform flakiness**: focus/activation-dependent tests (`editingFinished`, exposure waits) and explicit Wayland skip indicate fragility under window-system variance.
  - **Behavior tied to internals/styles**: private APIs and style-hint overrides may break with toolkit internals.
  - **Locale/global state coupling**: several tests mutate global default locale; guarded with `qScopeGuard`, but failures before restoration could cascade.
  - **Large matrix tests**: modifier/source permutations increase runtime and brittleness if event synthesis semantics change.
- **Study notes**:
  - Strong use of data-driven tests (`*_data`) to encode edge cases and regression matrices.
  - `BLACKLIST` specifically maps to `editingFinished` instability on macOS.
  - Good examples of testing widget semantics without direct implementation access, except where private/internal hooks are intentionally used.


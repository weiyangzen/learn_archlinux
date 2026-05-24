# Research: sources/desktop/qtbase/tests/auto/widgets/dialogs/qmessagebox/tst_qmessagebox.cpp

Source group: `group-016707-edc31dc1f66e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/dialogs/qmessagebox/.gitignore`

- **Purpose**: Ignores the built test executable `tst_qmessagebox`.
- **Important symbols/config**: Single ignore entry `tst_qmessagebox`.
- **Dependencies**: None (Git ignore metadata only).
- **Integration role**: Keeps generated test binary out of source control for this test directory.
- **Risks**: If build output name changes, stale binaries may become unignored.
- **Study notes**: Confirms this directory is intended to build a standalone test target with that exact name.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/dialogs/qmessagebox/CMakeLists.txt`

- **Purpose**: Defines build logic for the `tst_qmessagebox` auto test.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Requires `Qt6BuildInternals` with `STANDALONE_TEST` component when outside full Qt build.
  - Test target via `qt_internal_add_test(tst_qmessagebox ...)`.
  - Source: `tst_qmessagebox.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`.
- **Dependencies**:
  - Qt internal/private APIs (not just public Widgets API), especially GUI private infrastructure.
- **Integration role**: Hooks this test into Qt’s internal test system and allows both in-tree and standalone execution modes.
- **Risks**:
  - Private library linkage can break with internal API churn.
  - Build behavior differs depending on standalone vs in-tree flags.
- **Study notes**: Presence of private libs aligns with tests that inspect native-dialog/theme behavior and internal polish timing.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/dialogs/qmessagebox/tst_qmessagebox.cpp`

- **Purpose**: Comprehensive behavioral regression suite for `QMessageBox`, including button semantics, default/escape behavior, static APIs, deprecated compatibility, signal emission, sizing/layout, native-vs-widget dialog paths, and destruction lifecycle.
- **Important symbols/config**:
  - **Test class**: `tst_QMessageBox` with many `private slots` test cases and data-driven variants.
  - **Modal automation helper**: `ExecCloseHelper` uses timer + active window/modal detection to auto-close dialogs via key events or `close()` (`CloseWindow = -1`).
  - **Subclass probes**:
    - `tst_ResizingMessageBox` captures `resizeEvent` to verify detail expansion resizing behavior.
    - `OverridingMessageBox` overrides `done(int)` to validate result propagation.
    - `MessageBox` overrides `event()` to detect `QEvent::Polish` and option defaults.
  - **Global data setup**:
    - `initTestCase_data()` introduces `useNativeDialog` matrix based on `QPlatformTheme::usePlatformNativeDialog`.
    - `init()` toggles `Qt::AA_DontUseNativeDialogs` accordingly.
  - **Meta-type plumbing**:
    - `Q_DECLARE_METATYPE` for function pointer signal signatures, button-role sets, and `std::function` button creators used in data-driven signal tests.
  - **Compatibility blocks**:
    - `QT_WARNING_DISABLE_DEPRECATED`, `QT_DEPRECATED_SINCE(6, 2)` sections preserve legacy API behavior checks.
- **Dependencies**:
  - Qt Test framework (`QTest`, `QSignalSpy`, `QTRY_VERIFY`, data tables).
  - Widgets stack (`QMessageBox`, `QDialogButtonBox`, `QPushButton`).
  - GUI internals/private headers (`qplatformtheme.h`, `qguiapplication_p.h`).
  - Platform conditionals (`Q_OS_MACOS`, `Q_OS_OHOS`) affecting timing and feature expectations.
- **Integration role**:
  - Serves as a regression safety net for dialog logic across platform/native backends.
  - Validates behavior relied on by both modern and legacy API consumers.
  - Exercises edge cases from historical bugs (e.g., QTBUG references).
- **Risks**:
  - **Flakiness risk**: Timing/event-loop dependent checks (`QTimer`, `qWaitForWindowExposed`, modal activation waits).
  - **Platform divergence**: Multiple OS-specific branches and native-dialog skips can hide backend-specific regressions.
  - **Private API coupling**: Use of private theme/application APIs increases maintenance burden when internals evolve.
  - **Legacy coverage fragility**: Deprecated overload checks may need frequent guarding updates as APIs age out.
- **Study notes**:
  - Key behavioral clusters to track:
    - Default vs escape button auto-detection and precedence.
    - `clickedButton()` state before/during/after `exec()`.
    - Accepted/rejected signal mapping by `ButtonRole`.
    - Native dialog option semantics (`DontUseNativeDialog`) and polish-time effects.
    - Lifecycle correctness when parent/child destruction should close native windows.
  - `ExecCloseHelper` is central test infrastructure; understanding its active-window heuristics is critical for debugging failures.


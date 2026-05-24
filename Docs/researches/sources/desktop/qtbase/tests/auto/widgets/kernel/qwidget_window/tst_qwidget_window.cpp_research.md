# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget_window/tst_qwidget_window.cpp

Source group: `group-016770-cf115e5b8fee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget_window/.gitignore`
- **Purpose**: Ignore the built test binary `tst_qwidget_window` in this test directory.
- **Important symbols/config**: Single ignore pattern: `tst_qwidget_window`.
- **Dependencies**: None (Git metadata only).
- **Integration role**: Keeps repo clean when building/running this Qt autotest locally.
- **Risks**: Minimal; if binary name changes, stale artifacts may stop being ignored.
- **Study notes**: Confirms this folder is intended to build a standalone test executable with that exact name.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget_window/BLACKLIST`
- **Purpose**: Platform/environment-specific suppression list for flaky or known-failing test cases.
- **Important symbols/config**:
  - Test-case sections like `[tst_move_show]`, `[setWindowState:maximized]`.
  - Platform selectors: `android`, `wayland`, `xcb ubuntu-24.04`.
  - Bug references: `QTBUG-87412`, `QTBUG-129026`.
- **Dependencies**: Qt test blacklist mechanism and platform detection in CI/runtime.
- **Integration role**: Prevents known regressions from failing the whole suite on unsupported/unstable backends.
- **Risks**:
  - Can hide real regressions if entries are left in place after fixes.
  - Environment-specific filters (`xcb ubuntu-24.04`) can become outdated as OS/window manager behavior changes.
- **Study notes**: Heavy exclusions on Android and Wayland align with many `QSKIP` branches in the source test file.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget_window/CMakeLists.txt`
- **Purpose**: Build definition for `tst_qwidget_window`.
- **Important symbols/config**:
  - Conditional standalone setup using `Qt6BuildInternals` + `STANDALONE_TEST`.
  - `qt_internal_add_test(tst_qwidget_window ...)`.
  - Sources: `tst_qwidget_window.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::TestPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**: Qt internal/private modules and Qt test infra.
- **Integration role**: Registers this as an internal Qt Widgets kernel autotest; private libs indicate deep behavior validation, not public API-only tests.
- **Risks**:
  - Private API coupling (`*Private`) increases maintenance burden across Qt internals changes.
  - Standalone and in-tree build modes may diverge if internals change.
- **Study notes**: The private links explain why the test can reach `QWindowPrivate`, `QGuiApplicationPrivate`, and QPA interfaces.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/kernel/qwidget_window/tst_qwidget_window.cpp`
- **Purpose**: Comprehensive regression and behavior test suite for `QWidget` top-level/native-window interaction (`QWidgetWindow`) across show/hide/move/resize, state transitions, DnD, event routing, and destruction/lifecycle edge cases.
- **Important symbols/config**:
  - Test class: `tst_QWidget_window` with many targeted slots (often tied to QTBUG IDs).
  - DPI-tolerant position comparison helpers: `qFuzzyCompareWindowPosition`, `msgPointMismatch`, `m_fuzz` from `QHighDpiScaling`.
  - Repeated platform guards:
    - Runtime `QSKIP` for Wayland in several tests.
    - Platform-specific support checks (`xcb/windows/cocoa/...`) and capability gates.
  - Key helper classes:
    - `PaintTestWidget`, `ResizeWidget`, `MoveWidget`, `EventFilter`, `DnDEventLoggerWidget`, `DnDEventRecorder`, `DropTarget`, `ReparentSelfOnDropWidget`, `ResizedOnShowEventWidget`, `CreateDestroyWidget`.
  - Uses private/internal APIs:
    - `QWindowPrivate`, `QGuiApplicationPrivate`, `QPlatformIntegration`, `QWindowSystemInterface`, `QHighDpi` utilities.
- **Dependencies**:
  - Qt Widgets + Gui + Test modules, plus private headers/QPA abstractions.
  - Window-system behavior (WM/compositor/platform plugin specifics) strongly affects assertions.
- **Integration role**:
  - Guards cross-layer contracts between `QWidget` and `QWindow` backends.
  - Encodes bug-history regressions (QTBUG references) as executable checks.
  - Validates event semantics (spontaneous close/hide, DnD sequences, focus reset on destruction, show/hide state flags).
- **Risks**:
  - High flake potential due to timing/event-loop dependence (`qWait`, `QTRY_*`, cursor/activation assumptions).
  - Platform divergence (Wayland/X11/macOS/windows differences) can cause false failures or broad skips.
  - Internal API reliance may break on refactors even if user-visible behavior is unchanged.
  - Global app-state mutations (`setApplicationName`, app attributes) need strict cleanup discipline.
- **Study notes**:
  - The file is best read by test theme:
    1. Geometry/state propagation (`move/resize/show`, min/max size, `setWindowState`).
    2. Title/filepath semantics.
    3. Paint/expose/regression scenarios.
    4. DnD routing, propagation, and destructive edge case (reparent-on-drop).
    5. Event counts/filters and close/show/hide balancing.
    6. Native handle lifecycle/recreate/destroy cleanup and focus-object reset.
  - Many expectations are intentionally backend-conditional; blacklist + in-test `QSKIP` are both part of stabilization strategy.


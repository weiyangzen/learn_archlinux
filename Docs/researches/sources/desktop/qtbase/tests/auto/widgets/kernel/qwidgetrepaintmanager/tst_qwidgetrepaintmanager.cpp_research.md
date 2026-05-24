# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetrepaintmanager/tst_qwidgetrepaintmanager.cpp

Source group: `group-016773-b2a852bcc55a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### File: [sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetrepaintmanager/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetrepaintmanager/CMakeLists.txt)
- **Purpose**: Defines the `tst_qwidgetrepaintmanager` Qt auto-test target and supports both in-tree Qt builds and standalone test builds.
- **Important configuration/symbols**:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`: bootstrap path for standalone invocation.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`: pulls Qt test infrastructure.
  - `qt_internal_add_test(...)`: registers one test source file and links internal/private Qt libs.
- **Dependencies**:
  - Public/private modules: `Qt::Gui`, `Qt::Widgets`, plus `Qt::CorePrivate`, `Qt::GuiPrivate`, `Qt::WidgetsPrivate`, `Qt::TestPrivate`.
- **Integration role**:
  - Build-system glue that enables test coverage of repaint manager internals; private lib links indicate intentional white-box testing.
- **Risks**:
  - Tight coupling to private APIs can break with Qt internal refactors.
  - Standalone/in-tree conditional logic can hide environment-specific build failures.
- **Study notes**:
  - Treat this as an internal regression test target, not portable sample code.
  - Private link set is a signal that test assertions depend on `QWidgetPrivate`/repaint manager internals.

### File: [sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetrepaintmanager/tst_qwidgetrepaintmanager.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/kernel/qwidgetrepaintmanager/tst_qwidgetrepaintmanager.cpp)
- **Purpose**: Regression and behavior test suite for `QWidgetRepaintManager`, covering dirty-region calculation, child overlap/moves, scroll optimization, paint-on-screen behavior, and RHI surface/backing-store selection paths.
- **Important symbols/configuration**:
  - Helper widgets:
    - `TestWidget`: records `paintedRegions`, tracks `UpdateRequest`, provides `waitForPainted()` synchronization.
    - `OpaqueWidget`: sets `WA_OpaquePaintEvent` to test opacity-driven repaint optimization.
    - `Draggable`, `TestScene`: construct overlap/obscuration scenarios for move/dirty tests.
    - `PaintOnScreenWidget`: `paintEngine() == nullptr` to force paint-on-screen semantics.
    - `RhiWidgetPrivate`/`RhiWidget`: inject per-widget `QPlatformBackingStoreRhiConfig`.
  - Test cases:
    - Core: `basic`, `children`, `opaqueChildren`, `staticContents`, `scroll`, `paintOnScreenUpdates`, `evaluateRhi`, `rhiRecreateMaintainsWindowProperties`.
    - Internal-only (`QT_BUILD_INTERNAL`): `scrollWithOverlap`, `overlappedRegion`, `fastMove`, `moveAccross`, `moveInOutOverlapped`.
  - Private/internal probes:
    - `QWidgetPrivate::get(...)`, `QWidgetRepaintManager::dirtyRegion()/dirtyWidgetList()/isDirty()`.
    - Backing-store image comparison via `QPlatformBackingStore::toImage()` vs `QWidget::grab()`.
  - Platform gating:
    - Frequent `QSKIP`/capability checks for Android, static-contents support, RHI/OpenGL/Metal availability.
    - `QEXPECT_FAIL` used where known limitations/bugs exist.
- **Dependencies**:
  - Qt Widgets/Test plus private headers: `qwidget_p.h`, `qwidgetrepaintmanager_p.h`, `qguiapplication_p.h`, `qhighdpiscaling_p.h`, QPA interfaces.
  - Optional graphics backend features under `QT_CONFIG(opengl)` and `QT_CONFIG(metal)`.
- **Integration role**:
  - Acts as a high-sensitivity regression net around repaint scheduling and backend selection logic, especially where public API behavior depends on private dirty-region heuristics and platform backends.
- **Risks**:
  - Flakiness from async paint timing (`qWaitFor`, event-loop draining) and backend differences.
  - Platform-specific expectations can become stale as QPA/backing-store implementations evolve.
  - White-box assertions on private state may fail after benign internal refactors.
  - Image-equality comparisons can be brittle due to DPI/surface-format differences.
- **Study notes**:
  - Focus first on invariant patterns: opaque vs non-opaque child invalidation, scroll fast-path vs repaint fallback, and native/non-native widget effects on RHI adoption.
  - `evaluateRhi()` is the key matrix test for surface type transitions and `usesRhiFlush` ownership across parent/child/native boundaries.
  - Internal-only section is valuable for understanding dirty-region correctness under overlap and movement edge cases.


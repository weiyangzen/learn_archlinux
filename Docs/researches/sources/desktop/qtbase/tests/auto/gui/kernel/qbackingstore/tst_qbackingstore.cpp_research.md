# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qbackingstore/tst_qbackingstore.cpp

Source group: `group-016185-4d540b0335c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/tests/auto/gui/kernel/qbackingstore/BLACKLIST](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/kernel/qbackingstore/BLACKLIST)
- **Purpose:** Disables `flush` test on `wayland`.
- **Important config:** Section `[flush]` with entry `wayland` means only that testcase/backend combo is excluded.
- **Integration role:** Test-runner policy file controlling platform-specific expectations for this test target.
- **Risks:** Can hide real regressions on Wayland if exclusion becomes stale; should be periodically revalidated.
- **Study notes:** Treat as execution metadata, not source logic.

### [sources/desktop/qtbase/tests/auto/gui/kernel/qbackingstore/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/kernel/qbackingstore/CMakeLists.txt)
- **Purpose:** Builds Qt autotest `tst_qbackingstore`.
- **Important symbols/configuration:**
  - Conditional standalone setup when not building inside full Qt tree.
  - `qt_internal_add_test(tst_qbackingstore ...)` with source `tst_qbackingstore.cpp`.
  - Links `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.
- **Dependencies:** Requires Qt test build internals (`Qt6BuildInternals`, `STANDALONE_TEST`) for standalone mode.
- **Integration role:** Wires this test into Qt’s internal test infrastructure with access to private APIs.
- **Risks:** Reliance on private modules means tighter coupling to Qt internals and potential breakage across refactors.
- **Study notes:** This file defines build/test harness boundaries; behavior details live in the test source.

### [sources/desktop/qtbase/tests/auto/gui/kernel/qbackingstore/tst_qbackingstore.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/kernel/qbackingstore/tst_qbackingstore.cpp)
- **Purpose:** Regression/smoke coverage for `QBackingStore` behavior: resize, painting, flushing, scrolling, static contents, and DPR handling.
- **Important symbols/configuration:**
  - `tst_QBackingStore` test class with slots: `resize`, `paint`, `scrollRectInImage`, `scroll`, `flush`, `staticContents`.
  - Data-driven configs:
    - `initTestCase_data`: swap behavior (`SingleBuffer`, `DoubleBuffer`) via global `QSurfaceFormat`.
    - `flush_data`: window states (`normal`, `maximized`, `fullscreen`).
  - Internal helper declaration: `qt_scrollRectInImage(QImage&, QRect, QPoint)` tested via varied edge-case inputs.
  - Local `Window` subclass uses `QBackingStore` in `resizeEvent`/`paintEvent` to exercise flush under real window exposure.
- **Dependencies:**
  - Public GUI APIs: `QWindow`, `QBackingStore`, `QPainter`, `QImage`.
  - Private/platform APIs: `qplatformbackingstore.h`, `qplatformintegration.h`, `QGuiApplicationPrivate`.
  - Qt Test framework (`QTest`, `QTRY_VERIFY`, `QSKIP`, `QCOMPARE`).
- **Integration role:** Validates backend-specific backing-store implementations (including QPA capabilities) and catches crashes/incorrect pixel movement across paint/scroll/resize workflows.
- **Risks:**
  - Platform variability: many paths skip when `toImage()` or scrolling/static-contents capability is unsupported, reducing effective coverage.
  - DPR assumptions: pixel checks multiply coordinates by DPR and pass to integer pixel APIs; non-integer DPR environments may be sensitive.
  - Wayland-specific flush exclusion (from BLACKLIST) leaves a backend gap.
- **Study notes:**
  - Several checks are “should not crash” smoke guards, complementing strict pixel assertions.
  - `staticContents()` specifically verifies preserved old region after resize plus repaint of only newly exposed region.


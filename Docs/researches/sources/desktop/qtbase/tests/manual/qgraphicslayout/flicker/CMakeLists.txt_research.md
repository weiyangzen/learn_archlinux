# Research: sources/desktop/qtbase/tests/manual/qgraphicslayout/flicker/CMakeLists.txt

Source group: `group-017234-267955420ccb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/flicker/CMakeLists.txt`
- **Purpose:** Defines a Qt manual test executable `flicker` in the CMake-based Qt build.
- **Important symbols/configuration:** `qt_internal_add_manual_test(flicker ...)`; marks test as manual, includes `GUI`, sources `main.cpp`, `window.cpp/.h`, links `Qt::Gui` and `Qt::Widgets`.
- **Dependencies:** Qt internal CMake API + widget/graphics modules.
- **Integration role:** Entry for modern Qt (CMake) test builds; this is the authoritative build path in current Qt trees.
- **Risks:** Uses internal macro (`qt_internal_*`), so portability outside Qt’s superbuild is limited.
- **Study notes:** Compare with `flicker.pro` to understand qmake-to-CMake migration parity.

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/flicker/flicker.pro`
- **Purpose:** Legacy qmake project definition for the same manual test.
- **Important symbols/configuration:** `QT += widgets`, `HEADERS += window.h`, `SOURCES += main.cpp window.cpp`.
- **Dependencies:** qmake toolchain + Qt Widgets module.
- **Integration role:** Backward compatibility for qmake-based workflows; mirrors CMake source set.
- **Risks:** Dual build definitions can drift over time if one file is updated and the other is not.
- **Study notes:** Useful for historical build system behavior; minimal config suggests runtime behavior is fully in code.

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/flicker/main.cpp`
- **Purpose:** App bootstrap for the manual flicker/relayout test UI.
- **Important symbols/configuration:** `QApplication app`, heap allocation of `Window`, fixed initial size `800x600`, `app.exec()`.
- **Dependencies:** Qt application loop and `Window` class from `window.h`.
- **Integration role:** Thin launcher; all benchmark/relayout logic is delegated to `Window` and `SlowWidget`.
- **Risks:** `Window` is heap-allocated without explicit parent/delete; lifetime is effectively process lifetime (acceptable for test app).
- **Study notes:** No CLI/config parsing; all tuning is interactive via UI controls.

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/flicker/window.cpp`
- **Purpose:** Implements `SlowWidget::setGeometry` instrumentation and benchmark iteration control.
- **Important symbols/configuration:** `Statistics` tracking (`setGeometryTracker`, `setGeometryCount`, `currentBenchmarkIteration`, timer/result label), `relayoutClicked` gate, re-trigger path via `m_window->doAgain()`.
- **Dependencies:** `QGraphicsWidget::setGeometry`, `QDebug`, `Window` UI controls (`m_depthSpinBox`, `m_benchmarkIterationsSpinBox`).
- **Integration role:** Core measurement hook: counts geometry propagation across depth and repeats relayout until configured iterations complete.
- **Risks:** Calls `doAgain()` synchronously from `setGeometry`; can create tight re-entrant update loops and UI starvation under heavy settings.
- **Study notes:** Completion condition is based on `setGeometryTracker.count() == depth`, i.e., one hit per distinct widget per iteration.

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/flicker/window.h`
- **Purpose:** Declares the full manual test UI, benchmark state, and custom graphics widget behavior.
- **Important symbols/configuration:**  
  - `Statistics`: counters/timer/sleep settings and `sleep()` using `QThread::msleep`.  
  - `SlowWidget`: overrides `event()` (delays on `QEvent::LayoutRequest`), `paint()`, and `setGeometry()`.  
  - `Window`: auto-connected slots via `connectSlotsByName`, controls for depth/sleep/iterations, toggle for `QGraphicsLayout::setInstantInvalidatePropagation`.
- **Dependencies:** Qt Widgets + Graphics View framework (`QGraphicsScene`, `QGraphicsWidget`, `QGraphicsLinearLayout`, `QGraphicsLayout`).
- **Integration role:** Builds nested widget/layout chain according to depth; button-triggered size toggling drives repeated relayout to expose flicker/propagation characteristics.
- **Risks:**  
  - GUI-thread blocking sleep in `event()` can freeze responsiveness and distort timing realism.  
  - Constructor uses local `QGraphicsView *m_view = ...`, shadowing member `m_view` (member remains uninitialized).  
  - Many members are public, increasing accidental external mutation risk (test code style, but fragile).
- **Study notes:** `on_depthSpinBox_valueChanged` reconstructs the hierarchy from scratch and seeds grayscale brushes by depth; initial `setValue(20)` intentionally triggers setup through the slot.


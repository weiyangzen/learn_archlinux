# Research: sources/desktop/qtbase/tests/manual/wasm/rasterwindow/rasterwindow.cpp

Source group: `group-017364-187c246a498d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/rasterwindow/CMakeLists.txt`

- **Purpose:** Declares a Qt manual test target named `rasterwindow` for the WASM manual-test area.
- **Important symbols/configuration:** `qt_internal_add_manual_test(rasterwindow ...)` with `GUI`, sources `main.cpp` + `rasterwindow.cpp`, link deps `Qt::Core` and `Qt::Gui`.
- **Dependencies:** Qt internal CMake API plus Core/Gui modules; no Widgets.
- **Integration role:** Build-system entry point that registers this test executable inside QtBase’s manual test suite.
- **Risks:** Uses internal macro (`qt_internal_add_manual_test`), so portability outside Qt’s own build system is limited.
- **Study notes:** Confirms this is intentionally a manual/interactive test, not an automated unit test.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/rasterwindow/main.cpp`

- **Purpose:** Minimal app bootstrap: creates `QGuiApplication`, instantiates `RasterWindow`, shows it, enters event loop.
- **Important symbols/configuration:** `QGuiApplication`, `RasterWindow`, `app.exec()`.
- **Dependencies:** `<QtGui>` and local `rasterwindow.h`.
- **Integration role:** Runtime entrypoint for exercising the custom `QRasterWindow` subclass behavior in WASM/manual runs.
- **Risks:** No CLI/config handling; always opens one window and runs indefinitely until closed.
- **Study notes:** Confirms testing focus is event/render behavior inside `RasterWindow`, not application orchestration.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/rasterwindow/rasterwindow.cpp`

- **Purpose:** Implements an interactive raster-rendered window that visualizes event frequency, timer ticks, FPS, geometry, DPR, and input-driven panning.
- **Important symbols/configuration:**
  - Constructor disables alpha via `QSurfaceFormat::setAlphaBufferSize(0)` for fill-cost savings.
  - 1s `QTimer` updates `m_timeoutCount`, snapshots `m_fps` from `m_frameCount`, resets frame counter, triggers repaint.
  - `paintEvent` draws checker tiles with `QPainter`, offset by `m_offset`, then overlays diagnostic text.
  - Broad event override set (`expose`, focus, hide/show, key, mouse, move/resize, tablet/touch, wheel) logs and increments counters.
  - `wheelEvent` uses `pixelDelta()`; mouse drag pans via `m_offset`.
  - `incrementEventCount()` increments and calls `update()`.
- **Dependencies:** `QRasterWindow`, `QPainter`, `QTimer`, event classes, `QScreen`, geometry/devicePixelRatio APIs from QtGui/Core.
- **Integration role:** Core behavior under test; acts as a diagnostics surface for WASM/event-delivery and raster paint behavior.
- **Risks:**
  - Very verbose `qDebug()` in nearly every event may distort performance/timing and flood logs.
  - `incrementEventCount()` calling `update()` on every event can cause repaint amplification under heavy input.
  - `wheelEvent` relying on `pixelDelta()` may yield zero on devices/platforms that only provide angle deltas.
  - Frame count (`m_fps`) is coarse (1-second bucket), acceptable for manual diagnostics but not precise profiling.
- **Study notes:** Good probe for validating event plumbing and repaint responsiveness; less suitable for benchmarking due to intentional instrumentation overhead.

## FILE: `sources/desktop/qtbase/tests/manual/wasm/rasterwindow/rasterwindow.h`

- **Purpose:** Declares `RasterWindow` as a `QRasterWindow` subclass with custom painting and comprehensive event interception.
- **Important symbols/configuration:**
  - Overrides for paint plus many input/window lifecycle events.
  - Private counters/state: `m_eventCount`, `m_timeoutCount`, `m_frameCount`, `m_fps`, drag offsets, pressed flag.
  - Helper `incrementEventCount()`.
  - Commented-out `nativeEvent` hint suggests prior/possible platform-specific event experimentation.
- **Dependencies:** `<QtGui>` umbrella include; inheritance from `QRasterWindow`.
- **Integration role:** Defines the diagnostic interface used by `main.cpp`; structure matches implementation file exactly.
- **Risks:** Uses `virtual` but not `override`, so signature drift would be less compiler-enforced than modern style.
- **Study notes:** Class is intentionally stateful and inspection-oriented, optimized for manual observation rather than abstraction/reuse.


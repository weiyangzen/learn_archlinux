# Research: sources/desktop/qtbase/tests/manual/highdpi/pixelgadget/pixelgadget.pro

Source group: `group-017194-aabac3d447ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/highdpi/pixelgadget/CMakeLists.txt`

- **Purpose**: Declares `pixelgadget` as a Qt manual test binary under `tests/manual/highdpi`, aimed at interactive DPI/pixel rendering inspection.
- **Important symbols/config**:
  - Standalone guard: `if (NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets local `project(...)` + `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Target declaration: `qt_internal_add_manual_test(pixelgadget ...)`.
  - Modules: `GUI`, links `Qt::Gui` and `Qt::Widgets`.
- **Dependencies**: Qt internal test CMake API (`qt_internal_add_manual_test`), Qt Gui/Widgets libs, Qt6 build internals for standalone mode.
- **Integration role**: Makes this test runnable both inside qtbase’s internal build and in standalone test contexts.
- **Risks**:
  - Relies on internal Qt build macros; portability outside Qt’s build ecosystem is limited.
  - Divergence risk with `.pro` build path if one side changes and the other is not updated.
- **Study notes**:
  - Compare with sibling high-DPI manual tests to understand common internal test wiring patterns.
  - Verify how `QT_BUILD_STANDALONE_TESTS` is expected to be set in current CI/dev workflows.

---

### `sources/desktop/qtbase/tests/manual/highdpi/pixelgadget/main.cpp`

- **Purpose**: Interactive visualization tool to inspect how painting maps between device-independent coordinates and device pixels under scaling, offsetting, clipping, and antialiasing.
- **Important symbols/config**:
  - `PixelGridViewWidget`: Renders enlarged pixel grid from a `QImage`, optionally overlays DIP grid, DP grid, and recorded clip rectangles.
  - `PixelGadgetWidget`: UI controls + rendering pipeline; updates sample image on every control change.
  - Content modes: `<empty>`, `lines`, `CE_ShapedFrame (fusion)`, `CC_ScrollBar (fusion)`.
  - Paint knobs: start point, scale, antialiasing, `+0.5` offset, “Device Pixel Aligned Painting”, clipping.
  - High-DPI app config in `main()`:
    - `Qt::AA_EnableHighDpiScaling`
    - `PassThrough` scale factor rounding policy.
- **Dependencies**:
  - Qt Widgets/Gui classes: `QPainter`, `QImage`, layouts, controls, `QStyleOption*`, `QStyleFactory`.
  - Fusion style rendering for deterministic style primitives (`CE_ShapedFrame`, `CC_ScrollBar`).
- **Integration role**:
  - Manual diagnostics utility for Qt rendering behavior; not an automated assert-based test.
  - Produces `sampleimage.png` for inspection/debug artifact.
- **Risks**:
  - `startY` min/max is likely misconfigured (calls `startX->setMinimum/Maximum` twice instead of `startY`), causing unintended Y-range behavior.
  - `QStyleFactory::create("fusion")` objects are not explicitly deleted; small leak risk during repeated redraws.
  - Uses `geometry().size()` in paint path; `size()` is typically safer/clearer for widget-local dimensions.
  - Clipping/debug rect logic uses `boundingRect()` of regions, which can hide non-rectangular clip complexity.
  - Manual test only: behavior regressions depend on human observation.
- **Study notes**:
  - Trace transform order (`scale` then `translate` plus subpixel offsets) to understand coordinate-space effects.
  - Compare `qCeil` vs `qRound` branch (commented) for device-pixel alignment semantics.
  - Check whether AA/high-DPI attributes differ across Qt versions/platform plugins.

---

### `sources/desktop/qtbase/tests/manual/highdpi/pixelgadget/pixelgadget.pro`

- **Purpose**: Legacy qmake project file for building the same manual test.
- **Important symbols/config**:
  - `QT += widgets`
  - `SOURCES += main.cpp`
- **Dependencies**: qmake toolchain + Qt Widgets module.
- **Integration role**: Alternate build entrypoint (non-CMake environments or legacy workflows).
- **Risks**:
  - Minimal config may drift from CMake target settings over time.
  - No explicit high-DPI/test metadata here; behavior relies entirely on source code/runtime defaults.
- **Study notes**:
  - Confirm whether qmake path is still exercised in this repository; if not, stale config risk increases.


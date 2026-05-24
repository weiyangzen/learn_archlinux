# Research: sources/desktop/qtbase/tests/benchmarks/gui/painting/drawtexture/tst_drawtexture.cpp

Source group: `group-016975-cf9ed9b0f496`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/gui/painting/drawtexture/CMakeLists.txt`
- **Purpose**: Declares the GUI painting benchmark target `tst_bench_drawtexture` in Qt’s internal test build.
- **Important symbols/configuration**:
  - `qt_internal_add_benchmark(...)`: Qt internal CMake helper for benchmark executables.
  - `SOURCES`: only `tst_drawtexture.cpp`.
  - `LIBRARIES`: links `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Test`.
- **Dependencies**:
  - Public GUI/test APIs (`Qt::Gui`, `Qt::Test`) plus private GUI internals (`Qt::GuiPrivate`), indicating benchmark may rely on behavior near rendering internals.
- **Integration role**:
  - Hooks this benchmark into QtBase’s benchmark suite; expected to run under Qt Test benchmark harness and contribute performance regression signal for image drawing/transform paths.
- **Risks**:
  - Private module dependency (`Qt::GuiPrivate`) can be more brittle across internal refactors.
  - Benchmark comparability depends on consistent build/runtime backend settings, not captured here.
- **Study notes**:
  - Entry point is minimal; all meaningful behavior is in `tst_drawtexture.cpp`.

---

### `sources/desktop/qtbase/tests/benchmarks/gui/painting/drawtexture/tst_drawtexture.cpp`
- **Purpose**: Microbenchmark of `QPainter::drawImage` under multiple geometric transforms, source/target `QImage` formats, and smoothing on/off.
- **Important symbols/configuration**:
  - `Q_DECLARE_METATYPE(QImage::Format)`: enables format use in Qt test data tables.
  - `SIZE` (`400`): canonical target canvas size and transform geometry basis.
  - Data providers:
    - `simpleUpscale_data`, `downscale_data`, `upscale_data`, `rotate_data`, `perspective_data`.
    - Smooth variants (`*_Smooth_data`) reuse same datasets.
  - Core benchmark path:
    - `createImage(...)`: builds gradient ellipse source image, optional antialiasing.
    - `paint(bool smooth)`: fetches row data, prepares source/target images, sets painter hints/world transform, benchmarks `p.drawImage(0,0,sourceImage)` inside `QBENCHMARK`.
  - Test entry: `QTEST_MAIN(tst_DrawTexture)`.
- **Dependencies**:
  - Qt Test (`QTest`, `QBENCHMARK`, `QFETCH`, data-row API).
  - Qt GUI painting stack (`QPainter`, `QImage`, `QTransform`, gradients, brushes).
- **Integration role**:
  - Exercises raster/image conversion and transform pipelines across representative formats:
    - `RGB32`, `ARGB32`, `ARGB32_Premultiplied`, `RGBA8888_Premultiplied`, `RGB16`, `RGB30`.
  - Covers affine and perspective transforms, flips, rotations, large scaling factors, and smoothing toggles to detect performance regressions in draw/transform/composition paths.
- **Risks**:
  - Result sensitivity to platform paint engine/backend and CPU SIMD capabilities; cross-machine numbers are not directly comparable.
  - `rect = transform.inverted().mapRect(rect)` for affine only; non-affine cases use default source size, so workload geometry differs by transform class.
  - Smooth toggles affect both source generation (`Antialiasing`) and draw path (`SmoothPixmapTransform` + `Antialiasing`), so benchmark captures combined effect, not isolated resampling cost.
  - Single draw call in benchmark loop may underrepresent batched/real-world painting behavior.
- **Study notes**:
  - Dataset design is the key artifact: each transform family intentionally combines format conversion and geometry stress.
  - Commented-out `targetImage.save(...)` is useful for visual validation when modifying transforms or source generation.
  - Good file to trace when investigating Qt raster path regressions tied to `drawImage` + transform + format conversion.


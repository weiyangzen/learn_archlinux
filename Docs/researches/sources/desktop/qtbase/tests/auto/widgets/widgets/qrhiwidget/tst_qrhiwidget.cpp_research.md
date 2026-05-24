# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qrhiwidget/tst_qrhiwidget.cpp

Source group: `group-016825-e2c239ad1b76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qrhiwidget/BLACKLIST`

- **Purpose**: Declares platform-specific expected failures/skips for the `qrhiwidget` auto test suite.
- **Important configuration**: Test case `grabFramebufferWhileStillInvisible` is blacklisted on `windows arm`, linked to `QTBUG-138249` and `QTBUG-138252`.
- **Dependencies**: Qt test blacklist mechanism (parsed by Qt test infrastructure during CI/test runs).
- **Integration role**: Prevents known flaky/broken scenario from failing CI on a specific platform/arch combination while bugs remain open.
- **Risks**: Blacklist entries can become stale and mask regressions if not revisited after bug fixes.
- **Study notes**: Track the two bug IDs and verify whether Windows ARM behavior has stabilized; remove or narrow blacklist when fixed.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qrhiwidget/CMakeLists.txt`

- **Purpose**: Build definition for `tst_qrhiwidget`.
- **Important symbols/config**:
- `qt_internal_add_test(tst_qrhiwidget ...)` registers the test.
- Links to `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`.
- `file(GLOB_RECURSE ... data/*)` collects shader/data assets as `TESTDATA`.
- `BUILTIN_TESTDATA` embeds test data for runtime availability.
- Standalone-test bootstrap path via `Qt6BuildInternals` when not building inside full Qt tree.
- **Dependencies**: CMake 3.16+, Qt internal test macros, private Qt modules.
- **Integration role**: Ensures the C++ test and shader resources are compiled/packaged consistently across in-tree and standalone test builds.
- **Risks**: `GLOB_RECURSE` can hide accidental file additions/removals from explicit review; private module linkage increases sensitivity to Qt internal API changes.
- **Study notes**: Confirm `data/*.qsb` resources match shader loading paths in test code (`:/data/...`).

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qrhiwidget/tst_qrhiwidget.cpp`

- **Purpose**: End-to-end functional test coverage for `QRhiWidget` across graphics backends and widget lifecycle scenarios.
- **Important symbols/configuration**:
- `tst_QRhiWidget` test class with data-driven backend matrix (`testData()`).
- Capability gates in `initTestCase()` and per-feature skips (e.g., Android SDK 36 + OpenGL crash guard).
- Backend probing before adding rows (`QRhi::probe`, `QVulkanDefaultInstance::instance()`), reducing false failures.
- `SimpleRhiWidget` subclass implements `initialize/render/releaseResources`, draws a triangle, and exercises auto/manual render target paths.
- Signal-based assertions via `QSignalSpy` on `frameSubmitted` and `renderFailed`.
- Readback helpers: `submitResourceUpdates`, `imageRGBAEquals`, `grabFramebuffer`, `QWidget::grab`.
- **Dependencies**: Qt Widgets, Qt Test, Qt private GUI/platform APIs, QRhi backends (OpenGL/Vulkan/Metal/D3D11/D3D12/Null), compiled shader blobs (`:/data/simple.vert.qsb`, `:/data/simple.frag.qsb`).
- **Integration role**: Validates `QRhiWidget` behavior against platform integration capabilities, resource lifecycle, resizing/MSAA/fixed buffers/reparenting/offscreen rendering/mirroring, and backend-specific semantics.
- **Risks**:
- Pixel-color assertions are fragile to rendering differences, driver variance, color precision, and orientation handling.
- Uses private APIs (`QGuiApplicationPrivate`, `qplatformintegration.h`), so internal refactors may break tests.
- Vulkan Y-axis differences are partly tolerated, but logic remains backend-conditional and easy to regress.
- `releaseResources()` does not delete `m_rt/m_rp` directly (managed elsewhere), requiring careful ownership expectations.
- **Study notes**:
- High-value scenarios: `grabFramebufferWhileStillInvisible`, `reparent`, and sample-count switching in `msaa()`.
- Keep an eye on backend probing logic vs. CI environment capabilities to avoid test matrix drift.
- Correlate failures with blacklist/bug IDs and backend-specific orientation notes before triage.


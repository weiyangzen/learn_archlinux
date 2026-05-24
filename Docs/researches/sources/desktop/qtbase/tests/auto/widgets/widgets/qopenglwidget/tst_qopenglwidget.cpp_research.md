# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qopenglwidget/tst_qopenglwidget.cpp

Source group: `group-016820-85bdd939b40f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qopenglwidget/BLACKLIST`

**Purpose**
- Platform/test suppression list for `tst_qopenglwidget`, used by Qt CI (`COIN`) to skip known failing scenarios.

**Important entries**
- Global platform skips:
  - `ubuntu`
  - `rhel`
  - Marked as temporary for `COIN-966`.
- Test-case-specific skips:
  - `[clearAndGrab]` on `android` (`QTBUG-87436` context in comments).
  - `[stackWidgetOpaqueChildIsVisible]` on `android`.

**Dependencies / integration role**
- Consumed by Qt test infrastructure, not by CMake/C++ directly.
- Keeps CI signal useful by isolating known unstable environments while bugs are open.

**Risks**
- Can mask regressions if entries become stale.
- Coarse global skips (`ubuntu`, `rhel`) reduce coverage significantly.

**Study notes**
- Track referenced bug IDs and remove entries once fixed.
- Compare with in-test `QSKIP` usage in C++ to avoid duplicate or conflicting skip logic.

---

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qopenglwidget/CMakeLists.txt`

**Purpose**
- Defines build target for the `tst_qopenglwidget` auto test in Qt Widgets/OpenGL test suite.

**Important symbols/config**
- Standalone-test bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ... find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qopenglwidget LOWDPI SOURCES tst_qopenglwidget.cpp ...)`.
- Linked modules:
  - Public/private internals across `Core`, `Gui`, `OpenGL`, `OpenGLWidgets`, `Widgets`.

**Dependencies / integration role**
- Integrates with Qt’s internal test harness and private APIs.
- `LOWDPI` hints deterministic rendering assumptions in image/pixel comparisons.

**Risks**
- Private module dependencies (`*Private`) couple test to Qt internals; internal refactors can break build/tests.
- Rendering tests may still vary by backend/platform despite `LOWDPI`.

**Study notes**
- Useful reference for which Qt internals the test is allowed to touch (e.g., platform integration, RHI paths).

---

## FILE: `sources/desktop/qtbase/tests/auto/widgets/widgets/qopenglwidget/tst_qopenglwidget.cpp`

**Purpose**
- End-to-end behavioral test suite for `QOpenGLWidget` lifecycle, rendering correctness, reparenting, FBO routing, offscreen usage, native-child interactions, and platform/backend edge cases.

**Important symbols/configuration**
- Main test class: `tst_QOpenGLWidget` with many slots covering creation, grab/render paths, reparent flows, visibility, native windows, stacked widgets, format checks, and (conditionally) device loss/static text cache integrity.
- Helper widgets:
  - `ClearWidget`: GL clear-color oracle (red/green/blue) and lifecycle flags (`m_initCalled`, `m_resizeCalled`, `m_paintCalled`).
  - `PainterWidget`: mixes `QPainter` and native GL clear in `paintGL`.
  - `CountingGraphicsView`: verifies viewport use and FBO redirection correctness.
  - `PaintCountWidget`, `FboCheckWidget`, `StaticTextPainterWidget`.
- Platform/feature gating:
  - `initTestCase()` skips if no OpenGL capability.
  - Frequent Android skips (`QTBUG-102043` crash note).
  - macOS/offscreen/window activation conditional skips where grabbing/activation is unreliable.
- Native/window-system diagnostics:
  - Custom Qt message handler (`nativeWindowMessageHandler`) fails test on specific GL/RHI warnings.
- RHI/EGL path:
  - `deviceLoss()` uses `QRhi` native handles and `QEGLContext::invalidateContext()` to validate recovery.
- Image verification utilities:
  - `grabWidgetWithoutRepaint`, `verifyColor`, `VERIFY_COLOR`, with `qWaitFor` retries to reduce flakiness.

**Dependencies**
- Qt modules: `QtOpenGLWidgets`, `QtGui`, `QtWidgets`, `QTest`, `QSignalSpy`.
- Private/internal APIs:
  - `QGuiApplicationPrivate`, `QPlatformIntegration`, `QPlatformBackingStore`, `QStaticTextPrivate`, `QOpenGLTextureGlyphCache`, `QRhi`.
- OpenGL runtime functions via `QOpenGLFunctions`.

**Integration role**
- Regression net for multiple Qt bugs referenced inline (`QTBUG-*`).
- Validates interactions between widget stack composition, GL contexts, backingstore/RHI, native child windows, and screen capture paths.
- Guards both API-level expectations (context/FBO/format) and rendered output (pixel checks).

**Risks**
- High platform sensitivity: exposure timing, activation, compositor differences, rounded corners, HighDPI capture behavior.
- Heavy reliance on `grabFramebuffer`/`grabWindow` can be backend- and driver-fragile.
- Private API usage increases maintenance burden when internals evolve.
- Several known Android crash paths are skipped, leaving behavior unverified there.

**Study notes**
- Central invariants under test:
  - `paintGL` executes with expected default FBO redirection.
  - Reparenting can trigger context recreation safely.
  - Hidden/offscreen updates still refresh backing textures.
  - Native child + RHI coexistence should not emit GL context warnings.
- For debugging failures, first classify by backend/platform capability (`OpenGL`, `WindowActivation`, `ScreenWindowGrabbing`, EGL/RHI backend) before treating as logic regressions.


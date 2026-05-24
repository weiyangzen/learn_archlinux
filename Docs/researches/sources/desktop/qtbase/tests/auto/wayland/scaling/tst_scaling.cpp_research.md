# Research: sources/desktop/qtbase/tests/auto/wayland/scaling/tst_scaling.cpp

Source group: `group-016686-517e71730206`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/qtbase/tests/auto/wayland/scaling/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/wayland/scaling/CMakeLists.txt)

- **Purpose**: Registers the `tst_scaling` Wayland auto-test target in Qt’s test build.
- **Important symbols/configuration**:
  - `qt_internal_add_test(tst_scaling ...)`: Qt internal test target declaration.
  - `SOURCES`: only `tst_scaling.cpp`.
  - `LIBRARIES`: links `SharedClientTest` (test support layer used by Wayland client tests).
- **Dependencies**: CMake + Qt internal test macros; `SharedClientTest` must exist in the test tree.
- **Integration role**: Build-system entry point that wires this test into the broader `qtbase` test suite.
- **Risks**:
  - Minimal config means dependency failures are pushed to compile/link stage (no explicit guards).
  - Internal macro usage can change across Qt versions.
- **Study notes**:
  - Track where `SharedClientTest` is defined to understand available compositor/test helpers.
  - Compare with neighboring Wayland tests for common build pattern reuse.

### FILE: [sources/desktop/qtbase/tests/auto/wayland/scaling/tst_scaling.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/wayland/scaling/tst_scaling.cpp)

- **Purpose**: Validates Wayland fractional scaling behavior for Qt client windows, including initial scale, resize under scale, dynamic scale change, and buffer rounding policy.
- **Important symbols/configuration**:
  - `class tst_scaling : QObject, DefaultCompositor`: test object plus mock compositor harness.
  - `initTestCase()`: sets `QT_WAYLAND_DISABLE_WINDOWDECORATION=1` for deterministic behavior.
  - `scaledWindow()`: end-to-end checks:
    - fractional scale protocol event (`send_preferred_scale(scale*120)`),
    - `window.devicePixelRatio()` updates,
    - committed buffer sizes (`150x150`, `300x300`, `500x500`) vs logical window sizes,
    - viewport destination remains logical size.
  - `roundingPolicy_data()/roundingPolicy()`: table-driven validation of non-integer scale rounding (`1.125`, `1.25`, `1.5`).
  - Test infra/macros: `QCOMPOSITOR_TRY_VERIFY`, `QTRY_COMPARE`, `QSignalSpy`, `QCOMPOSITOR_TEST_MAIN`.
- **Dependencies**:
  - Mock compositor API (`mockcompositor.h`, `DefaultCompositor`, `XdgSurface`, `Surface`, `Viewport`, `Buffer`).
  - Qt GUI/windowing (`QRasterWindow`) and Qt Test (`QSignalSpy`, data-driven tests).
  - Wayland client private headers/protocol (`wayland-wayland-client-protocol.h`, `qwaylandwindow_p.h`).
- **Integration role**: Guards Qt Wayland client rendering correctness when compositor advertises fractional scaling; ensures buffer allocation and viewport mapping are coherent with protocol-driven DPR.
- **Risks**:
  - Uses private Qt/Wayland headers and mock internals (`m_committed`, `m_destination`), so refactors can break test code.
  - Async event timing (`wait()`, `QTRY_*`) can be flaky on slow CI.
  - Assumes protocol fixed-point scale unit `120`; protocol/version behavior changes would require test updates.
- **Study notes**:
  - Key invariant: `buffer_size ≈ logical_size * devicePixelRatio`, while viewport destination stays at logical size.
  - Rounding policy expectations are explicit and important for regressions in scale quantization logic.
  - Good reference test for compositor-driven DPR changes after window creation.


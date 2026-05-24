# Research: sources/desktop/qtbase/tests/auto/wayland/xdgdecorationv1/tst_xdgdecorationv1.cpp

Source group: `group-016694-8ecda3c85efc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/wayland/xdgdecorationv1/CMakeLists.txt`
- **Purpose:** Registers the `tst_xdgdecorationv1` Wayland auto-test in QtBase.
- **Important symbols/config:** `qt_internal_add_test(tst_xdgdecorationv1 ...)` with source `tst_xdgdecorationv1.cpp`; links `SharedClientTest`.
- **Dependencies:** Qt’s internal test build system and the shared Wayland client/compositor test support library (`SharedClientTest`).
- **Integration role:** Build glue only; ensures this test is compiled and run with the Wayland test suite.
- **Risks:** Minimal runtime risk; primary risk is hidden transitive dependency on `SharedClientTest` behavior/version.
- **Study notes:** This file confirms test identity and linkage scope; all protocol/test logic is in the `.cpp`.

### `sources/desktop/qtbase/tests/auto/wayland/xdgdecorationv1/tst_xdgdecorationv1.cpp`
- **Purpose:** Validates Qt Wayland client behavior for `zxdg_decoration_manager_v1` / `zxdg_toplevel_decoration_v1`, especially decoration negotiation and frameless-window handling.
- **Important symbols/config:**
  - `xdgDecorationVersion = 1`: protocol version under test.
  - `XdgToplevelDecorationV1`: mock server-side decoration resource; tracks requested/unset mode and configure delivery.
  - `XdgDecorationManagerV1`: mock global manager; creates one decoration object per toplevel and tracks lifecycle in `m_decorations`.
  - `XdgDecorationCompositor`: custom compositor fixture with `autoConfigure = false` and injected decoration manager.
  - Tests:
    - `clientSidePreferredByCompositor()`
    - `initialFramelessWindowHint()`
    - `delayedFramelessWindowHint()`
  - Env gate: skips if `QT_WAYLAND_DISABLE_WINDOWDECORATION` is set.
- **Dependencies:**
  - Mock compositor framework (`mockcompositor.h`, `DefaultCompositor`, `Global`, `XdgToplevel`, macros like `QCOMPOSITOR_TRY_*`).
  - Generated Wayland server wrapper: `qwayland-server-xdg-decoration-unstable-v1.h`.
  - Qt GUI/Core test runtime (`QRasterWindow`, QObject/QTest macros).
  - Wayland C resource lifecycle (`wl_resource_destroy`).
- **Integration role:** Acts as protocol-regression coverage for Qt Wayland client decoration behavior in compositor-driven and frameless scenarios; verifies object creation/destruction timing against protocol expectations.
- **Risks:**
  - Tight coupling to mock framework internals (`m_pending.buffer`, `m_committed.buffer`, serial fields) may break with fixture refactors.
  - Version handling comment (`m_version // TODO remove on libwayland upgrade`) signals compatibility debt.
  - Asynchronous sequencing (`QCOMPOSITOR_TRY_*`, manual `sendCompleteConfigure`) can be timing-sensitive.
  - Protocol assumptions are explicitly asserted (no buffer attach before configure); behavior changes upstream could invalidate tests.
- **Study notes:**
  - Core behavioral contract:
    - Client initially requests server-side mode but must not assume margins before configure.
    - If compositor configures client-side, frame margins appear only after full configure roundtrip.
    - `FramelessWindowHint` at creation prevents decoration object creation.
    - Setting `FramelessWindowHint` later should destroy existing decoration object.
  - Cleanup verifies compositor-global/resource cleanliness each test (`isClean()` via `cleanup()`).


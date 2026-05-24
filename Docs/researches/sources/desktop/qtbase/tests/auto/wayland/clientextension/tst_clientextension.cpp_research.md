# Research: sources/desktop/qtbase/tests/auto/wayland/clientextension/tst_clientextension.cpp

Source group: `group-016676-0ddd2967c899`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/tests/auto/wayland/clientextension/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/wayland/clientextension/CMakeLists.txt)
- **Purpose:** Defines the `tst_clientextension` Wayland auto-test target and wires protocol codegen into that target.
- **Important symbols/configuration:** `qt_internal_add_test(...)` with `SOURCES tst_clientextension.cpp` and `LIBRARIES SharedClientTest`; both `qt6_generate_wayland_protocol_client_sources(...)` and `qt6_generate_wayland_protocol_server_sources(...)` consume `test.xml` with `PRIVATE_CODE`.
- **Dependencies:** Qt internal test infrastructure, Wayland protocol generators, and shared test support library `SharedClientTest`.
- **Integration role:** Ensures test binary includes both generated client-side and server-side protocol bindings needed by the mock compositor test.
- **Risks:** Build/test breakage if generator output changes, if `test.xml` contract diverges from C++ usage, or if internal/private APIs shift across Qt versions.
- **Study notes:** This file is the bridge between declarative protocol (`test.xml`) and concrete test code (`tst_clientextension.cpp`).

## [sources/desktop/qtbase/tests/auto/wayland/clientextension/test.xml](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/wayland/clientextension/test.xml)
- **Purpose:** Minimal custom Wayland protocol used only for this test.
- **Important symbols/configuration:** Protocol `test`; interface `test_interface` version `1`; single destructor request `release`.
- **Dependencies:** Consumed by Qt Wayland code generation macros to create `QtWayland::test_interface` and `QtWaylandServer::test_interface` classes used in C++.
- **Integration role:** Provides the smallest possible global/interface surface to validate `QWaylandClientExtension` activation/deactivation behavior.
- **Risks:** Tight coupling to generated naming/version; adding/removing requests or bumping version can invalidate test assumptions.
- **Study notes:** Because only `release` exists, the test focus is lifecycle and global presence, not protocol method semantics.

## [sources/desktop/qtbase/tests/auto/wayland/clientextension/tst_clientextension.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/wayland/clientextension/tst_clientextension.cpp)
- **Purpose:** Verifies `QWaylandClientExtension` lifecycle behavior against dynamic Wayland global availability.
- **Important symbols/configuration:**  
  - `TestExtension`: combines `QWaylandClientExtensionTemplate<TestExtension, &QtWayland::test_interface::release>` with generated `QtWayland::test_interface`; exposes `initialize()` for manual activation path.  
  - `TestGlobal`: mock compositor global implementing generated server-side `QtWaylandServer::test_interface`.  
  - `tst_clientextension`: test fixture inheriting `CoreCompositor`; helper `display()` uses `QGuiApplicationPrivate::platformIntegration()` and `QWaylandIntegration`.  
  - Test cases: `createWithoutGlobal`, `createWithGlobalAutomatic`, `createWithGlobalManual`, `globalBecomesAvailable`, `globalRemoved`, plus `cleanup`.
  - Runtime env in `main()`: forces Wayland backend via `QT_QPA_PLATFORM=wayland`, sets `XDG_RUNTIME_DIR`, disables shell integration check.
- **Dependencies:** QtTest (`QSignalSpy`, `QTRY_*`), Qt private Wayland client headers, mock compositor infrastructure (`mockcompositor.h`, `coreprotocol.h`, `qwayland-test.h`).
- **Integration role:** Exercises end-to-end signal/state transitions (`activeChanged`, `isActive`) when server global is added/removed, covering both auto-init and manual-init extension flows.
- **Risks:**  
  - Uses private Qt headers/APIs (`*_p.h`), so internal refactors can break test compilation.  
  - Async timing sensitivity (event dispatch/flush + `QTRY_*`) can introduce flaky behavior under slow CI.  
  - Environment assumptions (Wayland platform availability) can fail in constrained test runners.
- **Study notes:**  
  - `cleanup()` explicitly flushes and dispatches before removing globals, then asserts global registry empties; this is central to inter-test isolation.  
  - `globalRemoved()` additionally checks server resource map size before removal, confirming an actual bound client resource existed.


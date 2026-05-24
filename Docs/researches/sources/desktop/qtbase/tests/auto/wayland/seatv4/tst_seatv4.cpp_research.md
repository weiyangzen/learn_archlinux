# Research: sources/desktop/qtbase/tests/auto/wayland/seatv4/tst_seatv4.cpp

Source group: `group-016688-1c8ec214c0ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/wayland/seatv4/CMakeLists.txt`

**Purpose**
- Declares the `tst_seatv4` Wayland auto-test target for QtBase.

**Important symbols / configuration**
- `qt_internal_add_test(tst_seatv4 ...)` creates the test binary from `tst_seatv4.cpp`.
- Links `SharedClientTest` unconditionally (shared Wayland mock-compositor test infra).
- `qt_internal_extend_target(... CONDITION QT_FEATURE_cursor ...)` conditionally adds cursor-specific libs.

**Dependencies**
- Always: `SharedClientTest`.
- Cursor-enabled builds only: `Qt::GuiPrivate`, `Wayland::Cursor`.

**Integration role**
- Build-system gate that ensures cursor-path test code is only linked when Qt cursor feature is enabled; keeps one test source serving both cursor and non-cursor configurations.

**Risks**
- Misconfigured feature flags or missing `Wayland::Cursor` can cause build/link failures only in cursor-enabled CI variants.
- Private Qt module usage (`Qt::GuiPrivate`) implies tighter coupling to internal API changes.

**Study notes**
- This file is minimal but crucial: it mirrors the `#if QT_CONFIG(cursor)` split in the C++ test file at link-time.


### FILE: `sources/desktop/qtbase/tests/auto/wayland/seatv4/tst_seatv4.cpp`

**Purpose**
- Validates Qt Wayland client behavior against a compositor exposing `wl_seat` **version 4** (legacy compatibility path), including keyboard/pointer/cursor behavior and HiDPI cursor handling.

**Important symbols / configuration**
- `SeatV4Compositor : DefaultCompositor`
  - Replaces default seat with capabilities `pointer|keyboard`, explicit seat version `4`.
  - `autoConfigure=true`, `autoFrameCallback=false` (needed for cursor animation timing checks).
- `tst_seatv4` test slots
  - Core: `bindsToSeat`, `keyboardKeyPress`.
  - Cursor-gated (`#if QT_CONFIG(cursor)`): pointer creation, serial correctness, focus destruction behavior, button/wheel event mapping, invalid event robustness, cursor scale/bitmap/animation paths.
- Helpers:
  - `supportsCursorSize`, `supportsCursorSizes` probe XCursor theme assets via `wl_cursor_theme_load`.
  - `defaultCursorSize()` reads `XCURSOR_SIZE` fallback `24`.

**Dependencies**
- Mock compositor framework (`mockcompositor.h`, `MockCompositor::*`, `QCOMPOSITOR_*` macros).
- Qt GUI test surface/events (`QRasterWindow`, `QMouseEvent`, `QWheelEvent`, `QSignalSpy`).
- Cursor path: Wayland cursor C API (`wayland-cursor.h`) + QtWayland private APIs (`QGuiApplicationPrivate`, `QWaylandIntegration`, `QWaylandDisplay`).
- Linux input constant use (`BTN_LEFT`).

**Integration role**
- Acts as regression coverage for protocol-version interoperability: ensures modern Qt client input/cursor logic still behaves correctly when compositor seat protocol is pre-v5.
- Exercises cross-output scale transitions (1x/2x/4x/8x), hotspot math, and buffer-scale policy, which are integration-sensitive between Qt event mapping and Wayland protocol objects.

**Risks**
- Environment-dependent flakiness:
  - Cursor theme availability/size variants drive `QSKIP`.
  - Distro-specific expected failure (`opensuse-leap 16.0`, `QTBUG-141773`).
- Timing/asynchrony sensitivity:
  - Heavy use of `QTRY_*`, frame callbacks, ping/pong synchronization.
- Uses private QtWayland internals, so refactors in private APIs can break tests without public API changes.
- Potential resource-lifecycle fragility if output cleanup fails between tests (mitigated by `init`/`cleanup` checks).

**Study notes**
- Key compatibility invariant: seat binds at version `4` (`bindsToSeat`, `createsPointer`), while still delivering correct Qt-level events.
- `simpleAxis` is valuable for semantic mapping: verifies angle delta sign conventions and `Qt::NoScrollPhase` behavior for pre-v5 paths.
- HiDPI tests distinguish:
  - Theme cursors scaled per output.
  - Bitmap cursors honoring source DPR/buffer scale and hotspot conversion, including non-integer DPR rounding behavior.



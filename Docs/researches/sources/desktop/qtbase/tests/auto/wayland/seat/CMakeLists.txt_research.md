# Research: sources/desktop/qtbase/tests/auto/wayland/seat/CMakeLists.txt

Source group: `group-016687-1e3e6bb709fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/wayland/seat/CMakeLists.txt`

- **Purpose:** Defines the Wayland seat autotest target for QtBase.
- **Key symbols/config:** `qt_internal_add_test(tst_seat)` with source `tst_seat.cpp` and link dependency `SharedClientTest`.
- **Dependencies:** Qt internal test CMake API and shared test harness library `SharedClientTest`.
- **Integration role:** Registers this test in Qt’s Wayland test suite so it runs in CI with other `tests/auto/wayland` coverage.
- **Risks:** File comment says “Generated from `seatv5.pro`” while target is `tst_seat`; historical naming drift can confuse maintainers when tracing legacy docs/scripts.
- **Study notes:** Track what `SharedClientTest` provides (window/compositor client setup, helper macros), since most runtime behavior in `tst_seat.cpp` depends on it.

## FILE: `sources/desktop/qtbase/tests/auto/wayland/seat/tst_seat.cpp`

- **Purpose:** End-to-end behavioral tests for Wayland `wl_seat` handling in Qt client input translation, focused on pointer scroll and touch event semantics.
- **Important symbols/configuration:**  
  - `SeatCompositor` resets compositor seats and adds a single `Seat` with capabilities `pointer | touch`, protocol version `9`.  
  - `tst_seat` test class inherits `QObject` and `SeatCompositor`; `cleanup()` asserts compositor state is clean after each test.  
  - `WheelWindow` and `TouchWindow` capture `QWheelEvent` / `QTouchEvent` snapshots into local event structs for assertions.  
  - Uses `QCOMPOSITOR_*` macros (`TRY_VERIFY`, `TRY_COMPARE`, `COMPARE`) for async Wayland-driven checks.
- **Dependencies:** `mockcompositor.h` test framework, QtGui (`QRasterWindow`, `QEventPoint`, wheel/touch event types), QtTest (`QTest`, `QSignalSpy`, `QFETCH`).
- **Integration role:** Validates Qt Wayland platform plugin behavior at protocol boundary: seat binding version, pointer creation/cursor serial use, axis-to-wheel mapping, source-specific scroll semantics (`finger`, `wheel`, `continuous`), and touch lifecycle ordering/state mapping.
- **Behavioral coverage highlights:**  
  - Seat/pointer/touch bind and resource version checks all expect version `9`.  
  - Scroll tests cover axis direction, inverted scrolling metadata, phase transitions (`Begin/Update/End/NoScrollPhase`), high-resolution wheel increments (`axis_value120`), and pixel vs angle delta rules.  
  - Touch tests cover tap, float coordinates, multi-touch ordering stability (QTBUG-77014 context), frame-splitting regression guard, same-frame down+motion, and cancel behavior.
- **Risks/fragility:**  
  - Strong coupling to protocol version `9`; version bumps may require broad assertion updates.  
  - Asynchronous/event-queue timing can cause flakiness despite `QTRY_*` safeguards.  
  - Some assertions explicitly allow conditional legacy behavior (extra `ScrollBegin` / compatibility `ScrollUpdate`), which can mask subtle regressions or keep historical quirks alive.
- **Study notes:**  
  - Read `mockcompositor.h` and `SharedClientTest` internals to understand `exec()`, `client()`, `xdgSurface()/xdgToplevel()`, and resource map helpers.  
  - For deeper tracing, map these tests to Qt Wayland client input code paths that convert Wayland pointer/touch protocol events into `QWheelEvent`/`QTouchEvent`.


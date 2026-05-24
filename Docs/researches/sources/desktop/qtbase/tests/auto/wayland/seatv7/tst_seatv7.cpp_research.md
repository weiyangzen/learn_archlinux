# Research: sources/desktop/qtbase/tests/auto/wayland/seatv7/tst_seatv7.cpp

Source group: `group-016689-fe7982b2e28e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/wayland/seatv7/CMakeLists.txt`

### Purpose
Defines the `tst_seatv7` Wayland auto-test target in QtBase.

### Important symbols/configuration
- `qt_internal_add_test(tst_seatv7 ...)`: Registers a Qt internal test executable.
- `SOURCES`: only `tst_seatv7.cpp`.
- `LIBRARIES`: links `SharedClientTest` (test harness/shared Wayland client utilities).

### Dependencies
- Qt’s internal CMake test macros.
- `SharedClientTest` library from the Qt test infrastructure.

### Integration role
- Build-system entrypoint that wires this test into Qt’s automated test suite.
- Minimal target config suggests test behavior is almost entirely in the C++ source plus shared harness.

### Risks
- If `SharedClientTest` API/ABI changes, this test may break at link/runtime.
- No explicit compile definitions/options here; relies on inherited defaults, which can hide implicit assumptions.

### Study notes
- Check how `SharedClientTest` provides `mockcompositor.h` and compositor/client helpers used in the test.
- Compare with other Wayland seat-version tests for expected build pattern consistency.

---

## FILE: `sources/desktop/qtbase/tests/auto/wayland/seatv7/tst_seatv7.cpp`

### Purpose
Validates Wayland seat v7 behavior in Qt’s Wayland client path, with focus on:
- binding to seat version 7
- discrete wheel scroll event translation (`axis_discrete` + `axis`) into `QWheelEvent`

### Important symbols/configuration
- `SeatCompositor : DefaultCompositor`
  - Constructor runs compositor-side setup via `exec(...)`.
  - `m_config.autoConfigure = true`.
  - Replaces seats with one `Seat` configured as:
    - capabilities: pointer + touch
    - protocol version: `7`.
- `tst_seatv7 : QObject, private SeatCompositor`
  - `cleanup()` asserts compositor state is clean after each test (`isClean()/dirtyMessage()`).
  - `bindsToSeat()` verifies one seat resource bound and bound version is `7`.
  - `wheelDiscreteScroll_data()` parameterizes axis source (`wheel`, `wheel_tilt`).
  - `wheelDiscreteScroll()` sends pointer enter + frame + axis source + discrete + axis + frame, then checks resulting wheel event.
- `WheelWindow : QRasterWindow`
  - Captures incoming `QWheelEvent`s into lightweight copied `Event` structs.
  - Asserts invariants in handler:
    - non-update/non-none phases must carry zero deltas
    - `inverted()==false`
    - no mouse buttons pressed
  - Event comparison expects vertical one-click scroll => `angleDelta == QPoint(0, -120)`, `pixelDelta == QPoint(0,0)`.

### Dependencies
- Mock compositor framework: `mockcompositor.h`, `MockCompositor::*`, `QCOMPOSITOR_*` macros.
- Qt GUI types: `QRasterWindow`, `QWheelEvent`, `QEventPoint` (included, not visibly used in snippet), `QTest`.
- Wayland protocol abstractions through mock `Seat`/`Pointer` objects and axis enums.

### Integration role
- Protocol conformance/regression test for Qt Wayland input handling at seat version 7.
- Ensures compositor-sent discrete wheel data maps to expected Qt event semantics used by app windows.
- Helps guard event-phase/delta consistency in client-facing `QWheelEvent`.

### Risks
- Assumes specific delta mapping (`1` discrete step + axis value `1.0` => `-120`) and sign direction; backend/protocol interpretation changes may cause brittle failures.
- Tests only vertical discrete scroll and two axis sources; no horizontal axis, smooth scroll, or phase-sequenced gesture coverage.
- `inverted()==false` expectation is tied to lack of inversion metadata in this path; could fail if protocol/client behavior evolves.
- Relies on async timing (`QTRY_VERIFY`) and compositor frame sequencing; potential flakiness under load.

### Study notes
- Cross-check `Pointer::sendAxis*` handling in Qt Wayland client code to confirm why `axis_discrete` + `axis` combine into current `QWheelEvent`.
- Review adjacent seat-version tests to see what behavior changed across protocol versions and what is intentionally v7-specific.
- Investigate whether `QEventPoint` include is legacy/unused in this test file.


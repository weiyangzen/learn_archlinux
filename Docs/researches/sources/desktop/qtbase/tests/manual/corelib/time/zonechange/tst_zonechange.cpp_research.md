# Research: sources/desktop/qtbase/tests/manual/corelib/time/zonechange/tst_zonechange.cpp

Source group: `group-017077-91060d9d1895`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/corelib/time/zonechange/CMakeLists.txt`

**Purpose**
- Registers a **manual Qt test executable** named `zonechange` for the CoreLib time/timezone area.

**Important symbols/configuration**
- `qt_internal_add_manual_test(zonechange ...)`: marks this as a manual test target (not an automated unit test).
- `SOURCES`: `tst_zonechange.cpp`.
- `LIBRARIES`: links only `Qt::Core`.

**Dependencies**
- Build-time: Qt’s internal CMake test macros and `Qt::Core`.

**Integration role**
- Minimal build wiring for a human-operated regression/behavior check around timezone changes and `QDateTime` equality stability.

**Risks**
- As a manual test target, it can be overlooked in CI automation unless explicitly run by humans.

**Study notes**
- No extra compile definitions/options here; behavior gating is handled in source (`QT_CONFIG(timezone)` and environment checks).

---

## FILE: `sources/desktop/qtbase/tests/manual/corelib/time/zonechange/tst_zonechange.cpp`

**Purpose**
- Manual viability/consistency check: after changing system timezone during a 2-minute window, previously created `QDateTime` values should remain equal to their copies and produce consistent arithmetic results.

**Important symbols/configuration**
- `distinct(const QDateTime&, const QDateTime&)`: helper that logs mismatch and returns whether two values differ.
- `main(...)` returns:
  - `0`: success,
  - `1`: logical test failure,
  - `2`: test not viable (environment/setup issue).
- `QCoreApplication ignored(argc, argv)`: ensures app object exists.
- `qEnvironmentVariableIsEmpty("TZ")`: aborts if `TZ` is set (would override system timezone behavior).
- `#if QT_CONFIG(timezone)`: conditionally captures/checks `QTimeZone::systemTimeZoneId()`.
- `std::this_thread::sleep_for(120s)`: operator has two minutes to change system timezone.

**Dependencies**
- Qt Core types/APIs: `QCoreApplication`, `QDateTime`, `QDate`, `QTime`, optional `QTimeZone`, logging helpers.
- C++ stdlib: `<chrono>`, `<thread>`.

**Integration role**
- Lives under `tests/manual/...`, so it is intended for interactive platform/runtime validation rather than deterministic CI.
- Exercises interaction between OS timezone changes and Qt datetime semantics.

**Risks**
- Nondeterministic by design: depends on human action timing and system permissions.
- If timezone support is not configured, timezone-change verification is skipped at compile time.
- Environmental contamination (`TZ`) makes results invalid; code explicitly guards this.
- Uses wall-clock sleep, so execution is slow and unsuitable for fast test loops.

**Study notes**
- The core invariant checked is equality/value stability of existing `QDateTime` objects across external timezone setting changes.
- Secondary invariant: `addMSecs(2)` on both original/copy stays aligned post-change, catching subtle divergence in internal state handling.


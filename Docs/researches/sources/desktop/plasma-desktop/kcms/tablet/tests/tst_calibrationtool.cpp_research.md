# Research: sources/desktop/plasma-desktop/kcms/tablet/tests/tst_calibrationtool.cpp

Source group: `group-011917-d38f2a2327fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/tablet/tests/CMakeLists.txt`

**Purpose**
Defines and wires the tablet calibration unit test binary `tst_calibrationtool`.

**Important symbols/configuration**
- `ecm_add_test(...)` creates test target `tst_calibrationtool`.
- Sources:
  - `tst_calibrationtool.cpp` (test logic)
  - `../calibrationtool.cpp` (unit under test, compiled directly into test)
  - `${CMAKE_CURRENT_BINARY_DIR}/../logging.cpp` (generated ECM logging source from KCM build output)
- Link dependencies:
  - `Qt::Test`
  - `KF6::ConfigCore`
  - `Canberra::Canberra`
  - `kwindevices`
- Include path:
  - `${CMAKE_CURRENT_BINARY_DIR}/..` to resolve generated logging headers/sources.

**Dependencies**
Build-time coupling to generated logging artifacts and KCM internals (not just public headers/libs).

**Integration role**
Bridges the KCM calibration implementation into KDE/Qt test infrastructure so calibration behavior is validated in CI.

**Risks**
- Fragile pathing to `${CMAKE_CURRENT_BINARY_DIR}/../logging.cpp`; build-dir layout changes could break tests.
- Pulling production `.cpp` directly into test can hide link/interface boundary issues.

**Study notes**
- Verify whether `logging.cpp` generation is guaranteed before test target compilation.
- Check if `KF6::ConfigCore`, `Canberra`, `kwindevices` are truly required for this specific test or inherited from shared implementation.

---

## `sources/desktop/plasma-desktop/kcms/tablet/tests/tst_calibrationtool.cpp`

**Purpose**
Validates `CalibrationTool` state/signaling and matrix output for an ideal 1:1 four-corner calibration flow.

**Important symbols/configuration**
- Test class: `CalibrationToolTest : QObject`.
- Test case: `testPerfectCalibration()`.
- Qt test framework entrypoint: `QTEST_MAIN(CalibrationToolTest)`.
- Observed signals via `QSignalSpy`:
  - `widthChanged`
  - `heightChanged`
  - `calibrationCreated`
  - `currentTargetChanged`
- API under test:
  - `setWidth`, `setHeight`
  - `state()`
  - `calibrate(...)`
  - `width()`, `height()`
- Expected states:
  - starts `Calibrating`
  - ends `Confirming` after 4th point.
- Output assertion:
  - one `calibrationCreated` emission with `QMatrix4x4()` (identity matrix expectation in this context).

**Dependencies**
- Qt Test (`QTest`, `QCOMPARE`, `QTEST_MAIN`)
- Qt signal spying (`QSignalSpy`)
- Production header `../calibrationtool.h`.

**Integration role**
Acts as behavior contract for calibration workflow sequencing and emitted transform under perfect input, guarding regressions in KCM calibration logic.

**Risks**
- Signal-count assertions are brittle to benign internal refactors (extra/merged emissions).
- Uses exact call sequence and fixed coordinates; may miss edge cases (noise, non-square screens, out-of-order taps).
- Assumes default-constructed `QMatrix4x4()` equivalence matches intended identity semantics.

**Study notes**
- The jump to `targetChangedSpy.count() == 5` after the 4th calibration call implies an extra target/state transition during confirmation; confirm intended UX flow in implementation.
- Add complementary tests for imperfect calibration, invalid dimensions, and reset/cancel paths if broader coverage is needed.


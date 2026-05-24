# Research: sources/desktop/qtbase/tests/auto/gui/painting/qpainterpath/tst_qpainterpath.cpp

Source group: `group-016248-641e3566102b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainterpath/.gitignore`
- Purpose: Ignores local test artifacts for this autotest directory.
- Important symbols/config: `tst_qpainterpath` (built test binary), `data` (legacy temp file name used by some test flows).
- Dependencies: Git ignore mechanism only; no build/runtime dependency.
- Integration role: Keeps repo clean when running this test standalone or in-tree.
- Risks: `data` is a generic name; could hide unintended local files in this folder.
- Study notes: Current C++ test writes to `QTemporaryDir` for datastream checks, so `data` ignore is mostly historical compatibility.

## FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainterpath/CMakeLists.txt`
- Purpose: Declares and wires the `tst_qpainterpath` Qt test target.
- Important symbols/config: Conditional standalone setup (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`), `find_package(Qt6BuildInternals ... STANDALONE_TEST)`, `qt_internal_add_test(...)`.
- Dependencies: Qt build internals and `Qt::Gui`; source file `tst_qpainterpath.cpp`.
- Integration role: Allows this test to build both inside qtbase and as a standalone test package.
- Risks: Relies on internal CMake API (`qt_internal_add_test`), so external consumers cannot treat this as stable public build logic.
- Study notes: Minimal target definition; no extra test resources listed, so behavior is fully code-driven.

## FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainterpath/tst_qpainterpath.cpp`
- Purpose: High-coverage app-less unit/regression suite for `QPainterPath` and `QPainterPathStroker` geometry semantics.
- Important symbols/config:
- `tst_QPainterPath` test class with many `*_data`/test pairs (QtTest data-driven pattern).
- Helpers: `rectPath`, `ellipsePath`, `linePath`, `pathFuzzyCompare`.
- Precision and robustness checks around `contains`, `intersects`, boolean ops, simplification, stroking, arc behavior, percent/length APIs, translation, detach/copy behavior, datastream serialization.
- Conditional test: `#if QT_CONFIG(signaling_nan)` for NaN/Inf input rejection and warning behavior.
- Caching-path parity checks via `setCachingEnabled(true/false)` in multiple tests.
- Dependencies:
- QtTest (`QTEST_APPLESS_MAIN`, `QFETCH`, `QCOMPARE`, `QVERIFY`).
- Qt GUI geometry stack (`QPainterPath`, `QPainterPathStroker`, `QPen`, `QTransform`, `QRegion`).
- QtCore I/O/temp (`QFile`, `QTemporaryDir`, `QDataStream`), math helpers (`qCos`, `qSin`, `qDegreesToRadians`, `qSNaN`, `qInf`).
- Integration role:
- Acts as regression protection for many historical bug classes (explicit QTBUG references in intersection tests).
- Validates behavior contracts likely depended on by painting/rasterization code and higher-level widgets/graphics features.
- Risks:
- Floating-point sensitivity: many fuzzy comparisons and geometry edge cases can be platform/compiler sensitive.
- A few expected values are approximate constants (e.g., lengths), potentially brittle with algorithmic changes.
- Very broad file scope means failures may be hard to localize quickly without filtering test functions.
- Study notes:
- `contains`/`intersects` tests encode subtle fill-rule semantics (`OddEvenFill` vs `WindingFill`) and are key for understanding Qt path area logic.
- Tests intentionally cover implicit `moveTo`, close-subpath behavior, and copy-on-write detach correctness.
- Serialization test moved to temp dir, reducing filesystem side effects; `cleanupTestCase` still removes `data` in working dir as a safeguard.



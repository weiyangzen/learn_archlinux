# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/cmptest/tst_cmptest.cpp

Source group: `group-016504-06f5e7dc9473`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/testlib/selftests/cmptest/CMakeLists.txt`

**Purpose**
- Defines the `cmptest` selftest executable for Qt TestLib comparison/verification behavior checks.
- Keeps test local (`NO_INSTALL`) and enables exception support for this binary (`EXCEPTIONS`).

**Important symbols/configuration**
- `qt_internal_add_executable(cmptest ...)` builds from `tst_cmptest.cpp`.
- Links `Qt::Test` always.
- Conditionally links `Qt::Gui` via `qt_internal_extend_target(... CONDITION TARGET Qt::Gui ...)`.
- `qt_internal_apply_testlib_coverage_options(cmptest)` applies testlib coverage instrumentation/options.

**Dependencies**
- Build-time: Qt internal CMake API, `Qt::Test`, optional `Qt::Gui`.
- Runtime behavior differs by GUI availability because GUI-specific test slots are `#ifdef QT_GUI_LIB`.

**Integration role**
- Part of `tests/auto/testlib/selftests`: validates test framework diagnostics/macros themselves, not app features.
- Serves as a regression guard for compare/verify output formatting and timeout behavior.

**Risks**
- Conditional GUI linkage can cause coverage gaps if CI jobs omit `Qt::Gui`.
- Internal CMake helpers imply coupling to Qt’s in-repo build system conventions.

**Study notes**
- This file is intentionally minimal; most semantic coverage is in `tst_cmptest.cpp`.
- For portability analysis, inspect where `Qt::Gui` is enabled in CI matrix.

---

## `sources/desktop/qtbase/tests/auto/testlib/selftests/cmptest/tst_cmptest.cpp`

**Purpose**
- Exercises `QCOMPARE`, `QCOMPARE_EQ`, `QVERIFY`, `QVERIFY2`, and `QTRY_*` macro behavior across many types and failure modes.
- Validates failure text quality for registered/unregistered types, containers, pointers/nullptr, flags, GUI value types, and timed retry semantics.

**Important symbols/configuration**
- Test class: `tst_Cmptest : QObject` with many private slots run by `QTEST_MAIN`.
- Enum coverage:
- `MyUnregisteredEnum` (unregistered),
- `Qt::DayOfWeek` (registered enum with non-zero start),
- `MyClassEnum` with `Q_ENUM`.
- Flags coverage:
- `UnregisteredEnum` + `QFlags` typedef `UnregisteredFlags`,
- `Q_DECLARE_METATYPE(UnregisteredFlags)` for test-data transport.
- Custom type-string behavior:
- `UnknownType` only `operator==` (tests unknown type diagnostics),
- `CustomType` with `QDebug operator<<` (tests debug-stream-based comparison text),
- `DeferredFlag` plus `toString(const DeferredFlag&)` (custom printable + async state transitions).
- Timeout behavior:
- Uses `QTest::defaultTryTimeout` and `QAtomicScopedValueRollback` to verify scoped override/reset.
- Uses `std::chrono` literals (`1ms`, `5s`, `1s`) for modern timeout APIs.
- GUI-gated tests under `#ifdef QT_GUI_LIB` for `QColor`, `QPixmap`, `QImage`, `QRegion`, vectors, `QPalette`.
- Inline XPM fixtures (`xpmPixmapData*`) provide deterministic pixmap/image data.

**Dependencies**
- Core: `QTest`, `QCoreApplication`, `QTimer`, `QVariant`, `QMetaType`, containers.
- Optional GUI: `QColor`, `QImage`, `QPalette`, `QPixmap`, `QVector2D/3D/4D`, `QRegion`.
- STL: `std::vector`, chrono literals.
- Meta-object/MOC: `Q_OBJECT`, slot invocation, included `tst_cmptest.moc`.

**Integration role**
- Selftest for Qt TestLib correctness and diagnostic stability.
- Acts as regression coverage for:
- comparison of heterogenous/container types,
- message parsing edge cases (`QVERIFY2` with parenthetical text),
- retry-loop semantics (`QTRY_*` immediate check + eventual success/failure),
- default timeout global state handling.

**Risks**
- Expected-failure tests (`QEXPECT_FAIL`) can mask real regressions if row names/messages drift.
- Timing-sensitive tests (`QTimer::singleShot(50ms)`, short timeouts) can be flaky under slow/loaded CI.
- Global timeout mutation (`QTest::defaultTryTimeout`) is scoped, but any future parallel execution model could make this fragile.
- GUI-dependent paths may diverge from headless CI behavior.
- `toString` allocates via `qstrdup`; pattern relies on Qt test framework ownership conventions.

**Study notes**
- File intentionally includes both passing and failing `QCOMPARE`/`QVERIFY` calls to validate output formatting, not just logic truth.
- Lambda-wrapped assertions are used repeatedly to isolate expression forms and force separate diagnostic paths.
- `compareQPalettes_data()` explicitly normalizes palette defaults first, documenting prior environment-dependent instability (shell vs generated-output path).
- Good reference for adding new Qt TestLib diagnostic tests: combine `_data()` rows with deliberate mismatch categories and explicit expected-fail rows.


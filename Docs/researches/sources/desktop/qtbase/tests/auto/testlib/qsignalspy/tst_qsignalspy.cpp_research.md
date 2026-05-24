# Research: sources/desktop/qtbase/tests/auto/testlib/qsignalspy/tst_qsignalspy.cpp

Source group: `group-016484-0aea16f55d67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/qsignalspy/.gitignore`

**Purpose**
- Ignores the built test binary `tst_qsignalspy` in this test directory.

**Important symbols/configuration**
- Single ignore entry: `tst_qsignalspy`.

**Dependencies**
- None at runtime; tied to local build artifact naming.

**Integration role**
- Keeps working tree clean when building/running the `qsignalspy` autotest locally.

**Risks**
- If build output name changes, ignore rule may become stale and artifacts may appear in git status.

**Study notes**
- Confirms expected test target name used by build files.

---

### FILE: `sources/desktop/qtbase/tests/auto/testlib/qsignalspy/CMakeLists.txt`

**Purpose**
- Defines and registers the `tst_qsignalspy` Qt autotest target.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
  - `cmake_minimum_required(VERSION 3.16)`
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test target declaration:
  - `qt_internal_add_test(tst_qsignalspy SOURCES tst_qsignalspy.cpp)`

**Dependencies**
- Qt build internals (`Qt6BuildInternals`) in standalone mode.
- Qt’s internal CMake test macro `qt_internal_add_test`.

**Integration role**
- Connects this test source into QtBase’s automated test suite and also supports standalone test builds.

**Risks**
- Internal macro usage means coupling to Qt’s internal build system conventions.
- Standalone path relies on specific internal package/component availability.

**Study notes**
- Minimal CMake: all test behavior lives in `tst_qsignalspy.cpp`.

---

### FILE: `sources/desktop/qtbase/tests/auto/testlib/qsignalspy/tst_qsignalspy.cpp`

**Purpose**
- Comprehensive regression/behavior test suite for `QSignalSpy` across old string-based connects, function-pointer connects, `QMetaMethod` construction, wait semantics, metatype handling, and cross-thread signaling.

**Important symbols/configuration**
- Main test class: `tst_QSignalSpy : QObject`, with many `private slots` as test cases.
- Helper signal senders:
  - `QtTestObject` (`sig0`, `sig1`, `sigLong`, `sig2`)
  - `QtTestObject2` (`sig`, `sig2`, `sig3`, `sig4`, `sig5`, `sig6`, `sig7`)
  - `QtTestObject3` (`sig1`, `sig2`, `sig3`)
  - `EmitSignal_Thread : QThread` for cross-thread race coverage.
- Meta/object system pieces:
  - `Q_OBJECT`, `Q_SIGNALS`, `Q_DECLARE_METATYPE(QMetaMethod)`.
  - `qRegisterMetaType<int *>("int*")` for pointer argument capture.
- Time/wait behavior:
  - `QSignalSpy::wait(...)` with short and long timeouts.
  - `QTimer::singleShot(...)` for controlled emission timing.
  - Mixed timeout styles (`int` ms and `5s` chrono literal).
- Warning-path validation:
  - `QTest::ignoreMessage(...)` asserts exact warning text for invalid cases/unregistered types.
- Entry point:
  - `QTEST_MAIN(tst_QSignalSpy)` and `#include "tst_qsignalspy.moc"`.

**Dependencies**
- Qt TestLib: `QTest`, QCOMPARE/QVERIFY/QTRY_COMPARE, data-driven rows.
- Qt Core: `QObject`, `QSignalSpy`, `QTimer`, `QDateTime`, `QVariant`, `QMetaMethod`, `QThread`, string/date/value metatypes.

**Integration role**
- Guards `QSignalSpy` API behavior and backward compatibility for:
  - Legacy `SIGNAL(...)` syntax.
  - Typed function-pointer syntax.
  - `QMetaMethod` constructor/validation paths.
  - Event-loop wait behavior and multi-emission semantics.
  - Cross-thread signal delivery without race regressions.

**Risks**
- Timing-sensitive tests (`1ms`, `200ms`, `500ms`, `800ms`) can be flaky under heavy CI load.
- Some checks depend on exact warning strings; message wording changes can break tests without behavior regression.
- Pointer and custom type tests depend on metatype registration and Qt metaobject rules; missing registration causes expected invalid spy states.
- A few typedef-related tests are commented out, indicating known/legacy limitations or unstable expectations.

**Study notes**
- Good reference for correct `QSignalSpy` extraction patterns:
  - Primitive args via `toInt()`/casts.
  - Object/pointer args via `constData()` pointer reinterpretation and `qvariant_cast`.
- Demonstrates both positive and negative construction paths (`isValid()` checks).
- Cross-thread case (`signalSpyDoesNotRaceOnCrossThreadSignal`) is key for concurrency regression analysis.


# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qpermission/tst_qpermission.cpp

Source group: `group-015292-7efc5cf2b548`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qpermission/.gitignore`
- **Purpose**: Ignores local test binary artifact `tst_qpermission`.
- **Important symbols/config**: Single entry `tst_qpermission`.
- **Dependencies**: None (Git ignore rule only).
- **Integration role**: Keeps build outputs from this test directory out of version control.
- **Risks**: Minimal; if binary name changes, ignore rule may become stale.
- **Study notes**: Confirms expected test target name matches CMake target.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qpermission/CMakeLists.txt`
- **Purpose**: Defines build logic for the `tst_qpermission` auto-test.
- **Important symbols/configuration**:
  - Standalone-test bootstrap block (`Qt6BuildInternals`, `STANDALONE_TEST`) when not building as part of full Qt tree.
  - Feature gate: `if (NOT QT_FEATURE_permissions) return()`.
  - Test target: `qt_internal_add_test(tst_qpermission ...)` with source `tst_qpermission.cpp`.
  - Linked library: `Qt::Core`.
- **Dependencies**:
  - CMake >= 3.16 (for standalone path).
  - Qt build internals and Qt Core.
- **Integration role**: Ensures permission test is only compiled when permission feature is enabled; integrates into Qt’s auto-test system.
- **Risks**:
  - Silent skip when `QT_FEATURE_permissions` is off can hide regressions in environments where feature is disabled.
- **Study notes**:
  - Validate CI matrix includes at least one config with `QT_FEATURE_permissions=ON`.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qpermission/tst_qpermission.cpp`
- **Purpose**: Verifies `QPermission` type-erasure/conversion behavior and `QCoreApplication::requestPermission(...)` callback overload semantics (compile-time and runtime), including thread/context handling.
- **Important symbols/configuration**:
  - `DummyPermission` with `using QtPermissionHelper = void;` to satisfy minimal compatibility.
  - `Q_DECLARE_METATYPE(DummyPermission)` for metatype handling.
  - `tst_QPermission` test slots:
    - Conversion coverage across `DummyPermission`, `QLocationPermission`, `QCalendarPermission`, `QContactsPermission`, `QCameraPermission`, `QMicrophonePermission`, `QBluetoothPermission`.
    - `conversionMaintainsState()` checks value persistence and type mismatch returning `std::nullopt`.
    - Async/callback behavior tests:
      - `functorWithoutContext()`
      - `functorWithContextInThread()`
      - `receiverInThread()`
      - `destroyedContextObject()`
  - Compile-time compatibility checks via detection idiom:
    - `wrapRequestPermission(...)`, `CompatibleTest`, `static_assert(qxp::is_detected_v<...>)`.
  - Platform-specific warning handling on Darwin with `QTest::ignoreMessage(...)` for missing permission plugin.
  - `QTEST_APPLESS_MAIN(tst_QPermission)`.
- **Dependencies**:
  - Qt Core permission types and `QPermission`.
  - Qt Test framework (`QTest`, `QTRY_COMPARE`, `QVERIFY`, etc.).
  - Threading/event-loop behavior (`QCoreApplication`, `QThread`, async callback dispatch).
- **Integration role**:
  - Acts as API-contract regression coverage for permission wrappers and callback overload resolution.
  - Validates cross-thread callback delivery when context/receiver lives in another thread.
  - Guards against unsafe callback invocation after context destruction.
- **Risks**:
  - Potential flakiness from async timing (`QTRY_COMPARE`, fixed waits like `qWait(100)`).
  - Darwin warning expectations are regex-based and may break if warning text changes.
  - Some checks are compile-only assertions; runtime behavior for rejected signatures is not exercised (by design).
- **Study notes**:
  - Useful companion reading: implementation of `QCoreApplication::requestPermission` overload set and permission backend/plugin resolution.
  - The tests imply key guarantees:
    1. `QPermission` preserves concrete permission state.
    2. `value<T>()` is type-safe (`nullopt` on mismatch).
    3. Context-bound callbacks should execute in context thread and be dropped if context is destroyed.


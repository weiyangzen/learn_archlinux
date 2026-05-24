### `sources/desktop/qtbase/tests/auto/corelib/kernel/qobject/tst_qobject.cpp` (chunk `5f5b8fa4fab8-00002-of-00002`)

**Purpose**
- This chunk is a dense regression/behavioral test block for `QObject` signal-slot mechanics, connection lifetime, functor handling, exception safety, queued delivery semantics, and compile-time callable compatibility checks.
- It validates both public API behavior and internal paths (`QObjectPrivate`, `QAbstractDeclarativeData`) under guarded build configs.

**Important Symbols / Configuration**
- Runtime test functions: `connectBase`, `connectWarnings`, `qmlConnect`, `qmlConnectToQObjectReceiver`, `exceptions`, `mutableFunctor`, `checkArgumentsForNarrowing`, `nullReceiver`, `functorReferencesConnection`, `disconnectDisconnects`, `singleShotConnection`, `emitToDestroyedClass`, `declarativeData`, `asyncCallbackHelper`, `disconnectQueuedConnection_pendingEventsAreDelivered`, `timerWithNegativeInterval`, `emptyQueuedMetaCallEvent`.
- Key helper classes/structs:
  - `SubSender`, `QmlReceiver`, `ExceptionThrower`, `CountedExceptionThrower`, `ReceiverDisconnecting`, `DeleteThisReceiver`, `AsyncCaller`.
  - Namespace test harnesses: `EmitToDestroyedClass`, `QtDeclarative`.
- Compile/config guards:
  - `#ifdef QT_BUILD_INTERNAL` for private API/internal invariants.
  - `#ifndef QT_NO_EXCEPTIONS` for exception propagation and cleanup tests.
  - Compiler-specific paths in narrowing tests: GCC/Clang/MSVC/GHS conditionals.
- Compile-time checks:
  - Extensive `static_assert` matrix for `QtPrivate::AreArgumentsConvertibleWithoutNarrowingBase`.
  - `QtPrivate::HasQ_OBJECT_Macro` checks.
  - Callable compatibility checks via `QtPrivate::AreFunctionsCompatible` and `AssertCompatibleFunctions`.

**Dependencies**
- Qt Core primitives: `QObject`, `QMetaObject::Connection`, `QEventLoop`, `QTimer`, `QPointer`, `QSharedPointer`, `QWeakPointer`, `QScopedPointer`, `QScopedValueRollback`.
- Qt Test framework: `QVERIFY`, `QCOMPARE`, `QTRY_COMPARE`, `QSKIP`, `QTest::ignoreMessage`, `QFAIL`.
- Qt internal/private APIs:
  - `QObjectPrivate::connect/disconnect/get`
  - `QtPrivate::QSlotObjectBase` and callable helpers
  - `QAbstractDeclarativeData` callback function pointers
  - `QQueuedMetaCallEvent` internal constructor path
- C++ STL: `std::exception`, `std::unique_ptr`, `std::shared_ptr`, `std::function`, type traits.

**Integration Role**
- Serves as a core contract suite for QObject behavior in qtbase:
  - Connection/disconnection correctness across member-slot, functor, lambda, and private slot object paths.
  - Single-shot semantics (direct and queued), including reconnect/disconnect during emission.
  - Object lifetime interactions (receiver deletion, sender destruction, self-disconnect).
  - Internal ABI-sensitive behavior around declarative data hooks and QML-style slot objects.
  - Compiler/type-system contract checks that protect signal-slot argument conversion safety.

**Risks / Fragility**
- Warning-message string matching is brittle to wording changes.
- Timing-sensitive queued tests (`QTRY_COMPARE`, event loop waits) can be flaky under heavy load.
- Compiler/version-conditional `static_assert` logic is maintenance-heavy and may break with toolchain evolution.
- Internal API tests (`QT_BUILD_INTERNAL`) are tightly coupled to private implementation details.
- Exception-path tests depend on exception-enabled builds and exact unwinding/cleanup behavior.

**Study Notes**
- Read this chunk as a matrix of edge cases rather than linear feature flow.
- Separate concerns while studying:
  - Connection API semantics
  - Lifetime/reentrancy cases
  - Compile-time callable/type narrowing validation
  - Internal/private integration checks
- `functorReferencesConnection` and `singleShotConnection` are especially useful for understanding reentrancy-safe disconnect behavior and connection-handle invalidation timing.

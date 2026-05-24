## `sources/desktop/qtbase/tests/auto/corelib/kernel/qobject/tst_qobject.cpp` (chunk `00001/00002`)

### Purpose
This chunk is the first large half of Qt’s core `QObject` regression/behavior test suite. It validates signal/slot semantics, meta-object behavior, thread affinity, event delivery, property/meta-type conversion, and object lifetime safety across legacy and modern connect APIs.

### Important symbols and configuration
- `class tst_QObject : public QObject`: main `QTest` test case with many `private slots` as test functions.
- Compile/config guards:
- `QT_NO_NARROWING_CONVERSIONS_IN_CONNECT` is explicitly undefined for narrowing tests.
- `#if QT_CONFIG(process)` gates process-based tests.
- `#ifdef QT_BUILD_INTERNAL` enables private API tests (`QObjectPrivate`, parent event internals, private-slot connect).
- Test helper classes used repeatedly:
- `SenderObject`, `ReceiverObject`, `NotifyObject`, `SequenceObject`, `MoveToThreadObject`, `ManySignals`, `ReturnValue`, etc.
- Global/static test state:
- `instanceCount`, `CheckInstanceCount` for copy/lifetime checks.
- `countedStructObjectsCount` for functor leak checks.
- `s_eventSpyCounter`, `s_static_slot_checker`, `receivedCount`.

### Dependencies
- Qt test/runtime: `QTest`, `QCoreApplication`, `QMetaObject`, `QMetaMethod`, `QVariant`, `QProperty`, `QTimer`, `QPointer`.
- Concurrency/eventing: `QThread`, `QMutex`, `QWaitCondition`, `QAbstractEventDispatcher`, queued/blocking connections.
- Optional/process/network: `QProcess` (guarded), `QTcpServer`, `QTcpSocket`.
- Regex/log validation: `QRegularExpression`, `QTest::ignoreMessage`.
- Meta-type serialization: `QMetaType`, `QDataStream`, `Q_DECLARE_METATYPE`, `qRegisterMetaType`.

### Integration role
- Acts as a contract suite for `QObject` internals and public API compatibility.
- Covers both old string-based `SIGNAL/SLOT` and PMF/functor connects, ensuring behavior parity where expected.
- Encodes historical bug regressions (deadlocks, deletion during emission, connection list mutation during emit, dynamic property events, move-to-thread edge cases).
- Serves as a stability net for moc/metaobject behavior (overloads, defaults, interfaces, incomplete/forward-declared types, return-value forwarding).

### Risks and fragile areas
- Timing/thread sensitivity:
- Blocking queued tests and event-loop-driven checks can be flaky under slow CI or unusual dispatchers.
- External/environment coupling:
- `threadSignalEmissionCrash()` opens localhost socket in loop; behavior depends on local stack.
- `recursiveSignalEmission()` depends on helper executable presence and process support.
- Message-string coupling:
- Many assertions rely on exact warning text via `QTest::ignoreMessage`; brittle across wording changes.
- Global mutable counters:
- Shared static counters increase cross-test interference risk if future tests become parallelized.
- Internal API paths:
- `QT_BUILD_INTERNAL` branches test non-public behavior; portability differs for external consumers.

### Study notes
- The chunk is best read by feature clusters:
1. Connect/disconnect semantics and notify hooks.
2. Emission order and mutation during emit.
3. Type system/property/meta-method behavior.
4. Thread affinity and move-to-thread propagation (events/timers/socket notifiers).
5. Functor/lambda lifecycle and leak/deadlock safety.
- Keep in mind this is partial file coverage (`00001/00002`); later tests in chunk `00002` likely continue advanced/edge behaviors and should be read before concluding full suite intent.

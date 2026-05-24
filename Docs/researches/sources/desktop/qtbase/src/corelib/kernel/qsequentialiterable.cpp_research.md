# Research: sources/desktop/qtbase/src/corelib/kernel/qsequentialiterable.cpp

Source group: `group-014225-3082c9cad08b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qproperty.h`
- **Purpose:** Public core of Qt’s C++ property/binding system (`QProperty`, `QBindable`, observers, binding wrappers, QObject bindable/computed property macros).
- **Important symbols/config:**
  - Source-location capture macros (`QT_PROPERTY_DEFAULT_BINDING_LOCATION`) with compiler-specific workarounds.
  - `QPropertyData<T>` storage traits (`parameter_type`, `rvalue_ref`) for value/reference efficiency.
  - Binding API: `QUntypedPropertyBinding`, `QPropertyBinding<T>`, `Qt::makePropertyBinding`.
  - Observer API: `QPropertyObserver`, `QPropertyChangeHandler`, `QPropertyNotifier`.
  - Bridge API: `QUntypedBindable`, `QBindable<T>`, `QBindableInterface` and per-property specializations.
  - QObject integration macros: `Q_OBJECT_BINDABLE_PROPERTY*`, `Q_OBJECT_COMPUTED_PROPERTY`.
- **Dependencies:** `qpropertyprivate.h`, `qbindingstorage.h`, `QMetaType`, QObject/meta-property APIs, type-trait machinery.
- **Integration role:** Front door for consumers and internals; maps typed properties to untyped/metaobject plumbing and to QObject property ecosystems.
- **Risks:** Heavy template complexity, subtle observer-list mutation semantics, metatype mismatch paths, compiler/version differences around `source_location`.
- **Study notes:** Read with `qpropertyprivate.h` and `qproperty_p.h` together; track where public inline logic delegates to private helpers.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qproperty_p.h`
- **Purpose:** Private/internal extensions for property/binding runtime mechanics and compat property behavior.
- **Important symbols/config:**
  - `QBindingObserverPtr`, `QPropertyObserverPointer`, `QPropertyBindingDataPointer` for observer/binding pointer choreography.
  - `QPropertyBindingPrivate` (core binding object): lifecycle, dependency observer allocation, loop detection, notification scheduling.
  - Evaluation guards: `BindingEvaluationState`, `CompatPropertySafePoint`, `CurrentCompatPropertyThief`.
  - `QObjectCompatProperty<...>` template + related macros `Q_OBJECT_COMPAT_PROPERTY*`.
  - `QUntypedBindablePrivate` accessor helpers.
- **Dependencies:** Public property API (`qproperty.h`), internal binding data (`qpropertyprivate.h`), QObject/metaobject internals.
- **Integration role:** Performance-critical implementation layer sitting between public property templates and `qproperty.cpp` runtime.
- **Risks:** Complex pointer-tag/list invariants, reentrancy and self-dependency pitfalls, compat wrapper edge cases with custom getters/signals.
- **Study notes:** Focus on `evaluateRecursive_inline()` and `QPropertyObserverPointer::notify()` comments—they explain key safety invariants.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qpropertyprivate.h`
- **Purpose:** Low-level private primitives for property bindings: refcounted binding ptr, binding function vtables, and `QPropertyBindingData`.
- **Important symbols/config:**
  - `QPropertyBindingPrivatePtr` manual intrusive ref wrapper.
  - `BindingFunctionVTable` / `bindingFunctionVTable<>` for typed/untyped binding invocation.
  - `QPropertyBindingData` tagged-pointer state machine (`BindingBit`, `DelayedNotificationBit`) and observer registration/notification.
  - `QTagPreservingPointerToPointer` for tagged linked-list back-links.
- **Dependencies:** `QMetaType`, tagged pointer support, container forward decls, binding storage consumers.
- **Integration role:** Foundational ABI-level substrate used by `qproperty.h` and `_p.h`; owns binding-vs-observer representation choice.
- **Risks:** Bit-tag/proxy indirection complexity; correctness depends on strict access patterns via `d_ref()/d()`.
- **Study notes:** Understand `QPropertyBindingData::d_ptr` encoding first; most higher-level behavior reduces to this state machine.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qsequentialiterable.cpp`
- **Purpose:** Deprecated `QSequentialIterable` implementation for iterating/mutating sequential containers wrapped in `QVariant`.
- **Important symbols/config:** `addValue`, `removeValue`, `at`, `set`, iterator dereference operators.
- **Dependencies:** `qiterable_impl.h`, `QMetaSequence`, `QVariantTypeCoercer`.
- **Integration role:** Legacy adapter from QVariant-based APIs to meta-sequence container operations.
- **Risks:** Runtime capability checks (`canSetValueAtIndex`, etc.) mean behavior depends on container metainfo; deprecated path may receive less hardening.
- **Study notes:** Compare with `QMetaSequence::Iterable` migration target; this file is mostly compatibility glue.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qsequentialiterable.h`
- **Purpose:** Deprecated public declarations for QVariant-backed sequential iteration API.
- **Important symbols/config:** `QSequentialIterable`, `QSequentialIterator`, `QSequentialConstIterator`, iterator-category typedefs; explicit note that random access iteration is broken.
- **Dependencies:** `QIterable<QMetaSequence>`, `QVariantRef/QVariantPointer`, coercion helpers.
- **Integration role:** API surface retained for compatibility while steering users to `QMetaSequence` iterables.
- **Risks:** Deprecated and behavior caveats; random-access mismatch can surprise consumers.
- **Study notes:** Pay attention to inline `QVariantRef` conversions/assignments for type coercion behavior.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qsignalmapper.cpp`
- **Purpose:** Implements `QSignalMapper`, a legacy signal fan-in mapper from sender object to mapped int/string/object.
- **Important symbols/config:** `QSignalMapperPrivate` hash tables and `emitMappedValues`; overloads of `setMapping`, `mapping`, `map`.
- **Dependencies:** QObject signals/slots, `QHash`, QObject destruction signal.
- **Integration role:** Backward-compatible helper predating widespread lambda slot usage.
- **Risks:** `mapping(value)` uses reverse lookup (`QHash::key`) and may be ambiguous for duplicate mapped values; removeMappings does not disconnect source signals.
- **Study notes:** Docs already recommend lambdas for new code; treat this as compatibility infrastructure.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qsignalmapper.h`
- **Purpose:** Public declaration of `QSignalMapper`.
- **Important symbols/config:** three mapping overload sets + `mappedInt/mappedString/mappedObject` signals; `map()` slots.
- **Dependencies:** QObject meta-object system.
- **Integration role:** API contract consumed by legacy app code and examples.
- **Risks:** Same semantic limitations as implementation (reverse lookup ambiguity, legacy pattern).
- **Study notes:** Small header; most behavior interest is in `.cpp`.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qsingleshottimer.cpp`
- **Purpose:** Internal helper object implementing one-shot timer delivery for `QTimer::singleShot` paths.
- **Important symbols/config:** constructors wiring timeout target; `startTimerForReceiver()` thread-affinity handoff via posted `StartTimerEvent`; `timerEvent()` dual-path start/finish logic.
- **Dependencies:** event dispatcher, `QDeadlineTimer`, QObjectPrivate/metaobject internals, thread affinity.
- **Integration role:** Ensures reliable single-shot delivery, including when receiver lives in another thread.
- **Risks:** Self-owning/deferred-start pattern is subtle (`delete this`, `unique_ptr` in event); thread move correctness is critical.
- **Study notes:** Follow lifecycle carefully: construct -> maybe move/post event -> timer fires -> emit timeout -> self-delete.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qsingleshottimer_p.h`
- **Purpose:** Private declaration for `QSingleShotTimer`.
- **Important symbols/config:** `StartTimerEvent` carrying `unique_ptr<QSingleShotTimer>` and `QDeadlineTimer`; `Duration` alias to dispatcher duration.
- **Dependencies:** QObject, event dispatcher/timer event primitives.
- **Integration role:** Internal contract used by `qtimer.cpp`.
- **Risks:** Private API only; ownership semantics tightly coupled to `.cpp` behavior.
- **Study notes:** Header is compact; understand with implementation simultaneously.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qsocketnotifier.cpp`
- **Purpose:** Implements `QSocketNotifier`, integrating fd/socket readiness into Qt event loop.
- **Important symbols/config:** constructor registration with thread event dispatcher, `setEnabled`, `event()` handling of `SockAct/SockClose`, legacy + new `activated` signal emissions.
- **Dependencies:** `QAbstractEventDispatcher`, QObject thread data, meta-type registration for `QSocketDescriptor` and notifier type.
- **Integration role:** Core event-loop bridge for low-level I/O readiness on native descriptors.
- **Risks:** Thread-affinity restriction on enable/disable; validity/dispatcher lifetime checks; Windows non-blocking side effect documented.
- **Study notes:** `event()` path and thread-change handling are key for correctness during object migration/shutdown.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qsocketnotifier.h`
- **Purpose:** Public API for socket/fd readiness notifier and `QSocketDescriptor` wrapper.
- **Important symbols/config:** `Type` enum, `setSocket()/isValid()/setEnabled()`, dual `activated` signal forms, platform-specific `QSocketDescriptor` type behavior.
- **Dependencies:** QObject meta-object macros, platform macros (`Q_OS_WIN`).
- **Integration role:** Stable API boundary for applications and internal components needing fd events.
- **Risks:** Signal overload compatibility complexity; descriptor type differences across OSes.
- **Study notes:** Note the `Q_MOC_RUN` signal-default trick for old string-based connect compatibility.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qsystemerror.cpp`
- **Purpose:** Converts native/standard-library error codes into human-readable `QString`s.
- **Important symbols/config:** POSIX `strerror_r` dual-signature handling; Windows `FormatMessage`; translation shortcuts for common errno values.
- **Dependencies:** libc errno APIs, optional `QCoreApplication` translation, Windows APIs and COM error helper.
- **Integration role:** Shared utility used by low-level I/O/system-facing code to surface diagnostics.
- **Risks:** Platform conditional complexity; localized vs raw system message differences; fallback strings for unknown errors.
- **Study notes:** Distinguish `QSystemError::string(scope, code)` from convenience wrappers (`stdString`, `windowsString`, `qt_error_string`).

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qsystemerror_p.h`
- **Purpose:** Private declaration of lightweight `QSystemError` value object + static string helpers.
- **Important symbols/config:** `ErrorScope` enum, `ok()/scope()/error()`, static constructors (`stdError`, `nativeError` on Windows).
- **Dependencies:** Qt private global header, `QString`.
- **Integration role:** Internal error transport and formatting interface.
- **Risks:** Private header stability warning; behavior depends on `.cpp` platform branches.
- **Study notes:** Simple data wrapper; key value is consistent scope tagging.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qt_attribution.json`
- **Purpose:** Third-party attribution metadata for macOS `QEventDispatcher` component.
- **Important symbols/config:** `Id`, license (`BSD-3-Clause`), file/license references, copyright.
- **Dependencies:** Build/compliance tooling consuming attribution manifests.
- **Integration role:** Legal/compliance documentation, not runtime code.
- **Risks:** If stale/inaccurate, licensing compliance risk.
- **Study notes:** Verify `LicenseFile` presence and packaging/export pipeline inclusion.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qtestsupport_core.cpp`
- **Purpose:** Implements core test timing helpers (`QTest::qSleep`, `QTest::qWait`) and default try-timeout storage.
- **Important symbols/config:** `QTest::defaultTryTimeout` atomic default (5s), event-processing wait loop using `QDeadlineTimer`.
- **Dependencies:** `QCoreApplication` event processing, C++ chrono/thread sleep.
- **Integration role:** Timing/polling backbone for Qt test utilities/macros.
- **Risks:** Blocking `qSleep` can stall tests/network; `qWait` loops and sleep granularity affect timing determinism.
- **Study notes:** Distinguish `qSleep` (blocking) vs `qWait` (event-processing); comments explain why `qWaitFor` isn’t reused directly.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qtestsupport_core.h`
- **Purpose:** Public/inline test support API and generic `qWaitFor` polling template.
- **Important symbols/config:** atomic `defaultTryTimeout`; `Internal::WaitForResult` customization points; templated `qWaitFor` with predicate semantics.
- **Dependencies:** `QCoreApplication`, `QDeadlineTimer`, chrono.
- **Integration role:** Used by test code and `QTRY_*`-style behaviors.
- **Risks:** Predicate side effects + event loop reentry can cause flakiness; timeout choice influences test stability/perf.
- **Study notes:** `waitForMore/waitForSucceeded` enables richer predicate return types beyond bool.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qtimer.cpp`
- **Purpose:** Main `QTimer` implementation (start/stop, interval handling, timer events, static `singleShot` machinery).
- **Important symbols/config:**
  - Interval validation/clamping (`checkInterval`), negative-interval warnings.
  - Property-backed state via `QTimerPrivate` compat/bindable properties.
  - `singleShotImpl` optimization for zero timeout (queued invoke without timer object where possible).
  - Cross-thread one-shot path via `QSingleShotTimer`.
- **Dependencies:** QObject timer APIs, event dispatcher remaining-time API, property internals, chrono conversions, metaobject internals.
- **Integration role:** Core timing primitive for Qt object/event model.
- **Risks:** Thread-affinity requirements, overflow/clamping behavior, zero-timeout misuse can starve event loop.
- **Study notes:** Read with `qtimer_p.h` and `qsingleshottimer*`; many behaviors are property-driven and compatibility-gated by Qt version macros.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qtimer.h`
- **Purpose:** Public `QTimer` API declaration.
- **Important symbols/config:** bindable `Q_PROPERTY` fields (`singleShot`, `interval`, `timerType`, `active`), chrono-based overloads, templated functor `singleShot`, `callOnTimeout`.
- **Dependencies:** QObject/metaobject system, chrono, private functor context utilities.
- **Integration role:** App-facing timer abstraction and convenience API surface.
- **Risks:** Overload set is large; chrono unit conversions and versioned removed-since blocks can confuse migration.
- **Study notes:** `defaultTypeFor()` policy (precise for short single-shots, coarse for >=2s) is a key design choice.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qtimer_p.h`
- **Purpose:** Shared private data class for `QTimer` and `QChronoTimer`.
- **Important symbols/config:** `QTimerPrivate` with `id`, compat property `inter`, bindable `single/type`, computed `isActiveData`, optional chrono interval property for `QChronoTimer`.
- **Dependencies:** QObject private data, property private macros/templates, `qchronotimer.h`.
- **Integration role:** Central state+binding layer underpinning timer property APIs.
- **Risks:** Dual-mode (`isQTimer`) logic must remain consistent across both timer classes.
- **Study notes:** The property macros here directly explain bindable behavior seen in `QTimer`.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qtimerinfo_unix.cpp`
- **Purpose:** Unix timer queue/scheduling engine used by event dispatchers.
- **Important symbols/config:**
  - `QTimerInfoList` ordered timer container and activation loop.
  - Coarse/very-coarse rounding heuristics (`calculateCoarseTimerTimeout`, `roundToSecs`).
  - Wait/remaining-time calculations and register/unregister paths.
  - Global `qt_disable_lowpriority_timers`.
- **Dependencies:** steady clock, `QCoreApplication::sendEvent`, Unix-facing event loop internals.
- **Integration role:** Low-level policy+mechanics for timer wakeup batching and event delivery.
- **Risks:** Complexity in coalescing/rounding logic; reentrancy/deletion during activation handled via `activateRef` safeguards.
- **Study notes:** This file is key for understanding real timer behavior vs nominal intervals on Unix.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qtimerinfo_unix_p.h`
- **Purpose:** Private declarations for Unix timer info nodes and timer list manager.
- **Important symbols/config:** `QTimerInfo` fields (`timeout`, `interval`, `id`, `type`, `activateRef`), `QTimerInfoList` API (`registerTimer`, `activateTimers`, `timerWait`, etc.).
- **Dependencies:** `QAbstractEventDispatcher::Duration`, chrono, QObject.
- **Integration role:** Internal data model consumed by Unix event-dispatcher implementation.
- **Risks:** Raw-pointer ownership in list and activation reference protocol require strict discipline.
- **Study notes:** Pair with `.cpp` for algorithmic behavior; header defines lifecycle/signature contracts.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qtmetamacros.h`
- **Purpose:** Defines Qt meta-object macros (`Q_OBJECT`, `Q_PROPERTY`, signals/slots keywords, gadget/namespace annotations) and tooling annotations.
- **Important symbols/config:** `Q_MOC_OUTPUT_REVISION` (69), conditional keyword remapping, `Q_OBJECT` expansion, `QT_ANNOTATE_*` hooks, compiler warning suppression macros.
- **Dependencies:** `qglobal.h`, helper macros, moc/qdoc/toolchain preprocessor modes.
- **Integration role:** Fundamental preprocessor layer that enables Qt’s meta-object/moc pipeline.
- **Risks:** Macro-heavy; subtle differences between normal compile and `Q_MOC_RUN` mode can cause unexpected behavior.
- **Study notes:** Essential for understanding how class declarations become metaobject data and generated code expectations.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qtmocconstants.h`
- **Purpose:** Shared constants/flag enums used by generated moc code and metaobject tooling.
- **Important symbols/config:** `QtMocConstants::OutputRevision = 13`; `PropertyFlags`, `MethodFlags`, `MetaObjectFlag`, `MetaDataFlags`, `EnumFlags`.
- **Dependencies:** `qflags`, config macros, basic Qt types.
- **Integration role:** Versioned ABI contract between moc output and runtime metaobject readers/builders.
- **Risks:** Revision/flag mismatch between moc and runtime can break reflection/signals/properties.
- **Study notes:** Track comments mapping revisions to Qt versions/features.

---

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qtmochelpers.h`
- **Purpose:** Compile-time helper templates for constructing static metaobject tables used by moc-generated code.
- **Important symbols/config:**
  - `MetaObjectContents`, `StringData`/`stringData`.
  - `UintData` block framework and typed builders (`PropertyData`, `EnumData`, `SignalData`, `SlotData`, etc.).
  - `metaObjectData<...>()` assembler computing table offsets/metatype relocation array.
  - Helper ops (`indexOfMethod`, `setProperty`, `assignFlags`).
- **Dependencies:** `QMetaType`, `qtmocconstants.h`, C++20-ish utility headers.
- **Integration role:** Bridges generated C++ constexpr structures to runtime metaobject layout.
- **Risks:** Template/constexpr complexity, compile-time limits, strict coupling to metadata format revisions.
- **Study notes:** Best read alongside moc-generated output examples to map template blocks to final `staticMetaObject` data.


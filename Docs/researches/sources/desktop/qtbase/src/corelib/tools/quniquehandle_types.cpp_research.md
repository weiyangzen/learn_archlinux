# Research: sources/desktop/qtbase/src/corelib/tools/quniquehandle_types.cpp

Source group: `group-014266-35e27b53f87e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/tools/qsharedpointer.cpp`
- Purpose: Out-of-line/runtime support for `QSharedPointer`/`QWeakPointer` plus extensive qdoc API/internal documentation.
- Important symbols/configuration: `QtSharedPointer::ExternalRefCountData::getAndRef()`, `sharedPointerFromVariant_internal()`, `weakPointerFromVariant_internal()`, pointer-tracking hooks `internalSafetyCheckAdd/Remove/CleanCheck`; macros `QT_NO_QOBJECT`, `QT_SHAREDPOINTER_TRACK_POINTERS`, optional `QT_SHARED_POINTER_BACKTRACE_SUPPORT`.
- Dependencies: `qsharedpointer.h`, `qshareddata.h`, `qset`, `qmutex`, `QObjectPrivate` internals, optional glibc/darwin backtrace APIs.
- Integration role: Bridges QObject-side weak tracking (`sharedRefcount` in `QObjectPrivate`) and shared-pointer infrastructure; enforces debug-time pointer uniqueness checks.
- Risks: Debug checks call `qFatal` on inconsistency; pointer-tracking has known MI/virtual-inheritance blind spots; QObject-tracking weak pointers cannot always be promoted to strong refs (`strongref < 0` path).
- Study notes: Distinguish documentation-only internals from active runtime code; pay attention to refcount lifecycle (`strongref` object lifetime, `weakref` control-block lifetime).

### `sources/desktop/qtbase/src/corelib/tools/qsharedpointer.h`
- Purpose: Public include facade for shared pointer APIs; qdoc-facing declarations when generating docs.
- Important symbols/configuration: `#ifndef Q_QDOC` includes full implementation header; `#else` exposes doc-only class/function signatures.
- Dependencies: `qglobal.h`, `qatomic.h`, `qshareddata.h`, and (non-qdoc) `qsharedpointer_impl.h`.
- Integration role: Stable public entry point while keeping template-heavy implementation separate.
- Risks: None in runtime logic here; main risk is API/documentation drift if qdoc declarations diverge from impl.
- Study notes: Treat this as API surface map, not behavior source.

### `sources/desktop/qtbase/src/corelib/tools/qsharedpointer_impl.h`
- Purpose: Full template implementation of `QSharedPointer`, `QWeakPointer`, `QEnableSharedFromThis`, and cast helpers.
- Important symbols/configuration: `ExternalRefCountData`, `ExternalRefCountWithCustomDeleter`, `ExternalRefCountWithContiguousData`, `internalSet()`, `deref()`, `create()`, owner-based ops (`owner_before/equal/hash`), compile switch `QT_SHAREDPOINTER_TRACK_POINTERS`, `QT_NO_QOBJECT`.
- Dependencies: atomics, metatype/qobject traits, optional `qobject_cast`, `std::shared_ptr`.
- Integration role: Core ownership/refcount engine used widely across QtCore and QObject-related conversions.
- Risks: Subtle atomic/refcount edge cases; weak-to-strong promotion races handled by CAS loop; virtual-base conversions in weak pointers require special paths; misuse of raw pointer constructors can still create duplicate control blocks.
- Study notes: Focus on control-block allocation/deletion and how `d` (control block) and `value` (possibly adjusted pointer) intentionally diverge.

### `sources/desktop/qtbase/src/corelib/tools/qsize.cpp`
- Purpose: Non-inline behavior/docs for `QSize` and `QSizeF`, plus streaming/debug operators.
- Important symbols/configuration: `transpose()`, `scaled(const QSize&, AspectRatioMode)`, `QDataStream << >>` for both types, `QDebug` formatters.
- Dependencies: `qsize.h`, `qdatastream.h`, `qdebug_p.h`, compile guards `QT_NO_DATASTREAM`, `QT_NO_DEBUG_STREAM`.
- Integration role: Implements runtime scaling math and serialization compatibility logic.
- Risks: Integer scaling path uses 64-bit intermediates but final cast can truncate/saturate expectations; version-1 datastream uses `qint16` for `QSize` (legacy format constraints).
- Study notes: Compare `QSize` integer rounding/truncation behavior vs `QSizeF` floating path.

### `sources/desktop/qtbase/src/corelib/tools/qsize.h`
- Purpose: Inline API and data layout for `QSize`/`QSizeF`.
- Important symbols/configuration: `QCheckedInt<int>` internal representation for `QSize`, saturating math via `qSaturateRound`, tuple protocol (`std::tuple_size/element`), fuzzy comparison semantics for `QSizeF` equality.
- Dependencies: `qcheckedint_impl.h`, margins/hash/type-trait utilities.
- Integration role: Fundamental geometry primitive used throughout Qt GUI/core APIs.
- Risks: `QSizeF` equality is fuzzy, not strict; direct mutable refs (`rwidth/rheight`) bypass higher-level invariants.
- Study notes: Understand validity semantics (`isNull/isEmpty/isValid`) and why they differ.

### `sources/desktop/qtbase/src/corelib/tools/qsmallbytearray_p.h`
- Purpose: Internal fixed-capacity byte container (stack-only, no heap) up to 256 bytes.
- Important symbols/configuration: template `QSmallByteArray<N>`, `m_size` as `quint8`, `assign()`, `resizeForOverwrite()`, conversion to `QByteArrayView`.
- Dependencies: `QByteArrayView`, std::array, limits.
- Integration role: Lightweight internal buffer for small binary payloads.
- Risks: `assign()` is intentionally underconstrained and uses `memcpy`; capacity checks are `Q_ASSERT` (debug-only), so misuse in release may overflow.
- Study notes: Note invariant mismatch: static assert allows `N <= 255` but `assign` asserts `otherSize < N` (not `<=`).

### `sources/desktop/qtbase/src/corelib/tools/qspan.h`
- Purpose: Qt span/view type (`QSpan`) modeled on `std::span`, with C++17 compatibility and Qt-oriented ergonomics.
- Important symbols/configuration: `q20::dynamic_extent`, `QSpanBase` fixed/dynamic specializations, ADL range detection (`adl_begin/data/size`), `first/last/subspan`, mutable-only `slice/chop` for dynamic spans, `as_bytes/as_writable_bytes`.
- Dependencies: iterator/type-trait/memory helpers, optional `<span>`, optional ranges enablement.
- Integration role: Non-owning contiguous view abstraction for API modernization away from container-specific signatures.
- Risks: Lifetime hazards (non-owning); many preconditions enforced with `Q_ASSERT`/`Q_PRE`; implicit constructors can ease migration but permit accidental bindings.
- Study notes: Key design tradeoff vs `std::span`: implicit conversions and `qsizetype` size semantics.

### `sources/desktop/qtbase/src/corelib/tools/qspan.qdoc`
- Purpose: Documentation source for `QSpan` semantics, constraints, and STL differences.
- Important symbols/configuration: sections on fixed vs dynamic extent, shallow const behavior, compatibility rules, Qt-vs-std differences.
- Dependencies: qdoc system only.
- Integration role: Canonical behavior contract for users and reviewers.
- Risks: Must stay aligned with template constraints and runtime assertions in `qspan.h`.
- Study notes: Good quick reference for migration expectations and undefined-behavior preconditions.

### `sources/desktop/qtbase/src/corelib/tools/qstack.cpp`
- Purpose: qdoc-only documentation unit for `QStack`.
- Important symbols/configuration: Documents `push/pop/top/swap` semantics.
- Dependencies: none meaningful at runtime (no code).
- Integration role: Explains stack-as-`QList` adapter behavior.
- Risks: Behavioral changes must be reflected in both this doc and `qstack.h`.
- Study notes: Confirms `QStack` is an API convenience layer, not independent container machinery.

### `sources/desktop/qtbase/src/corelib/tools/qstack.h`
- Purpose: Thin `QList<T>`-derived LIFO adapter.
- Important symbols/configuration: `push(const T&)`, `push(T&&)`, `pop()` via `takeLast()`, `top()` via `last()`, `swap()` constrained to `QStack`.
- Dependencies: `qlist.h`.
- Integration role: Compatibility/convenience container for stack use cases.
- Risks: Inherits full `QList` API, so non-LIFO operations remain possible.
- Study notes: Zero extra state; behavior is exactly delegated to `QList`.

### `sources/desktop/qtbase/src/corelib/tools/qtaggedpointer.h`
- Purpose: Low-level tagged-pointer utility storing small metadata in low alignment bits.
- Important symbols/configuration: `QtPrivate::TagInfo`, `tagMask()/pointerMask()`, `setTag()`, `data()`, custom pointer assignment preserving tag, equality compares pointer only (ignores tag).
- Dependencies: alignment/math/typeinfo helpers.
- Integration role: Space-efficient primitive for internal pointer-rich data structures.
- Risks: Requires alignment guarantees; tag overflow only asserted; reinterpret-cast/bit-masking assumptions are architecture-sensitive.
- Study notes: Important semantic: assigning pointer does not clear tag; copying whole object does.

### `sources/desktop/qtbase/src/corelib/tools/qtaggedpointer.qdoc`
- Purpose: Internal-facing docs for `QTaggedPointer`.
- Important symbols/configuration: explains alignment-bit tagging model and ownership caveat.
- Dependencies: qdoc.
- Integration role: Usage contract for low-level consumers.
- Risks: Misuse as owning pointer is explicitly disallowed.
- Study notes: Equality semantics (ignoring tag) are intentional and should be remembered.

### `sources/desktop/qtbase/src/corelib/tools/qtimeline.cpp`
- Purpose: Implementation of `QTimeLine` state machine, timing, looping, frame/value emission, and bindable-property behavior.
- Important symbols/configuration: `QTimeLinePrivate`, `setCurrentTime()` loop normalization, `QBasicTimer` + `QElapsedTimer`, properties (`duration`, `updateInterval`, `loopCount`, `direction`, `easingCurve`, `currentTime`), states (`NotRunning/Paused/Running`).
- Dependencies: QObject private/property internals, easing curve, timer/event classes.
- Integration role: Core timeline/animation utility used by Qt animation-like flows.
- Risks: Duration must be `> 0` (warning otherwise); loop math uses modulo/division and direction transforms; property bindings on `currentTime` are intentionally removed during progression.
- Study notes: Emission policy is delta-based (`valueChanged` on fuzzy change, `frameChanged` on frame change), with explicit transition-frame handling at loop boundaries.

### `sources/desktop/qtbase/src/corelib/tools/qtimeline.h`
- Purpose: Public `QTimeLine` API declaration with properties, signals, and control slots.
- Important symbols/configuration: `Q_PROPERTY` entries with bindables; slots `start/resume/stop/setPaused/setCurrentTime/toggleDirection`; virtual `valueForTime()`.
- Dependencies: `QEasingCurve`, `QObject`.
- Integration role: External control surface for timeline-driven updates.
- Risks: API allows subclass override of `valueForTime()`, which can bypass easing assumptions.
- Study notes: Binding-capable property design is central to Qt 6 integration patterns.

### `sources/desktop/qtbase/src/corelib/tools/qtools_p.h`
- Purpose: Internal misc utility header for ASCII/hex/octal helpers and allocation-size calculation declarations.
- Important symbols/configuration: `QtMiscUtils::*` constexpr char helpers, `qt_lencmp`, `qCalculateBlockSize`, `qCalculateGrowingBlockSize`.
- Dependencies: private global header, chrono/time/limits.
- Integration role: Shared low-level helpers across corelib internals, especially parsers and container allocation logic.
- Risks: Marked security-critical (data-parser); correctness of digit/hex helpers and block-size math interfaces is high impact.
- Study notes: Function declarations for block sizing are implemented elsewhere (`qarraydata.cpp`), so this is interface only.

### `sources/desktop/qtbase/src/corelib/tools/qtyperevision.cpp`
- Purpose: Runtime support/docs for `QTypeRevision` including stream/debug/hash operators and metatype registration.
- Important symbols/configuration: `QT_IMPL_METATYPE_EXTERN(QTypeRevision)`, datastream operators using encoded `quint16`, `QDebug` formatting (`major.minor`, `x`, `invalid`), `qHash`.
- Dependencies: qhash, optional qdatastream/qdebug.
- Integration role: Enables serialization/logging/hash usage of revision tokens in metaobject/versioning paths.
- Risks: Encoded format is 16-bit; callers must respect segment validity constraints defined in header.
- Study notes: Implementation is simple; most semantics live in constexpr header logic.

### `sources/desktop/qtbase/src/corelib/tools/qtyperevision.h`
- Purpose: Compact 2-byte version token type with optional major/minor segments and strong ordering.
- Important symbols/configuration: `SegmentUnknown = 0xff`, `fromVersion/fromMajor/fromMinor/fromEncodedVersion`, `toEncodedVersion`, custom `compareThreeWay` rule (`non-0 > unspecified > 0` for each segment), endian-aware member layout.
- Dependencies: compare/metatype/typeinfo/assert utilities.
- Integration role: Used for revision metadata in metaobject/property/method version signaling.
- Risks: Heavily template/constrained API; encoded-value assumptions (16-bit domain) are strict; ordering semantics are nontrivial and can surprise.
- Study notes: Important to internalize “unknown” is not simply max numeric value semantically; it has custom ordering meaning.

### `sources/desktop/qtbase/src/corelib/tools/quniquehandle_p.h`
- Purpose: Internal generic RAII wrapper for non-pointer-style resource handles with trait-defined invalid value and close operation.
- Important symbols/configuration: `QtUniqueHandleTraits::DefaultDeleter`, `QUniqueHandle<Traits, Deleter>`, move-only semantics, `reset/release/close/operator&`, compact deleter storage.
- Dependencies: assert/compare/swap/function-tools helpers, STL utility/type traits.
- Integration role: Standardizes safe ownership for OS/file/db handles in Qt internals.
- Risks: Destructor close failures are only `Q_ASSERT`-checked (debug); `operator&` requires invalid state and can be misused; assumes close failure is unrecoverable/ignorable.
- Study notes: Strong compile-time noexcept/static-assert contract on handle and deleter types is a key design constraint.

### `sources/desktop/qtbase/src/corelib/tools/quniquehandle_types.cpp`
- Purpose: Platform-specific close implementations for predefined `QUniqueHandle` trait types.
- Important symbols/configuration: Windows `CloseHandle` traits, POSIX FD close via `QT_CLOSE`, `FILE*` close via `fclose`.
- Dependencies: `quniquehandle_types_p.h`, platform defs, OS headers.
- Integration role: Concrete backend for common handle aliases.
- Risks: POSIX close/fclose marked not noexcept due to cancellation points; return-value semantics differ per API and must stay consistent with trait contract.
- Study notes: Verify close-return conventions carefully (especially `fclose` success/failure polarity).

### `sources/desktop/qtbase/src/corelib/tools/quniquehandle_types_p.h`
- Purpose: Internal predefined handle trait structs and typedef aliases for common OS/C-runtime handles.
- Important symbols/configuration: `InvalidHandleTraits`, `NullHandleTraits` (Windows), `FileDescriptorHandleTraits`, `FILEHandleTraits`; aliases `QUniqueWin32Handle`, `QUniqueFileDescriptorHandle`, `QUniqueFILEHandle`.
- Dependencies: `qnamespace.h`, `quniquehandle_p.h`, `<cstdio>`.
- Integration role: Centralized ready-to-use specializations for platform resource management.
- Risks: Cross-platform conditional typedef availability can cause portability assumptions in callers.
- Study notes: Trait split between `INVALID_HANDLE_VALUE` and `nullptr` on Windows is intentional and important.


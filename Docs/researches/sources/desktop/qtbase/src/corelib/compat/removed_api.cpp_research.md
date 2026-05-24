# Research: sources/desktop/qtbase/src/corelib/compat/removed_api.cpp

Source group: `group-014137-9cd1bfc30987`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/compat/removed_api.cpp`

- **Purpose:** Central compatibility shim file for QtCore “removed API” symbols. It reintroduces old overloads/signatures and forwards to newer implementations so older source/binary consumers still link/compile when removal windows are enabled.
- **Build gating:** `#define QT_CORE_BUILD_REMOVED_API` plus many `#if QT_CORE_REMOVED_SINCE(x, y)` blocks (`6.1` through `6.12`) determine which legacy symbols are emitted.
- **Feature/platform gating:** Heavy conditional compilation via `QT_CONFIG(...)`, `QT_POINTER_SIZE != 4`, `Q_OS_ANDROID`, `Q_CC_MSVC`, `Q_COMPILER_MANGLES_RETURN_TYPE`, and thread/future/xml/itemmodel/timezone/etc feature flags.
- **Compatibility pattern:** Most functions are thin forwarding adapters to newer overload families:
  - String migration: `QString`/`QLatin1StringView`/`QStringView` -> `QAnyStringView`.
  - Byte migration: `QByteArray` -> `QByteArrayView` via `qToByteArrayViewIgnoringNull`.
  - Time migration: `int`/`milliseconds` -> `std::chrono::nanoseconds` (with overflow handling in `QObject::startTimer` path).
  - Comparison migration: legacy `operator==`, `!=`, `<`, `>` wrappers now call `comparesEqual`, `compareThreeWay`, `is_lt`, `is_gt`.
- **Important symbol clusters:**
  - Meta/object system: `QMetaType`, `QMetaEnum`, `QMetaObject::invokeMethodImpl`, `QObject` child lookup/property/thread helpers.
  - Containers/strings/bytes: `QString`, `QByteArray`, `QByteArrayMatcher`, hash adapters.
  - IO/serialization: `QDataStream`, `QFile`, `QDir`, `QSaveFile`, `QSettings`.
  - Time/timers/threading: `QDateTime`, `QTimer`, `QBasicTimer`, `QReadWriteLock`, `QThreadPool`.
  - Data formats: JSON/CBOR/XML compatibility overloads.
  - URL/UUID/locale: `QUrl`, `QUrlQuery`, `QUuid`, `QLocale`, `QTimeZone`.
- **Notable behavioral-preservation details:**
  - Several wrappers explicitly preserve null-vs-empty semantics (`qTo...IgnoringNull`, comments around `QByteArrayMatcher::indexIn`).
  - Some legacy constructors now route through `QVariant::fromValue(...)` with noted efficiency tradeoff.
  - Android-only JNI legacy helpers and MSVC-only previously-inline functions are preserved for toolchain/platform compatibility.
- **Dependencies:** Pulls in a wide cross-section of QtCore headers (public + some private like `qthreadpool_p.h`, `qobject_p.h`), making this file a compatibility nexus across many modules/features.
- **Integration role:** Acts as the single “removed API backfill” translation unit in `corelib/compat`; avoids scattering compatibility code and reduces merge/link churn by grouping per Qt version block.
- **Risks/maintenance concerns:**
  - High regression surface due to many overload bridges and compile-time permutations.
  - Silent semantic drift risk if forwarded target overload behavior changes.
  - Conditional branches can hide breakage until specific config/platform builds.
  - Potential perf regressions in wrappers that allocate/copy or lose old specialized paths.
- **Study notes:**
  - Read this file version-block by version-block to track API migration chronology.
  - For any legacy symbol, follow its forwarding target to validate semantic equivalence.
  - Pay attention to “inlined API became removed” comments: these often indicate ABI/export history constraints.
  - Use matrix testing across `QT_CONFIG` feature toggles and 32/64-bit/MSVC/Android variants to validate coverage.


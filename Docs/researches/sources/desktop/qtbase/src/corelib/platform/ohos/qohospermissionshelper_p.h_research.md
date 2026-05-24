# Research: sources/desktop/qtbase/src/corelib/platform/ohos/qohospermissionshelper_p.h

Source group: `group-014232-c0dff7b0780a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/platform/ohos/qohosappcontext.cpp`
- **Purpose:** Implements a small OHOS app-context registry keyed by `QOhosAppContext::Type`, storing directory/path-like runtime properties.
- **Important symbols/configuration:**
  - `Q_GLOBAL_STATIC(AppContextType, s_appContext)` creates a process-global `QMap<Type, QString>`.
  - `init(...)` replaces the whole map via move.
  - `getProperty(Type)` returns `value(prop)` (empty `QString` if missing).
  - `getAllProperties()` returns a copy of the map.
- **Dependencies:** `qohosappcontext_p.h`, `QtCore/qglobalstatic.h`, `QMap`, `QString`, `std::move`.
- **Integration role:** Central accessor layer for OHOS-specific filesystem/context paths used by other core/platform components.
- **Risks:**
  - No explicit synchronization; concurrent `init` vs reads may be unsafe unless single-threaded initialization is guaranteed elsewhere.
  - `init` overwrites all entries, so partial updates are not supported.
- **Study notes:** Locate all callers of `init` to verify initialization order and thread model; check whether missing keys are expected or treated as configuration errors.

### `sources/desktop/qtbase/src/corelib/platform/ohos/qohosappcontext_p.h`
- **Purpose:** Declares internal OHOS app-context API and enum of supported context properties.
- **Important symbols/configuration:**
  - `enum class Type` entries: `bundleCodeDir`, `cacheDir`, `filesDir`, `preferencesDir`, `tempDir`, `databaseDir`, `distributedFilesDir`, `resourceDir`.
  - Exported internal functions: `init`, `getProperty`, `getAllProperties`.
  - Private-header warning indicates ABI/API instability.
- **Dependencies:** `QtCore/qmap.h`, `QString`, `Q_CORE_EXPORT`.
- **Integration role:** Defines the contract consumed by OHOS platform internals to exchange app directory/resource context.
- **Risks:**
  - Enum expansion/reordering can impact persistence/serialization if any external mapping exists (not shown here).
  - Internal/private status means downstream code should not rely on long-term stability.
- **Study notes:** Check where each enum key is populated/consumed to understand mandatory vs optional paths.

### `sources/desktop/qtbase/src/corelib/platform/ohos/qohoscommon_p.h`
- **Purpose:** Internal OHOS utility header with reusable templates/macros for function naming, callbacks, mutex-protected state, shared-pointer helpers, and fatal logging.
- **Important symbols/configuration:**
  - `Q_OHOS_NAMED_FUNC(func)` and `QOhosNamedFunc` pair function pointers with stringified names.
  - `qOhosReportFatalErrorAndAbort(...)` logs fatal then `std::abort()`.
  - Type aliases: `QOhosInvokeResult`, `QOhosConsumer`, `QOhosSupplier`.
  - `QOhosNoOpConsumer` and `makeQOhosNoOpConsumer()` helpers.
  - `QOhosMutexProtectedValue<T>` provides `processValue` / `evalWithValue` under `std::mutex`.
  - `QtOhos` helpers:
    - `moveToSharedPtr`
    - `makeSharedPtrWithAttachedExtraData` (aliasing `shared_ptr` to keep extra lifetime-coupled data)
    - `makeWeakPtr`
    - `makeDestroyNotifier` (RAII callback-on-destroy object)
- **Dependencies:** Qt logging/global headers, STL (`functional`, `memory`, `mutex`, `type_traits`, `utility`, `cstdlib`), optional `<stdexcept>` when exceptions enabled.
- **Integration role:** Shared foundational utilities likely used across multiple OHOS bridge components to standardize callback/thread-safety/lifetime behavior.
- **Risks:**
  - `qOhosReportFatalErrorAndAbort` is hard-stop behavior; misuse can terminate app unexpectedly.
  - `QOhosMutexProtectedValue` executes caller-provided functors while lock is held; potential deadlock/re-entrancy risk.
  - `makeSharedPtrWithAttachedExtraData` is subtle aliasing-`shared_ptr` logic; incorrect assumptions can cause lifetime bugs.
- **Study notes:** Track usage sites of `QOhosMutexProtectedValue` and aliasing `shared_ptr` helper to validate lock scope and object lifetime expectations.

### `sources/desktop/qtbase/src/corelib/platform/ohos/qohoslogger.cpp`
- **Purpose:** Implements OHOS logging backend helpers and formatted varargs logging path.
- **Important symbols/configuration:**
  - `QtForOhos()` returns static `QLoggingCategory` named `"[QtForOhos]"`.
  - `qOhosLogMessage(...)` forwards to OHOS `OH_LOG_Print(LOG_APP, logLevel, LOG_DOMAIN, tag, "%{public}s", message)`.
  - `qOhosVPrintf(...)`:
    - Builds fixed 4096-byte buffer.
    - Prefix includes thread ID.
    - Uses `vsnprintf`; on error writes formatting-error message; on truncation appends `...`.
    - Emits with tag `"OHOS plugin"`.
- **Dependencies:** `qohoslogger_p.h`, C stdio/string, `std::array`, Qt thread API, OHOS HiLog API.
- **Integration role:** Low-level bridge from Qt-side diagnostics to OHOS system logging infrastructure with consistent prefixing.
- **Risks:**
  - Fixed buffer may truncate long logs.
  - Formatting errors degrade message quality.
  - Thread ID cast/format assumptions should match platform width expectations.
- **Study notes:** Confirm `LOG_DOMAIN` definition source and policy for public/private log formatting (`%{public}s`).

### `sources/desktop/qtbase/src/corelib/platform/ohos/qohoslogger_p.h`
- **Purpose:** Internal logging interface/macros for OHOS-specific Qt components.
- **Important symbols/configuration:**
  - Exported APIs: `QtForOhos`, `qOhosLogMessage`, `qOhosVPrintf`.
  - Macros `qOhosDebug/Warning/Critical/Fatal` wrap Qt category macros while suppressing GCC warning `-Wgnu-zero-variadic-macro-arguments`.
  - Convenience vararg wrappers: `qOhosPrintfDebug/Info/Warning/Error`.
  - Scoped trace helpers:
    - `QCScopedDebug` logs `begin`/`end` through Qt category logging.
    - `QCScopedDebugJS` logs `begin`/`end` through `qOhosPrintfDebug`.
  - `DUMP(x)` macro prints symbol name/value with thread ID.
- **Dependencies:** Qt debug/logging/thread headers, `<cstdarg>`, OHOS `<hilog/log.h>`.
- **Integration role:** Primary developer-facing internal instrumentation surface for OHOS port code.
- **Risks:**
  - Macros can evaluate arguments in logging context; verify side effects in call sites.
  - Scoped helpers store `StringType` by value; large or non-owning string types may have performance/lifetime implications depending on usage.
- **Study notes:** Inspect call-site patterns for `QCScopedDebugJS` because it passes `message` to `%s`, implying expected C-string-compatible input.

### `sources/desktop/qtbase/src/corelib/platform/ohos/qohospermissionshelper_p.h`
- **Purpose:** Declares abstract internal interface for OHOS runtime permission checks and user-request flows.
- **Important symbols/configuration:**
  - `QOhosPermissionsHelper::PermissionRequestResult` with `permissionGranted` and `dialogShown`.
  - Pure virtual methods:
    - `isPermissionGranted(const QString&)`
    - `requestPermissionsFromUserIfNeeded(..., QOhosConsumer<QList<PermissionRequestResult>>)`
    - `requestPermissionsOnSettingIfNeeded(..., QOhosConsumer<QList<bool>>)`
  - `qt_setQOhosPermissionsHelper(...)` sets global helper implementation.
  - Copy/move disabled for helper base class.
- **Dependencies:** `qglobal_p.h`, `qohoscommon_p.h` (`QOhosConsumer`), Qt containers/object/string types.
- **Integration role:** Injection point for platform-specific permission backend, decoupling call sites from concrete OHOS permission APIs/UI flows.
- **Risks:**
  - Global setter implies shared mutable singleton-style state; initialization order and replacement semantics matter.
  - Asynchronous callbacks depend on `resultConsumerContext`; lifecycle/thread-affinity guarantees are not visible here.
  - Interface naming suggests two distinct flows (“user dialog” vs “settings”), requiring careful caller expectation handling.
- **Study notes:** Find implementation of `qt_setQOhosPermissionsHelper` and concrete helper class to understand ownership, threading, and callback-dispatch rules.


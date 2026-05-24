# Research: sources/desktop/qtbase/tests/auto/other/android/dynamic_feature/storeloader/storeloader.cpp

Source group: `group-016420-f3b1c3b79622`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/other/android/dynamic_feature/storeloader/storeloader.cpp`

**Purpose**
- Implements the C++/JNI bridge for dynamic feature installation from Android store via a Java `StoreLoader` class.
- Creates per-request handlers (`StoreLoaderHandler`) and routes async Java callbacks back to the correct handler using a generated `callId`.

**Important symbols / configuration**
- `Q_DECLARE_JNI_CLASS(StoreLoader, "org/qtproject/example/android_dynamic_feature/StoreLoader")`: binds to Java class path.
- `StoreLoaderImpl` (global singleton via `Q_GLOBAL_STATIC`):
  - Holds Java loader object: `QtJniTypes::StoreLoader loader`.
  - Registers native callbacks once: `registerNatives()`.
  - Tracks live handlers in `QHash<QString, QPointer<StoreLoaderHandler>> m_handlers` protected by `QMutex`.
- Native callbacks exported to Java:
  - `stateChangedNative`, `errorOccurredNative`, `userConfirmationRequestedNative`,
    `downloadProgressChangedNative`, `finishedNative`.
- Request lifecycle:
  - `StoreLoader::loadModule(moduleName)` validates input, registers natives, creates handler, stores by `callId`, calls Java `installModuleFromStore(moduleName, callId)`.
  - `StoreLoaderHandler::cancel()` calls Java `cancelInstall(callId)`.

**Dependencies**
- Qt Core internals/object model: `QObjectPrivate`, `QPointer`, `QMutexLocker`, `QHash`, `QUuid`.
- Qt Android JNI stack: `QJniObject`, `QNativeInterface::QAndroidApplication::context()`, `Q_DECLARE_JNI_NATIVE_METHOD`.
- Java-side contract: expected methods `installModuleFromStore`, `cancelInstall`, and matching native callback signatures.

**Integration role**
- Test-side infrastructure for Android dynamic feature tests in `qtbase/tests/auto/...`.
- Provides async signal API to test code without exposing raw JNI details.
- Correlates concurrent install requests by `callId`, enabling multiple in-flight operations.

**Risks / issues observed**
- `StoreLoaderHandlerPrivate::setState()` and `m_state` exist but are not used by callback path; state is emitted directly in `stateChangedNative`.
- `errorOccured` signal name is misspelled (likely intentional for compatibility now, but easy to misuse).
- Potential handler leak/stale entries:
  - `finishedNative()` emits `finished()` but does not remove handler from `m_handlers`.
  - `removeHandler()` exists but is unused in this file.
- `qPrintable(callId)` is used where `callId` is `jstring` in logs/criticals; relies on conversion helpers and may be fragile/confusing.
- Strong runtime dependency on exact Java class/method names; failures are only caught at runtime (`isValid()`, native registration result).

**Study notes**
- Trace expected ownership cleanup path for handlers outside this file (maybe test code deletes handler and relies on `QPointer` nulling).
- Verify Java side actually sends terminal callback(s) and whether `removeHandler` is expected to be invoked externally.
- Confirm signal spelling is reflected consistently in tests/connect statements.

---

## `sources/desktop/qtbase/tests/auto/other/android/dynamic_feature/storeloader/storeloader.h`

**Purpose**
- Public interface for the store-loader test helper:
  - `StoreLoader::State` enum describing install/load lifecycle.
  - Factory API `StoreLoader::loadModule`.
  - Async result object `StoreLoaderHandler` with signals and `cancel()`.

**Important symbols / configuration**
- `namespace StoreLoader` + `Q_NAMESPACE` and `Q_ENUM_NS(State)`:
  - Exposes enum to Qt meta-object system (useful for signals/debug/introspection).
- `StoreLoader::loadModule(const QString&) -> std::unique_ptr<StoreLoaderHandler>`:
  - Enforces explicit ownership/lifetime by caller.
- `StoreLoaderHandler`:
  - Constructible only through friend factory using `PrivateConstructor` tag.
  - Signals: `stateChanged`, `downloadProgress`, `errorOccured`, `confirmationRequest`, `finished`.

**Dependencies**
- Qt Core meta-object/object headers.
- C++ `<memory>` for `std::unique_ptr`.
- Depends on corresponding `.cpp` JNI-backed implementation for behavior.

**Integration role**
- Clean async API boundary used by tests: call `loadModule`, connect signals, optionally `cancel`.
- Hides JNI and Android-specific details from test logic.

**Risks / issues observed**
- Typo in signal name `errorOccured` (not `errorOccurred`) is part of API surface.
- No explicit API for querying current state/value; state is event-driven only.
- Factory returns `nullptr` on multiple failure paths (empty module name, JNI registration failure, invalid Java object); callers must null-check.

**Study notes**
- When reviewing tests using this header, check robust null handling from `loadModule`.
- Confirm signal/slot connections use exact misspelled signal name to avoid silent wiring errors.


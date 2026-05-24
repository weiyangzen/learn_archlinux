# Research: sources/desktop/qtbase/tests/auto/other/android/dynamic_feature/storeloader/java/src/main/java/org/qtproject/example/android_dynamic_feature/StoreLoaderListenerCallback.java

Source group: `group-016421-4352ff607302`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/other/android/dynamic_feature/storeloader/java/src/main/java/org/qtproject/example/android_dynamic_feature/StoreLoader.java`

- **Purpose:** Orchestrates Play Feature Delivery install/cancel flow for one dynamic module request, then bridges lifecycle/progress/errors back to native Qt code via JNI callbacks.
- **Important symbols/configuration:**
  - `m_splitInstallManager`: Play Core entry point (`SplitInstallManagerFactory.create`).
  - `m_listeners` keyed by `callId`: tracks per-request `StoreLoaderListener`.
  - `m_moduleName`: module currently targeted for post-install native library load.
  - Native methods: `stateChangedNative`, `errorOccurredNative`, `userConfirmationRequestedNative`, `downloadProgressChangedNative`, `finishedNative`.
  - State transitions delegated through `StoreLoaderListenerCallback` constants.
- **Dependencies:**
  - Android Play Core SplitInstall APIs (`SplitCompat`, `SplitInstallManager`, `SplitInstallRequest`, `SplitInstallException`).
  - Android runtime (`Context`, `Build.SUPPORTED_ABIS`, logging).
  - JNI/native Qt side expected to consume callback events.
- **Integration role:** This is the Java-side bridge between Play Store dynamic feature installation and Qt native test/runtime logic; `callId` is the correlation key across async Java and native callbacks.
- **Risks / edge cases:**
  - `m_moduleName` is shared mutable state across calls; concurrent installs can load wrong library name.
  - `m_splitInstallManager` null is logged but still dereferenced later (`startInstall`, register/unregister) -> possible NPE.
  - `System.loadLibrary` failures are usually `UnsatisfiedLinkError` (`Error`), but code catches `Exception`; load failures may escape intended error path.
  - `HashMap` is unsynchronized; async callback thread interactions may race.
  - Several imports appear unused (`FakeSplitInstallManagerFactory`, `SplitInstallHelper`, `Arrays`, `File`), suggesting test scaffolding leftovers.
- **Study notes:** Main flow is `installModuleFromStore` -> Play Core status callbacks (`StoreLoaderListener`) -> `onLoadLibrary` after `INSTALLED` -> native state/error/progress events -> `finished()` unregisters listener.

## FILE: `sources/desktop/qtbase/tests/auto/other/android/dynamic_feature/storeloader/java/src/main/java/org/qtproject/example/android_dynamic_feature/StoreLoaderListener.java`

- **Purpose:** Per-request Play Core session listener translating `SplitInstallSessionState` updates into `StoreLoaderListenerCallback` events.
- **Important symbols/configuration:**
  - `m_installSessionId` gate: ignores states not matching this request’s session.
  - `m_currentStatus`: suppresses duplicate `DOWNLOADING` state notifications while still sending progress bytes.
  - `m_postponeCancel`: marks cancellation intent before session id exists.
  - `onStateUpdate(...)` switch maps Play statuses to internal callback states and actions (`INSTALLED` triggers `onLoadLibrary`).
- **Dependencies:**
  - `SplitInstallStateUpdatedListener`, `SplitInstallSessionState`, `SplitInstallSessionStatus`.
  - Callback contract in `StoreLoaderListenerCallback`.
- **Integration role:** Acts as the async adapter from Play Core’s session model to the store-loader state machine used by `StoreLoader` and upstream native code.
- **Risks / edge cases:**
  - If status arrives before `setSessionId`, events are dropped (session id mismatch with default `-1`).
  - No explicit `default` handling in status switch; unknown/new statuses are ignored.
  - Error/user-confirmation messages are placeholders (`""`), reducing diagnosability on native side.
- **Study notes:** Cancellation path is split: pre-session cancellation uses `postponeCancel`, later honored in `StoreLoader` success listener by immediate `cancelInstall(sessionId)`.

## FILE: `sources/desktop/qtbase/tests/auto/other/android/dynamic_feature/storeloader/java/src/main/java/org/qtproject/example/android_dynamic_feature/StoreLoaderListenerCallback.java`

- **Purpose:** Defines shared callback interface and numeric state constants for Java store-loader components.
- **Important symbols/configuration:**
  - State constants `UNKNOWN(0)` through `ERROR(12)` encode lifecycle phases (`PENDING`, `DOWNLOADING`, `INSTALLED`, `LOADING`, `LOADED`, etc.).
  - Methods: `onStateChanged`, `onErrorOccurred`, `onUserConfirmationRequested`, `onDownloadProgressChanged`, `onLoadLibrary`.
- **Dependencies:** Used by both `StoreLoader` and `StoreLoaderListener`; implicitly coupled to native/Qt side state enum interpretation.
- **Integration role:** Contract boundary for internal Java event dispatch and JNI-facing state semantics.
- **Risks / edge cases:**
  - Numeric values must stay aligned with native counterpart; drift would silently corrupt state interpretation.
  - `UNKNOWN` marked unused in Java but noted as used in native side, signaling cross-language coupling sensitivity.
- **Study notes:** This interface is effectively the state-machine ABI for the Java module; treat constant ordering/values as compatibility-critical.


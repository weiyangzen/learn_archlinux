# Research: sources/desktop/qtbase/src/corelib/platform/android/qandroidmodelindexproxy_p.h

Source group: `group-014229-f17b26d6b0eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/platform/android/qandroidextras.cpp`
- **Purpose:** Core Android bridge layer for QtCore private APIs: Parcel/Binder/Intent/Service wrappers, activity result routing, service binding, JNI native callbacks, and optional runtime-permission flow.
- **Important symbols/configuration:**
  - `QAndroidParcelPrivate`, `QAndroidParcel`: wraps `android.os.Parcel` for bytes, `QVariant` (via `QDataStream`), binders, FDs.
  - `QAndroidBinderPrivate`, `QAndroidBinder`: wraps `IBinder`/`Binder`, `transact()`, and C++ `onTransact()` callback path.
  - `QAndroidServiceConnection`, `QAndroidService`, `QAndroidServicePrivate`: service bind lifecycle and binder ownership tracking.
  - `QAndroidActivityResultReceiverPrivate`: maps local request codes to globally unique request codes (`uniqueActivityRequestCode()`).
  - `QAndroidActivityCallbackResultReceiver`: singleton callback-based activity-result helper.
  - `QtAndroidPrivate::registerExtrasNatives()`: registers JNI methods `onTransact`, `onServiceConnected`, `onServiceDisconnected`.
  - `#if QT_CONFIG(permissions)`: async permission request/check flow using `QPromise/QFuture`, request-code map, JNI callback `sendRequestPermissionsResult`.
- **Dependencies:** `QJniObject/QJniEnvironment`, Qt Android private hooks (`ActivityResultListener`, `OnBindListener`, `QtNative`), `QDataStream`, `QMutex/QBasicMutex`, `QPromise/QFuture`, Android Java classes (`Intent`, `Parcel`, `IBinder`, etc.).
- **Integration role:** Central C++ side of Qt↔Android IPC/control-plane; consumed by private header APIs and JNI companion Java classes under `org.qtproject.qt.android`.
- **Risks/edge cases:**
  - Threading complexity: Binder/service callbacks explicitly run on Binder threads, not object-creation thread.
  - Lifetime coupling via raw `jlong` native pointers (`reinterpret_cast`); stale IDs are guarded by zero checks but still sensitive.
  - Permission request bookkeeping relies on correct request-code callback pairing; missing callback logs warning.
  - Potential typo in method naming (`acuqireServiceSetup`) suggests historical API quirk/technical debt.
- **Study notes:** Trace end-to-end flows by scenario: `startActivity*` request-code mapping, `transact()` native callback dispatch, and permission request lifecycle (`requestPermissionsInternal` -> Java request -> JNI result).

---

### `sources/desktop/qtbase/src/corelib/platform/android/qandroidextras_p.h`
- **Purpose:** Private declarations for Android extras implemented in `qandroidextras.cpp`.
- **Important symbols/configuration:**
  - Public-facing private wrappers: `QAndroidBinder`, `QAndroidParcel`, `QAndroidIntent`, `QAndroidServiceConnection`, `QAndroidService`, `QAndroidActivityResultReceiver`.
  - `QtAndroidPrivate` helpers: `startActivity`, `startIntentSender`, `bindService`, `BindFlag/BindFlags`.
  - Optional permissions API (`PermissionResult`, `requestPermission(s)`, `checkPermission`) behind `QT_CONFIG(permissions)` and `QT_REQUIRE_CONFIG(future)`.
- **Dependencies:** JNI types/helpers, `QCoreApplication`, `QFuture` (conditional), functionals, smart pointers.
- **Integration role:** API contract between QtCore internals and Android-specific implementation; also defines which methods Java/JNI paths can call.
- **Risks/edge cases:**
  - Marked non-stable private API (`_p.h` warning): downstream internal users must tolerate churn.
  - Mixed ownership models (`QSharedPointer`, `unique_ptr`, singleton raw pointer) increase lifecycle audit surface.
- **Study notes:** Use this file as capability map; pair each class/function with its JNI registration/implementation in `.cpp`.

---

### `sources/desktop/qtbase/src/corelib/platform/android/qandroiditemmodelproxy.cpp`
- **Purpose:** Implements bidirectional bridge between Java-side Qt model wrappers and C++ `QAbstractItemModel`.
- **Important symbols/configuration:**
  - `QAndroidItemModelProxy` overrides model virtuals and forwards to Java `jInstance` (`rowCount`, `data`, `setData`, etc.).
  - Static `s_mutexes` map keyed by native model pointer gives per-model `QRecursiveMutex` locking.
  - `createNativeProxy()` creates C++ proxy for Java model, sets Java native reference, connects signals (`destroyed`, `dataChanged`) back to Java handlers.
  - Large JNI surface (`jni_*`) for model operations and begin/end model-change notifications.
  - `registerAbstractNatives()` and `registerProxyNatives()` split registrations for two Java classes.
- **Dependencies:** `QAndroidModelIndexProxy`, `QAndroidTypeConverter`, JNI typed wrappers (`QtJniTypes`), `QAbstractItemModel` lifecycle/signals.
- **Integration role:** Core interoperability layer allowing Java and Qt model/view worlds to operate on shared model semantics.
- **Risks/edge cases:**
  - Static global mutex map mutation without explicit global lock; relies on access patterns and per-model locking, worth careful concurrency review.
  - Raw-pointer native references in Java can become invalid if lifetime contracts are broken.
  - Signal callbacks call into JNI; thread affinity is adjusted to Qt main thread, but cross-thread signal paths still need care.
- **Study notes:** Validate lock ordering and reentrancy around JNI callbacks (`invokeNativeImpl` paths) before modifying model synchronization behavior.

---

### `sources/desktop/qtbase/src/corelib/platform/android/qandroiditemmodelproxy_p.h`
- **Purpose:** Private declaration of `QAndroidItemModelProxy` and JNI method signatures/templates.
- **Important symbols/configuration:**
  - Template dispatch helpers:
    - `invokeNativeProxyMethod()` for proxy-only paths.
    - `invokeNativeMethod()` for generic native model method calls.
    - `invokeNativeImpl()` chooses proxy-default vs base-model implementation dynamically.
  - `getMutexLocker()` lazily creates per-model recursive mutex and hooks `destroyed` to erase map entry.
  - JNI declarations for all model operations and change-notification hooks.
- **Dependencies:** `QAndroidModelIndexProxy`, JNI typed classes from `qandroidtypes_p.h`, Qt model/thread/mutex APIs.
- **Integration role:** Defines bridge mechanics and synchronization strategy used by `.cpp` JNI glue.
- **Risks/edge cases:**
  - `s_mutexes` is a shared static container; concurrent insertion/erase across threads may be delicate.
  - Destroyed-hook erases by casted pointer; assumes stable destroyed ordering and no duplicate erase paths.
- **Study notes:** This header is the best place to reason about call routing policy (proxy default vs true native method) and locking model.

---

### `sources/desktop/qtbase/src/corelib/platform/android/qandroidmodelindexproxy.cpp`
- **Purpose:** Converts between Java `QtModelIndex` objects and C++ `QModelIndex`.
- **Important symbols/configuration:**
  - `qInstance(JQtModelIndex)`: reconstructs `QModelIndex` from Java private data (`row`, `column`, `internalId/parent`, `modelReference`).
  - `jInstance(QModelIndex)`: serializes C++ index to Java representation; format differs for proxy vs non-proxy models.
  - JNI methods: `data`, `internalId`, `isValid`, `parent`.
  - `registerNatives()` binds methods to `QtModelIndex` Java class.
- **Dependencies:** `QAndroidItemModelProxy`, `QAndroidTypeConverter`, `QJniArray<jlong>`, JNI typed model-index class.
- **Integration role:** Fundamental index marshalling used by item-model proxy calls on both Java->Qt and Qt->Java directions.
- **Risks/edge cases:**
  - Hard assumption that Java `m_privateData` length is 4 (`Q_ASSERT` only in debug).
  - Pointer-based `modelReference` reconstruction is fragile if Java keeps stale indices after model destruction.
  - Non-proxy reconstruction may return invalid index when parent chain is absent.
- **Study notes:** Keep Java/C++ index serialization formats strictly in sync; mismatches here break most model bridging behavior.

---

### `sources/desktop/qtbase/src/corelib/platform/android/qandroidmodelindexproxy_p.h`
- **Purpose:** Private interface for model-index proxy conversion and JNI bindings.
- **Important symbols/configuration:** Static conversion functions `jInstance()/qInstance()`, JNI entry points, and `registerNatives()`.
- **Dependencies:** `qandroidtypes_p.h`, Qt model/JNI headers, forward-declared `QAndroidItemModelProxy`.
- **Integration role:** Thin contract layer consumed by item-model proxy implementation and Java bindings.
- **Risks/edge cases:** Minimal logic here; primary risk is API drift with Java-side `QtModelIndex` layout and native method signatures.
- **Study notes:** Treat as declaration map; behavior details are in `.cpp`.

---

### `sources/desktop/qtbase/src/corelib/platform/android/qandroidnativeinterface.cpp`
- **Purpose:** Implements `QNativeInterface::QAndroidApplication` methods and Android-main-thread runnable scheduling.
- **Important symbols/configuration:**
  - Interface methods: `context()`, `isActivityContext()`, `sdkVersion()`, `hideSplashScreen()`.
  - `runOnAndroidMainThread()` (when `QT_CONFIG(future)` and QObject enabled): queues C++ runnables, returns `QFuture<QVariant>`, optional timeout/cancel flow.
  - Global queue `g_pendingRunnables` + mutex; JNI callback `runPendingCppRunnables` drains queue on Android UI thread.
  - `registerNativeInterfaceNatives()` registers `runPendingCppRunnables`.
- **Dependencies:** Qt Android private helpers, futures/promises/watchers/threadpool/event loop, JNI static call into `QtNative`.
- **Integration role:** Official QtCore native-interface entry point for Android app context and main-thread execution interop.
- **Risks/edge cases:**
  - Timeout cancels waiting side but does not preempt a runnable already executing on UI thread.
  - Runnable queue is global; long tasks can starve UI responsiveness.
- **Study notes:** For deadlock/perf investigations, focus on promise lifecycle and threadpool timeout watcher logic.

---

### `sources/desktop/qtbase/src/corelib/platform/android/qandroidtypeconverter_p.h`
- **Purpose:** Inline private converters between Java objects and `QVariant`, including model-proxy wrapping.
- **Important symbols/configuration:**
  - `toQVariant(QJniObject)`: handles boxed primitives/`String`; detects `JQtAbstractItemModel` and returns native proxy model pointer variant.
  - `toJavaObject(QVariant, JNIEnv*)`: maps Qt primitive/meta-types to boxed Java objects or Java-side model proxy object.
- **Dependencies:** JNI typed classes from `qandroidtypes_p.h`, `QAndroidItemModelProxy`, QVariant meta-type APIs.
- **Integration role:** Shared conversion utility used by model-index and item-model proxy bridge methods.
- **Risks/edge cases:**
  - Type coverage is intentionally narrow; unsupported types silently map to empty/`nullptr`.
  - Uses `QMetaType::Type::VoidStar` -> Java `Void`, which may be semantically surprising for callers.
- **Study notes:** Any new role/value types crossing JNI likely require extending this converter first.

---

### `sources/desktop/qtbase/src/corelib/platform/android/qandroidtypes_p.h`
- **Purpose:** Central declaration of JNI typed wrappers used by Android bridge code.
- **Important symbols/configuration:**
  - Standard Java boxed/utility classes (`Integer`, `Long`, `Double`, `Boolean`, `String`, `HashMap`, `Set`, etc.) gated by `#ifndef QT_DECLARE_JNI_CLASS_STANDARD_TYPES`.
  - Qt Android bridge classes: `JQtAbstractItemModel`, `JQtAndroidItemModelProxy`, `JQtModelIndex`.
- **Dependencies:** `qjniobject/qjnienvironment/qjnitypes`.
- **Integration role:** Type dictionary enabling compile-time JNI signatures and typed `callMethod` usage across these files.
- **Risks/edge cases:** Class-name/signature drift with Java package names breaks method resolution at runtime.
- **Study notes:** Use as authoritative class-name source when auditing JNI calls or adding new typed wrappers.


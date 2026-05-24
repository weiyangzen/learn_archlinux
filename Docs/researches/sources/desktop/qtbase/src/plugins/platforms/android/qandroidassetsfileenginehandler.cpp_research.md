# Research: sources/desktop/qtbase/src/plugins/platforms/android/qandroidassetsfileenginehandler.cpp

Source group: `group-014551-50ae3f061f32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/CMakeLists.txt`
- **Purpose:** Defines the `QAndroidIntegrationPlugin` (`qtforandroid`) platform plugin build for Qt QPA on Android.
- **Important symbols/config:** `qt_internal_add_plugin(... PLUGIN_TYPE platforms DEFAULT_IF "android" IN_LIST QT_QPA_PLATFORMS)`, optional feature blocks for `QT_FEATURE_egl`, `QT_FEATURE_vulkan`, `QT_FEATURE_accessibility`, `QT_FEATURE_clipboard`, `QT_FEATURE_android_style_assets`.
- **Dependencies:** Core/Gui public+private Qt libs, Android NDK libs (`android`, `jnigraphics`), optional `EGL::EGL`.
- **Integration role:** Central composition point wiring all Android platform sources into one loadable QPA backend.
- **Risks:** Large `NO_UNITY_BUILD_SOURCES` list documents JNI macro/class symbol conflicts; build fragility if unity/feature toggles are changed without validating JNI symbol isolation.
- **Study notes:** This file is the quickest map of capabilities and compile-time feature gates.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/android.json`
- **Purpose:** Plugin metadata key registration.
- **Important symbols/config:** `"Keys": ["android"]`.
- **Integration role:** Enables factory lookup via platform key `android` in QPA plugin loading.
- **Risks:** Wrong key breaks plugin discovery entirely.
- **Study notes:** Tiny but critical linkage between runtime `-platform android` and plugin instantiation.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidbackendregister.cpp`
- **Purpose:** JNI native bridge that lets Java register/unregister backend interface objects for C++ use.
- **Important symbols/config:** `AndroidBackendRegister::registerNatives`, native handlers `isNull`, `registerBackend`, `unregisterBackend`, logging category `qt.qpa.androidbackendregister`.
- **Dependencies:** `QtAndroid::backendRegister()`, `QJniObject`, `QMutexLocker`, JNI class `org/qtproject/qt/android/BackendRegister`.
- **Integration role:** Runtime decoupling layer: C++ calls Java interfaces indirectly via name-indexed registry.
- **Risks:** If backend register pointer is null during lifecycle transitions, functionality silently degrades to warnings.
- **Study notes:** Interface names are normalized from Java dotted names to slash paths.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidbackendregister.h`
- **Purpose:** Type-safe registry API for Java interface implementations (`QJniObject`) used by Android plugin subsystems.
- **Important symbols/config:** `getInterface<T>()`, `callInterface<Interface, Ret>()`, `ValidInterfaceType`, `m_register` map, JNI native declarations for register/unregister.
- **Dependencies:** `QtJniTypes`, `QJniObject`, `QMap`, `QMutex`, logging.
- **Integration role:** Shared service used by input/menu/accessibility/etc. to invoke backend Java APIs without hard binding to one concrete Java class.
- **Risks:** String-keyed registry can hide interface mismatch until runtime; missing registration returns default values and warning only.
- **Study notes:** Header comments contain intended usage contract and lifecycle expectations.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidcontentfileengine.cpp`
- **Purpose:** Implements `content://` file engine support (open/read/write/list/create/remove/rename/move) via Android SAF/`DocumentsContract`.
- **Important symbols/config:** `AndroidContentFileEngine`, `DocumentFile`, internal `Cursor`, `DocumentsContract` helpers, `contentResolverInstance()`, iterator support.
- **Dependencies:** Qt file engine APIs (`QFSFileEngine`, `QAbstractFileEngineIterator`), JNI (`QJniObject`, `QJniEnvironment`), Android `ContentResolver`/`DocumentsContract`.
- **Integration role:** Makes Android content URIs behave like Qt file paths for higher-level APIs (`QFile`, directory listing).
- **Risks:** Complex URI parsing and permission-driven behavior; many runtime-failure branches. Potential bounds bug pattern in iterator checks (`m_index > m_files.size()` instead of `>=`) and high query overhead from repeated metadata calls.
- **Study notes:** Core logic is split between transport (`ParcelFileDescriptor`) and metadata/navigation (`DocumentFile` + `Cursor`).

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidcontentfileengine.h`
- **Purpose:** Public/internal declarations for content URI file engine, handler, iterator, and `DocumentFile` abstraction.
- **Important symbols/config:** `AndroidContentFileEngine`, `AndroidContentFileEngineHandler`, `AndroidContentFileEngineIterator`, `DocumentFile` API surface.
- **Dependencies:** Qt abstract file engine interfaces, JNI object wrappers.
- **Integration role:** Contract layer used by `androidjnimain.cpp` handler registration and by Qt FS APIs.
- **Risks:** `DocumentFile` mutability/state (parent/uri/displayName) means callers must treat objects as live metadata wrappers, not immutable snapshots.
- **Study notes:** Read with `.cpp` to understand SAF URI normalization behavior.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidjniaccessibility.cpp`
- **Purpose:** JNI bridge between Android accessibility services and Qt accessibility tree/actions.
- **Important symbols/config:** `QtAndroidAccessibility` namespace, native methods table for node querying/actions, `runInObjectContext` with deadlock protection, role-to-Android-class mapping.
- **Dependencies:** Qt accessibility APIs (`QAccessible*`, bridge utils), `QAndroidPlatformWindow`, JNI env/object helpers, Android SDK version checks.
- **Integration role:** Exposes Qt UI semantics to Android `AccessibilityNodeInfo` and forwards Android actions back into Qt.
- **Risks:** Cross-thread blocking calls can deadlock/starve; correctness depends on availability of `m_accessibilityContext` and window surfaces. Large role mapping requires maintenance as Android/Qt roles evolve.
- **Study notes:** Good file for understanding main-thread marshalling and accessibility action translation policy.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidjniaccessibility.h`
- **Purpose:** Declares accessibility JNI registration and event notification APIs.
- **Important symbols/config:** `registerNatives`, `createAccessibilityContextObject`, various `notify*` functions, `isActive`.
- **Dependencies:** JNI + Qt forward declarations.
- **Integration role:** Entry points used by platform integration and accessibility bridge setup.
- **Risks:** Header guard comment typo at end (`ANDROIDJNIINPUT_H`) is harmless but confusing.
- **Study notes:** Minimal API surface; behavior is fully in `.cpp`.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidjniinput.cpp`
- **Purpose:** JNI input pipeline translating Android touch/mouse/tablet/key/IME events to Qt window system events.
- **Important symbols/config:** Native methods table (`touch*`, `mouse*`, `key*`, keyboard geometry/visibility), keycode/modifier mapping, `m_touchPoints`, software keyboard helpers via backend register.
- **Dependencies:** `QWindowSystemInterface`, `QAndroidInputContext`, `QAndroidPlatformIntegration`, backend register (`QtInputInterface`), JNI.
- **Integration role:** Primary user input ingress for Qt Android windows.
- **Risks:** Large static keycode map can lag new Android keycodes; stateful globals (`m_lastSeenButtons`, accept flags, grabber) are sensitive to ordering/race conditions. Behavior toggled by env var for right-click emulation.
- **Study notes:** Back/menu key path is synchronous and tied to Android lifecycle actions (backgrounding/open options menu).

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidjniinput.h`
- **Purpose:** Declares JNI input and software keyboard helper API.
- **Important symbols/config:** `showSoftwareKeyboard`, selection/handle APIs, `registerNatives`.
- **Dependencies:** Qt core types and logging category declaration.
- **Integration role:** Shared declaration for plugin components that drive IME/selection UI.
- **Risks:** Parameter naming in declaration vs definition differs (`top,left` vs `left,top`), easy to misread when extending.
- **Study notes:** Treat function order/signatures as ABI contract with callers in C++.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidjnimain.cpp`
- **Purpose:** Core Android plugin bootstrap/lifecycle/JNI registration hub.
- **Important symbols/config:** `JNI_OnLoad`, `initJavaReferences`, `registerNatives`, app start/terminate (`startQtNativeApplication`, `terminateQtNativeApplication`), semaphores, global refs, platform integration pointer.
- **Dependencies:** JNI, Android NDK (`AAssetManager`, `AndroidBitmap`), many plugin modules (input/menu/accessibility/dialog/window embedding/file engines), Qt app/event system.
- **Integration role:** Owns initialization order, Java class/method binding, native method registration, Qt runtime startup/shutdown, and lifecycle state propagation.
- **Risks:** High lifecycle complexity; resource leaks or deadlocks possible if init/terminate sequencing breaks. Global mutable pointers require strict ownership discipline.
- **Study notes:** This is the orchestration file; read first when diagnosing startup, JNI registration, or teardown issues.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidjnimain.h`
- **Purpose:** Declares shared Android platform utility APIs exposed via `QtAndroid` namespace.
- **Important symbols/config:** platform mutex/integration access, bitmap creation helpers, backend register access, accessibility notification functions, app identity helpers.
- **Dependencies:** Android/JNI headers, Qt types, backend register header.
- **Integration role:** Central cross-module interface for Android platform plugin internals.
- **Risks:** Broad surface area couples many modules to `QtAndroid`; lifecycle misuse of returned pointers can crash.
- **Study notes:** Useful index for “what services does Android platform core provide to peers”.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidjnimenu.cpp`
- **Purpose:** JNI menu bridge for Android options/context menus backed by Qt platform menu abstractions.
- **Important symbols/config:** visible/pending context menu state, menu bar tracking, JNI callbacks (`onPrepareOptionsMenu`, `onContextItemSelected`, etc.), Java method IDs for menu item mutation.
- **Dependencies:** `QAndroidPlatformMenu*` classes, backend register (`QtMenuInterface`), JNI, mutexes.
- **Integration role:** Converts Qt menu structures/actions into Android menu UI and routes user selections back to Qt items.
- **Risks:** Shared mutable global state (`visibleMenu`, `visibleMenuBar`) and recursive mutex usage can produce ordering bugs if lifecycle events interleave unexpectedly.
- **Study notes:** `removeAmpersandEscapes` and icon conversion show Qt->Android presentation adaptation details.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidjnimenu.h`
- **Purpose:** Declares menu control APIs and JNI registration entry point.
- **Important symbols/config:** show/hide/sync context menu, active window/menu bar switching, register natives.
- **Dependencies:** Forward declarations for platform menu classes and JNI env.
- **Integration role:** Interface used by menu bar/menu implementations to trigger Android-side UI.
- **Risks:** Behavior correctness depends on synchronized caller usage around active top-level windows.
- **Study notes:** Keep alongside `.cpp` for state machine understanding.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidwindowembedding.cpp`
- **Purpose:** JNI bridge for embedding/managing Qt windows inside Android `View` roots.
- **Important symbols/config:** `createRootWindow`, `deleteWindow`, `setWindowVisible`, `resizeWindow`, native registration on `QtView`.
- **Dependencies:** `QWindow`, `QMetaObject::invokeMethod`, JNI Qt types.
- **Integration role:** Supports “Qt inside native Android UI” embedding use cases.
- **Risks:** Raw `jlong` window pointer transfer is lifecycle-sensitive; incorrect Java/C++ ownership can cause use-after-free.
- **Study notes:** All window operations are marshaled to Qt thread to avoid thread-affinity violations.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/androidwindowembedding.h`
- **Purpose:** Declares window embedding JNI interface and native method signatures.
- **Important symbols/config:** `Q_DECLARE_JNI_NATIVE_METHOD_IN_CURRENT_SCOPE` for each exported function.
- **Dependencies:** JNI environment/types and Android `View` type declaration.
- **Integration role:** Header contract between registration and implementation for embedding bridge.
- **Risks:** Private-header warning applies; not stable API for external consumers.
- **Study notes:** Compact declaration-only companion to embedding implementation.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/extract-dummy.cpp`
- **Purpose:** Stub implementation for style extraction JNI symbol when `QT_FEATURE_android_style_assets` is disabled.
- **Important symbols/config:** `Java_org_qtproject_qt_android_ExtractStyle_extractNativeChunkInfo20` returns `0`.
- **Dependencies:** `extract.h`, JNI.
- **Integration role:** Ensures linker/JNI symbol presence regardless of feature toggle.
- **Risks:** Callers must handle null return path; otherwise runtime failures.
- **Study notes:** Pure feature-gated fallback.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/extract.cpp`
- **Purpose:** Real JNI implementation parsing Android 9-patch chunk metadata into int arrays for Java.
- **Important symbols/config:** `Res_png_9patch`/`Res_png_9patch20` deserialize logic, JNI export `extractNativeChunkInfo20`.
- **Dependencies:** Android logging, JNI, `extract.h`, memory ops.
- **Integration role:** Supports Android style/resource extraction path when style assets feature is enabled.
- **Risks:** Manual pointer arithmetic, architecture assumptions (`sizeof(void*) == 4` in one path), and raw allocations make this parser security-sensitive.
- **Study notes:** Mix of legacy AOSP-derived code and Qt wrapper logic; validate with fuzz/robust input handling if modified.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/main.cpp`
- **Purpose:** QPA plugin entry implementation creating `QAndroidPlatformIntegration`.
- **Important symbols/config:** `QAndroidIntegrationPlugin` with `Q_PLUGIN_METADATA(... FILE "android.json")`, `create()` checks system key.
- **Dependencies:** Qt platform integration plugin API and Android integration class.
- **Integration role:** Runtime plugin factory endpoint loaded by Qt.
- **Risks:** If key comparison logic or metadata key drifts, plugin won’t load.
- **Study notes:** Minimal but decisive runtime entry point.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/qandroidapkfileengine.cpp`
- **Purpose:** Read-only file engine for accessing files inside the app APK.
- **Important symbols/config:** global cached APK file index (`apkFileInfos` + `QReadWriteLock`), `QtApkFileEngine` Java bridge, memory-map extension support.
- **Dependencies:** JNI (`QJniObject`, arrays, direct buffers), `QtAndroidPrivate::resolveApkPath`, Qt abstract file engine APIs.
- **Integration role:** Lets Qt file APIs transparently access APK-contained resources as files/directories.
- **Risks:** Cache invalidation assumptions (APK content static), pointer-based mapped buffer lifetime tied to Java object validity, directory iteration is prefix-based and may include deep descendants unexpectedly.
- **Study notes:** Distinct from `assets:` engine; this targets APK path resolution flows.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/qandroidapkfileengine.h`
- **Purpose:** Declarations for APK file engine, iterator, and handler.
- **Important symbols/config:** `FileInfo` struct, `map`/extension hooks, static `apkPath()` and `relativePath()`.
- **Dependencies:** Qt abstract file engine + JNI types.
- **Integration role:** API contract consumed by handler registration in plugin bootstrap.
- **Risks:** `FileInfo *m_fileInfo` points into global list storage; safe only while global cache remains stable.
- **Study notes:** Clean high-level view of supported operations (read + map, no write).

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/qandroidassetsfileenginehandler.cpp`
- **Purpose:** Implements `assets:` virtual file engine backed by Android `AAssetManager`.
- **Important symbols/config:** path normalization helpers, `FolderIterator` and `AssetItem` caches, `AndroidAbstractFileEngine` with read-only operations and directory iteration.
- **Dependencies:** `AAssetManager`, JNI static call to list asset contents, Qt file engine APIs, global caches with mutexes.
- **Integration role:** Enables `assets:/...` paths to act as regular Qt file/directory inputs.
- **Risks:** Cache size/env tuning (`QT_ANDROID_MAX_*_CACHE_SIZE`) can impact memory; asset directory semantics are Android-specific (empty dirs not packaged), causing possible behavior surprises.
- **Study notes:** Two-level caching (folder listing + file info) is key to performance.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/qandroidassetsfileenginehandler.h`
- **Purpose:** Declares assets file engine handler.
- **Important symbols/config:** `AndroidAssetsFileEngineHandler::create`.
- **Dependencies:** Qt abstract file engine handler, Android asset manager type.
- **Integration role:** Registered during plugin init so `assets:` prefixes route to custom engine.
- **Risks:** Handler relies on valid `AAssetManager*` from bootstrap; misuse before init would fail.
- **Study notes:** Simple adapter header; behavior is in `.cpp`.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/qandroideventdispatcher.cpp`
- **Purpose:** Android-specific event dispatcher wrapper that can pause/resume dispatchers during app suspension.
- **Important symbols/config:** `QAndroidEventDispatcher::start/stop/goingToStop/processEvents`, stopper singleton managing all dispatchers.
- **Dependencies:** `QUnixEventDispatcherQPA`, `QtAndroid::blockEventLoopsWhenSuspended`, deadlock protector.
- **Integration role:** Coordinates event-loop throttling with Android lifecycle transitions to avoid unwanted timers/socket activity while suspended.
- **Risks:** Start/stop synchronization errors logged; incorrect sequencing can deadlock or stall event delivery.
- **Study notes:** Important for lifecycle-related hangs and background/suspend behavior.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/android/qandroideventdispatcher.h`
- **Purpose:** Declarations for Android event dispatcher and global stopper.
- **Important symbols/config:** atomic stop state, semaphore, `QAndroidEventDispatcherStopper` API.
- **Dependencies:** Qt mutex/semaphore/event dispatcher types.
- **Integration role:** Shared control surface used by lifecycle handling in `androidjnimain.cpp`.
- **Risks:** Stopper stores raw dispatcher pointers; ownership/lifetime discipline is required.
- **Study notes:** Read with `.cpp` to understand state transitions (`Running`, `StopRequest`, `Stopping`).


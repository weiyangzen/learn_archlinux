# Research: sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtEmbeddedViewInterfaceFactory.java

Source group: `group-014093-4680bf3d878f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/BackendRegister.java`
- **Purpose:** Tiny JNI bridge for registering/unregistering Java backend interfaces into native Qt.
- **Important symbols/config:** `isNull()`, `registerBackend(Class<?>, Object)`, `unregisterBackend(Class<?>)`.
- **Dependencies:** Native implementation on Qt side; no Android framework dependencies.
- **Integration role:** Used by delegates (activity/embedded) to expose `QtWindowInterface`, `QtMenuInterface`, input/accessibility backends to C++.
- **Risks/study notes:** Fully native-controlled; Java side has no validation or lifecycle guards beyond callers checking `isNull()`.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/BackgroundActionsTracker.java`
- **Purpose:** Queue/background-action buffer until execution is safe.
- **Important symbols/config:** `m_maxActions` (`-1` unlimited, `0` disabled), `enqueue`, `processActions`, `m_actionsCount`.
- **Dependencies:** `ConcurrentLinkedQueue`, `AtomicInteger`, `QtNative.runAction`.
- **Integration role:** Back-pressure and deferred dispatch helper around Qt UI-thread action execution.
- **Risks/study notes:** Queue size/count can drift under concurrency (separate queue and counter ops); dropped oldest behavior when bounded.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/CursorHandle.java`
- **Purpose:** Android cursor/selection drag handles for `QtEditText`.
- **Important symbols/config:** `CursorView` touch tracking, `CursorHandle.Id*`, `updatePosition`, `onPreDraw` reposition, RTL-aware handle offsets.
- **Dependencies:** `PopupWindow`, `ImageView`, `ViewTreeObserver`, `QtInputDelegate.handleLocationChanged`.
- **Integration role:** Maps Android touch drags to Qt text cursor/selection updates.
- **Risks/study notes:** Complex coordinate transforms (split-screen/window offsets) are fragile; tolerance initialization (`Math.min(1, ...)`) looks suspiciously strict.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/EditContextView.java`
- **Purpose:** Inline cut/copy/paste/select-all button strip for text editing.
- **Important symbols/config:** Bitmask flags `CUT_BUTTON`...`SELECT_ALL_BUTTON`, `updateButtons`, `getCalculatedSize`.
- **Dependencies:** `LinearLayout`, `TextView`, Android string IDs (`android.R.string.cut`, etc.).
- **Integration role:** UI component used by `EditPopupMenu`.
- **Risks/study notes:** Button map keyed by Android string resource IDs; visibility logic depends on correct bitmask composition upstream.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/EditPopupMenu.java`
- **Purpose:** Popup host for `EditContextView` above selection/cursor.
- **Important symbols/config:** `setPosition(x,y,buttons)`, `onPreDraw`, `onLayoutChange`, `contextButtonClicked`.
- **Dependencies:** `PopupWindow`, `QtEditText`, `QtNativeInputConnection` static edit commands.
- **Integration role:** Converts Qt-provided edit command availability/position into Android popup UX.
- **Risks/study notes:** Positioning heavily depends on parent/view geometry; fallback `requestLayout()` paths indicate known edge cases.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/ExtractStyle.java`
- **Purpose:** Extract Android theme/widget style and drawable data into JSON + PNG assets for Qt native style emulation.
- **Important symbols/config:** `setup`, `runIfNeeded`, `m_extractMinimal`, dark-mode path `darkUiMode/`, extensive `extract*` methods, `getDrawable(...)`, `SimpleJsonWriter`.
- **Dependencies:** Large Android drawable/style APIs, reflection into internal drawable state, JSON APIs, filesystem writes, native `extractNativeChunkInfo20`.
- **Integration role:** Produces runtime style cache (`ANDROID_STYLE_PATH`) consumed by Qt to mimic platform look.
- **Risks/study notes:** Reflection into hidden/internal fields is version-fragile; many broad catches can silently degrade output; very large surface for Android API regressions.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtAbstractItemModel.java`
- **Purpose:** Java-side base model API mirroring Qt `QAbstractItemModel` for QML/view integration.
- **Important symbols/config:** Abstract core (`index`, `parent`, `rowCount`, `columnCount`, `data`), JNI-backed begin/end change notifications, `createIndex`, `roleNames`, `setData`, `OnDataChangedListener`.
- **Dependencies:** `QtModelIndex`, JNI layer, `QtNative.runAction` for listener callback threading.
- **Integration role:** Contract for app-defined Java models exposed to Qt/C++/QML.
- **Risks/study notes:** Correct begin/end pairing is caller-critical; misuse causes model/view corruption; listener callbacks are async via Qt action queue.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtAbstractItemModelProxy.java`
- **Purpose:** Internal proxy subclass that forwards model calls directly to native side.
- **Important symbols/config:** `QtAndroidItemModelProxy`, JNI forwarding `jni_*`.
- **Dependencies:** `QtAbstractItemModel`, JNI implementations.
- **Integration role:** Bridges native-owned model implementations into Java class shape.
- **Risks/study notes:** Marked internal/non-API; behavior tied entirely to native correctness.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtAbstractListModel.java`
- **Purpose:** Convenience one-column list specialization of `QtAbstractItemModel`.
- **Important symbols/config:** Final `columnCount` (root=1 else 0), `index` via `createIndex`, always-invalid `parent`, custom `hasChildren`.
- **Dependencies:** `QtModelIndex`, inherited JNI helpers.
- **Integration role:** Base class for Java list models targeting QML list views.
- **Risks/study notes:** Assumes flat list semantics; tree-like use is intentionally unsupported.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtAccessibilityDelegate.java`
- **Purpose:** Virtual accessibility tree provider forwarding Qt accessibility objects to Android accessibility framework.
- **Important symbols/config:** `INVALID_ID`, `m_nodeProvider`, hover dispatch, focus bookkeeping (`m_focusedVirtualViewId`, `m_hoveredVirtualViewId`), numerous `notify*` entry points.
- **Dependencies:** Android `AccessibilityManager/NodeInfo/Event/NodeProvider`, `QtNativeAccessibility`, `QtLayout`, `QtNative.runAction`.
- **Integration role:** Core adapter enabling TalkBack and accessibility actions on Qt-rendered UI.
- **Risks/study notes:** High complexity and statefulness (focus/offset/event timing); potential null/content edge cases rely on native `populateNode` guarantees.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtAccessibilityInterface.java`
- **Purpose:** Backend callback interface for accessibility notifications from native side.
- **Important symbols/config:** Default no-op methods (`notifyLocationChange`, `notifyObjectHide`, etc.).
- **Dependencies:** None beyond annotation/Java interface mechanics.
- **Integration role:** Implemented by delegates to route native events into `QtAccessibilityDelegate`.
- **Risks/study notes:** Safe defaults prevent crashes when backend absent but can mask missing wiring.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtActivityBase.java`
- **Purpose:** Main Qt Android `Activity` lifecycle host and native bootstrap coordinator.
- **Important symbols/config:** `onCreate` loading path, alias-launch detection, restart-on-already-started, intent referrer propagation, lifecycle-to-Qt state mapping, menu/context/input forwarding.
- **Dependencies:** `QtActivityDelegate`, `QtActivityLoader`, `QtNative`, Android lifecycle/menu/input APIs.
- **Integration role:** Entry point for standalone Qt app process lifecycle.
- **Risks/study notes:** Uses hard process exits in failure/teardown paths; restart logic can be disruptive but avoids inconsistent partial activity restarts.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtActivityDelegate.java`
- **Purpose:** Activity-specific delegate implementing window/accessibility/menu/input backend interfaces.
- **Important symbols/config:** `registerBackends/unregisterBackends`, layout/splash setup, top-level window management, context menu popup construction.
- **Dependencies:** `QtActivityDelegateBase`, `BackendRegister`, `QtRootLayout`, `QtWindow`, `QtNative`.
- **Integration role:** Concrete binder between Android activity UI and Qt native engine.
- **Risks/study notes:** Many async `runAction` UI mutations; race handling exists but null/layout timing remains sensitive.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtActivityDelegateBase.java`
- **Purpose:** Shared base delegate for activity-like hosts (standalone + embedded).
- **Important symbols/config:** Initialization gating (`m_membersInitialized`), display/input/accessibility delegates, `handleUiModeChange`, contrast/native style hooks.
- **Dependencies:** `QtDisplayManager`, `QtInputDelegate`, `QtAccessibilityDelegate`, `ExtractStyle`, `QtWindowInsetsController`.
- **Integration role:** Common lifecycle/bootstrap and UI-mode synchronization layer.
- **Risks/study notes:** Native hooks (`canOverrideColorSchemeHint`, `updateUiContrast`) must stay ABI-compatible; UI mode handling touches both Java window colors and Qt hints.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtActivityLoader.java`
- **Purpose:** Activity-specific Qt loader/environment setup.
- **Important symbols/config:** Singleton `getActivityLoader`, `setupStyleExtraction`, app icon sizing, debug-only extra env/app params decode from Base64.
- **Dependencies:** `QtLoader`, `ExtractStyle`, activity intent/extras, `QtDisplayManager`.
- **Integration role:** Prepares environment variables and launch parameters before native startup.
- **Risks/study notes:** External extras ignored in non-debug builds (security hardening); malformed Base64 extras can fail decode paths.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtApkFileEngine.java`
- **Purpose:** APK asset/zip file access helper for native file engine bridging.
- **Important symbols/config:** `open/close/read/seek`, `getMappedByteBuffer`, static APK path resolution (`splitSourceDirs` ABI match), `getApkFileInfos` limited to `lib/`.
- **Dependencies:** `AssetManager`, `AssetFileDescriptor`, `ZipFile`, `QtNative.getContext`.
- **Integration role:** Lets Qt access packaged APK resources and enumerate library entries.
- **Risks/study notes:** `seek()` based on `mark/reset` is not robust random access; close-state bookkeeping is weak; memory mapping + channel close behavior deserves careful native-side expectations.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtApplicationBase.java`
- **Purpose:** Minimal `Application` subclass that terminates Qt native app on `onTerminate`.
- **Important symbols/config:** `onTerminate -> QtNative.terminateQtNativeApplication()`.
- **Dependencies:** `QtNative`.
- **Integration role:** Process-level cleanup hook.
- **Risks/study notes:** `onTerminate` is not guaranteed on production Android devices; cleanup cannot rely solely on this.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtClipboardManager.java`
- **Purpose:** Clipboard bridge for text/html/URI between Qt and Android clipboard service.
- **Important symbols/config:** native callback `onClipboardDataChanged`, `setClipboardText/Html/Uri`, `has/get` variants, `m_usePrimaryClip` append behavior.
- **Dependencies:** `ClipboardManager`, `ClipData`, `QtNative.runAction`, `Semaphore`.
- **Integration role:** Synchronizes Qt clipboard APIs with Android system clipboard.
- **Risks/study notes:** Multi-item clip append semantics can accumulate stale items; listener setup blocks on semaphore and assumes `runAction` executes promptly.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtContentFileEngine.java`
- **Purpose:** Safe `content://` query and file-descriptor access wrapper with explicit URI permission checks.
- **Important symbols/config:** `query`, `openFileDescriptor`, `hasPermission`.
- **Dependencies:** `ContentResolver`, `Uri`, `ParcelFileDescriptor`, `QtNative.getContext`.
- **Integration role:** Supports Qt file access over Android content providers.
- **Risks/study notes:** Exceptions are broadly swallowed in `query`; caller may get null without diagnostics unless debug logs re-enabled.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtDisplayManager.java`
- **Purpose:** Display/orientation/refresh/density monitor and notifier to native Qt.
- **Important symbols/config:** native handlers (`handleOrientationChanged`, `handleScreen*`, etc.), display listener registration, `getDisplaySize`.
- **Dependencies:** `DisplayManager`, `WindowManager`, `DisplayMetrics`, `QtNative` integration points.
- **Integration role:** Keeps Qt screen subsystem synchronized with Android display changes.
- **Risks/study notes:** `getDisplay(Context)` assumes `Activity` cast path first; non-activity contexts rely on fallback branch but cast risk should be watched.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtEditText.java`
- **Purpose:** Hidden/focusable editor view that mediates IME, selection handles, and edit popup for Qt text input.
- **Important symbols/config:** input hint bitmask constants, `setEditTextOptions`, `onCreateInputConnection`, handle modes (`CursorHandleShow*`), `updateHandles`.
- **Dependencies:** `QtInputConnection`, `CursorHandle`, `EditPopupMenu`, Android IME APIs, `QtClipboardManager`.
- **Integration role:** Main Java-side text input surface feeding Qt input context.
- **Risks/study notes:** Input-type mapping is nuanced and security-sensitive (password/suggestions/fullscreen); behavior also gated by legacy env-var workarounds.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtEmbeddedDelegate.java`
- **Purpose:** Delegate for embedding Qt views into host activities/services (non-standalone app mode).
- **Important symbols/config:** lifecycle callbacks bridge to Qt app states, backend registration on start/stop, `addView/removeView`, embedded context-menu handling.
- **Dependencies:** `QtActivityDelegateBase`, `QtEmbeddedViewInterface`, `BackendRegister`, `QtView`, `QtNative`.
- **Integration role:** Orchestrates embedded Qt runtime lifecycle and view root creation.
- **Risks/study notes:** Static interface factory + lifecycle callback cleanup correctness is critical to avoid leaks/double-termination.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtEmbeddedLoader.java`
- **Purpose:** Loader variant for embedded mode.
- **Important symbols/config:** forces minimal style extraction, sets `QT_ANDROID_NO_EXIT_CALL=true`, singleton getter.
- **Dependencies:** `QtLoader`, `ExtractStyle`.
- **Integration role:** Prepares embedded runtime environment without standalone-process exit semantics.
- **Risks/study notes:** Singleton reuse across contexts can couple state unexpectedly if multiple hosts are involved.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtEmbeddedViewInterface.java`
- **Purpose:** Minimal contract for `QtView` host operations.
- **Important symbols/config:** `startQtApplication`, `addView`, `removeView`.
- **Dependencies:** `QtView` type.
- **Integration role:** Decouples `QtView` from specific host (activity vs service) implementations.
- **Risks/study notes:** Small API surface is clear, but lifecycle ordering must be enforced by implementations.

### `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtEmbeddedViewInterfaceFactory.java`
- **Purpose:** Context-keyed factory/cache of embedded delegate implementations.
- **Important symbols/config:** static `m_interfaces`, synchronized `create/remove`, context type dispatch (`Activity`/`Service`).
- **Dependencies:** `QtEmbeddedDelegate`, `QtServiceEmbeddedDelegate` (not shown here), Android `Context`.
- **Integration role:** Central allocator/retriever for embedded host adapters.
- **Risks/study notes:** Strong references in static map can leak contexts if `remove` is missed; thread safety handled via lock.


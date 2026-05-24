# Research: sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtServiceEmbeddedDelegate.java

Source group: `group-014094-ba886a0b1a89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtInputConnection.java`
- **Purpose:** Android `BaseInputConnection` bridge from IME/editor actions to Qt native text input via JNI (`QtNativeInputConnection`).
- **Important symbols/configuration:** `QtNativeInputConnection` native API set, `m_duringBatchEdit`, `m_isComposing`, `m_extractedRequestToken`, `HideKeyboardRunnable` retry loop (`KEYBOARD_CHECK_DELAY_MS=100`).
- **Dependencies:** `QtEditText`, `InputMethodManager`, Android IME APIs (`ExtractedText`, `CompletionInfo`, `TextAttribute`), listener callbacks into `QtInputDelegate`.
- **Integration role:** Central text pipeline for composing/committing/deleting/selecting text; updates fullscreen extracted text and IME restarts for Qt’s editor state sync.
- **Risks:** Heavy JNI coupling; keyboard visibility heuristics/pre-R behavior may race; `setSelection()` intentionally no-op during composing can mask cursor changes; callback nullability paths must stay safe.
- **Study notes:** API-33/34 overloads forward to legacy methods; Enter key remapping to Tab for `IME_ACTION_NEXT/PREVIOUS`; context menu IDs map directly to native cut/copy/paste/select ops.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtInputDelegate.java`
- **Purpose:** High-level input coordinator for keyboard visibility/state, key dispatch, touch/mouse/tablet forwarding, and IME interaction policy.
- **Important symbols/configuration:** `KEYBOARD_TO_SCREEN_RATIO=0.15`, visibility/timestamp state (`m_showHideTimeStamp`), probe delay (`m_probeKeyboardHeightDelayMs`), soft-input mode logic, Tiramisu back-gesture callback.
- **Dependencies:** `QtNative.runAction`, `QtNativeInputConnection`, `QtEditText`, `QtDisplayManager`, `InputMethodManager`, window insets/animations, many JNI natives for key/pointer events.
- **Integration role:** Implements both `QtInputInterface` and `QtInputConnectionListener`, acting as the glue between Qt window/input internals and Android event/IME stack.
- **Risks:** Complex API-level branching (pre/post API 30) can diverge behavior; keyboard height probing is heuristic and recursive; static mouse state (`m_oldX/m_oldY`) and mutable globals can misbehave under edge concurrency/multi-window.
- **Study notes:** Back key behavior distinguishes “hide keyboard” vs forwarding BACK; volume keys are suppressed unless `QT_ANDROID_VOLUME_KEYS` env var exists.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtInputInterface.java`
- **Purpose:** Native-facing interface describing required keyboard/selection/handle operations for input delegates.
- **Important symbols/configuration:** `@UsedFromNativeCode`; methods for show/hide/reset keyboard, selection updates, handle geometry, listener retrieval.
- **Dependencies:** `Activity`, `QtInputConnection.QtInputConnectionListener`.
- **Integration role:** Contract used by JNI/native layer to remain implementation-agnostic (`QtInputDelegate` is primary implementation).
- **Risks:** Interface evolution requires synchronized native/JNI updates.
- **Study notes:** Coordinates and hint params imply native side computes editor rectangle and IME options.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtLayout.java`
- **Purpose:** Custom absolute-position `ViewGroup` used by Qt Android window hierarchy.
- **Important symbols/configuration:** `QtLayout.LayoutParams` adds `x/y`; `onMeasure` computes bounds from positioned children; `moveChild` reorders z-stack.
- **Dependencies:** Android `ViewGroup` APIs only.
- **Integration role:** Base layout container used by `QtWindow`/`QtRootLayout` and editor overlays.
- **Risks:** Absolute positioning can cause overlap/layout complexity; assumes child params are `QtLayout.LayoutParams` in `onLayout`.
- **Study notes:** `setLayoutParams(child, params, forceRedraw)` doubles as add-or-update utility and can detach from prior parent.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtLoader.java`
- **Purpose:** Core loader for Qt/native app libraries, env setup, ABI selection, and metadata extraction.
- **Important symbols/configuration:** `LoadingResult`, `m_preferredAbi`, `m_extractedNativeLibsDir`, env vars (`QT_PLUGIN_PATH`, `QML_PLUGIN_PATH`, fonts, HOME/TMPDIR), resource keys (`qt_libs`, `load_local_libs`, `bundled_libs`, etc.).
- **Dependencies:** `ContextWrapper`/`Activity`/`Service`, Android resources/manifest metadata, `DexClassLoader`, `QtNative` thread/execution, filesystem paths.
- **Integration role:** Shared base for activity/service/embedded loaders; determines what libs load and how runtime env is bootstrapped.
- **Risks:** Loading pipeline is failure-sensitive; malformed metadata/resource arrays can silently skip libs; static singleton `m_instance` implies process-wide loader state.
- **Study notes:** Handles compressed-vs-uncompressed native libs differently (`System.load` path vs `System.loadLibrary` name); debugger sleep hook via `QT_ANDROID_DEBUGGER_MAIN_THREAD_SLEEP_MS`.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtMenuInterface.java`
- **Purpose:** Native-facing contract for options/context menu operations.
- **Important symbols/configuration:** `resetOptionsMenu`, `openOptionsMenu`, `closeContextMenu`, `openContextMenu(x,y,w,h)`.
- **Dependencies:** `@UsedFromNativeCode`.
- **Integration role:** Decouples menu control calls from concrete activity delegate.
- **Risks:** Coordinate-based context opening depends on matching native/window geometry semantics.
- **Study notes:** Minimal API surface suggests most menu population logic lives in `QtNative` JNI callbacks.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtMessageDialogHelper.java`
- **Purpose:** Builds/shows Qt message dialogs in Android UI and returns button results to native.
- **Important symbols/configuration:** `QtNativeDialogHelper.dialogResult`, HTML-formatted text fields, `ButtonStruct`, icon mapping (information/warning/critical/question), long-press copy-to-clipboard.
- **Dependencies:** `Activity`, `AlertDialog`, Android widget/layout APIs, clipboard service.
- **Integration role:** Java-side rendering helper for native-driven message boxes.
- **Risks:** Uses deprecated-ish drawable/theme patterns in places; many broad exception catches with `printStackTrace`; potential lifecycle issues if activity is finishing.
- **Study notes:** `setTile` appears to be a typo name for title setter but functionally sets `m_title`.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtModelIndex.java`
- **Purpose:** Java wrapper representing QModelIndex-like identity for custom models bridged from Qt.
- **Important symbols/configuration:** `m_privateData[ row, column, internalId, modelReference ]`, native methods `data`, `internalId`, `isValid`, `parent`.
- **Dependencies:** JNI/native model backend.
- **Integration role:** Data/index token passed between Java APIs and Qt model internals.
- **Risks:** Validity relies on native lifecycle; stale indices can exist until `detachFromNative()` is invoked.
- **Study notes:** Constructors and detach are private, indicating creation/lifetime controlled from JNI/reflection path.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtNative.java`
- **Purpose:** Central Java<->Qt bridge for app state, threading, lifecycle callbacks, permissions, intents, and JNI entrypoints.
- **Important symbols/configuration:** global weak refs (`m_activity`, `m_service`), `ApplicationStateDetails`, `BackgroundActionsTracker`, `QtThread`, app-state listener registry, extensive native method surface.
- **Dependencies:** Android lifecycle/context/menu APIs, SSL trust manager APIs, URI permissions, JNI side.
- **Integration role:** Process-level coordinator used by nearly all other Qt Android classes for posting work, accessing context, and notifying native side.
- **Risks:** Large static singleton surface is high-coupling/high-impact; queueing behavior while inactive can hide timing bugs; URI permission logic matches by path and may miss nuanced authority/canonicalization cases.
- **Study notes:** `runAction()` queues actions when app not active; `startApplication()` initializes plugin then starts Qt native app on dedicated Qt thread.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtNativeAccessibility.java`
- **Purpose:** JNI declaration hub for accessibility tree/query/actions.
- **Important symbols/configuration:** object id traversal methods (`childIdList`, `parentId`, `hitTest`), action methods (`clickAction`, scroll/focus), `populateNode`.
- **Dependencies:** `AccessibilityNodeInfo`, native accessibility backend.
- **Integration role:** Keeps Android accessibility bridge thin, with logic delegated to native Qt accessibility layer.
- **Risks:** Entire behavior depends on native correctness/performance; object-id stability is critical.
- **Study notes:** No Java logic here, only API contract.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtRootLayout.java`
- **Purpose:** Root layout per activity; forwards size/orientation changes to display manager.
- **Important symbols/configuration:** `onSizeChanged` -> `QtDisplayManager.handleLayoutSizeChanged`; `onConfigurationChanged` posts orientation handling.
- **Dependencies:** `QtLayout`, `QtDisplayManager`, `QtNative.runAction`.
- **Integration role:** Top-level container coupling Android layout/config events to Qt display recalculation.
- **Risks:** Assumes context cast to `Activity`; ordering between size and config callbacks can still be timing-sensitive.
- **Study notes:** Explicitly addresses delayed `onSizeChanged` case (QTBUG-94459) via posted orientation handling.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtServiceBase.java`
- **Purpose:** Base `Service` entrypoint for running Qt apps/services in Android service context.
- **Important symbols/configuration:** On create: loader init/load/start; on destroy: terminate native app and `System.exit(0)`; `onBind` forwards to native binder hook.
- **Dependencies:** `QtNative`, `QtServiceLoader`, `QtLoader`.
- **Integration role:** Service-side bootstrap/lifecycle management parallel to activity-based startup.
- **Risks:** Process-wide startup conflict with existing QtActivity handled only by warning + detached behavior; forceful `System.exit(0)` can be harsh for shared-process assumptions.
- **Study notes:** Sets application state to `ApplicationHidden` after service-started app init.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtServiceEmbeddedDelegate.java`
- **Purpose:** Delegate for embedding Qt views/windows inside Android `Service` contexts.
- **Important symbols/configuration:** Tracks active `QtView` set; listens for `nativePluginIntegrationReady`; `cleanup()` suspends app and tears down interface.
- **Dependencies:** `QtEmbeddedViewInterface`, `QtNative` app-state listener, `QtDisplayManager`, `QtEmbeddedViewInterfaceFactory`.
- **Integration role:** Service-specific counterpart to activity embedding, owning view registration and lifecycle shutdown.
- **Risks:** Accessibility/text input explicitly TODO; cleanup depends on view count reaching zero, so leak/miscount keeps native app alive.
- **Study notes:** On plugin ready, pushes display size/refresh/density updates from system metrics.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtServiceLoader.java`
- **Purpose:** Service-specialized loader extending `QtLoader`.
- **Important symbols/configuration:** wraps `Service` in `ContextWrapper`, calls `extractContextMetaData`, singleton getter `getServiceLoader`.
- **Dependencies:** `QtLoader`.
- **Integration role:** Minimal adapter so service startup uses common library/env loading pipeline.
- **Risks:** Shared static `QtLoader.m_instance` means one loader instance across contexts.
- **Study notes:** No extra service-only loading logic beyond metadata extraction.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtSignalListener.java`
- **Purpose:** Functional callback interface for signal emissions from QML to Java.
- **Important symbols/configuration:** `onSignalEmitted(String signalName, T value)`.
- **Dependencies:** None beyond Java functional interface support.
- **Integration role:** Typed listener contract for embedded Qt/QML interop APIs.
- **Risks:** Generic `T` is compile-time only; runtime type safety depends on emitter discipline.
- **Study notes:** Callback is documented to run on Android UI thread.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtSurface.java`
- **Purpose:** `SurfaceView` wrapper forwarding surface lifecycle updates to Qt.
- **Important symbols/configuration:** format chosen by `imageDepth` (RGB565 vs RGBA8888), `setZOrderMediaOverlay(onTop)`.
- **Dependencies:** `QtSurfaceInterface`, `SurfaceHolder.Callback`.
- **Integration role:** One rendering backend option for `QtWindow.createSurface`.
- **Risks:** `surfaceChanged` always re-calls native surface update and may trigger visible flicker (commented FIXME).
- **Study notes:** Sends `null` on destroy to force native cleanup before Android destroys surface.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtSurfaceInterface.java`
- **Purpose:** Simple callback interface for surface changes.
- **Important symbols/configuration:** single method `onSurfaceChanged(Surface surface)`.
- **Dependencies:** Android `Surface`.
- **Integration role:** Shared abstraction used by both `QtSurface` and `QtTextureView`.
- **Risks:** Caller must handle `null` surface as destruction signal.
- **Study notes:** Keeps rendering backend interchangeable.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtTextureView.java`
- **Purpose:** `TextureView`-based rendering container forwarding `SurfaceTexture` lifecycle.
- **Important symbols/configuration:** `setOpaque(isOpaque)`, manual `Surface` recreation on available/size change.
- **Dependencies:** `QtSurfaceInterface`, `TextureView.SurfaceTextureListener`.
- **Integration role:** Alternative rendering backend for `QtWindow` when texture container requested.
- **Risks:** Creates new `Surface` on size change without explicit old-surface release in Java path; lifecycle/resource management depends on downstream/native behavior.
- **Study notes:** `onSurfaceTextureDestroyed` returns `true` and reports `null` surface.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtThread.java`
- **Purpose:** Dedicated Java thread/executor for serialized Qt-native startup/loading tasks.
- **Important symbols/configuration:** `m_pendingRunnables`, blocking `run()` via `Semaphore`, async `post()`, `exit()`.
- **Dependencies:** Java threading primitives only.
- **Integration role:** Used by `QtNative` and loader to run potentially blocking JNI/library operations off UI thread with optional sync behavior.
- **Risks:** Unbounded queue; exceptions only printed and do not isolate failures; synchronization uses thread object as monitor (works but non-idiomatic).
- **Study notes:** Thread name is `qtMainLoopThread`; `run()` waits for task completion from caller perspective.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtView.java`
- **Purpose:** Base `ViewGroup` for embedding Qt `QWindow` content into native Android view hierarchies.
- **Important symbols/configuration:** window refs (`m_windowReference`, `m_parentWindowReference`), native methods for root/create/delete/resize/visibility, layout-change resize hook, app-state listener removal-on-stop.
- **Dependencies:** `QtEmbeddedViewInterface` + factory, `QtEmbeddedLoader`, `QtNative` app-state callbacks, `QtWindow`.
- **Integration role:** Main host-side abstraction for embedded Qt UI components in Android apps/services.
- **Risks:** `setWindowVisible(boolean)` ignores argument and always passes `true` (likely bug); lifecycle ordering around attach/detach and native window refs is sensitive.
- **Study notes:** Constructor can optionally trigger Qt library load/start for app library name.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtWindow.java`
- **Purpose:** Qt-managed window container handling surfaces, child windows, safe-area insets, touch routing, native view overlay, and hidden editor widget.
- **Important symbols/configuration:** native hooks (`setSurface`, `safeAreaMarginsChanged`, `windowFocusChanged`, `updateWindows`), child map `m_childWindows`, safe-insets reporting with offsets, `createSurface(surfaceContainerType)`.
- **Dependencies:** `QtLayout`, `QtSurface`/`QtTextureView`, `QtInputDelegate`, `QtEditText`, `QtNative.runAction`, window insets APIs.
- **Integration role:** Core visual/input node representing a `QWindow` on Android side and parent for child/native overlay views.
- **Risks:** Many async UI postings can reorder operations; safe-area computation has API/version/theme edge cases; input focus initialization delayed until first touch can affect early keyboard flows.
- **Study notes:** Adds hidden `QtEditText` for IME integration (activity contexts only); long-press gesture mapped to native `longPress`.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtWindowInsetsController.java`
- **Purpose:** System-bars/insets policy controller (normal, expanded, fullscreen, color hints, cutout usage) across Android versions.
- **Important symbols/configuration:** `showNormal`, `showExpanded`, `showFullScreen`, `edgeToEdgeEnabled`, `setStatusBarColorHint`, `setNavigationBarColorHint`, API-level guards including `VANILLA_ICE_CREAM`.
- **Dependencies:** `Activity`, `WindowInsetsController`, deprecated pre-R system UI flags, theme color attribute resolution.
- **Integration role:** Bridges Qt window state requests to Android system UI/insets behavior consistently across SDK levels.
- **Risks:** Broad API-branching complexity; future SDK assumptions around `VANILLA_ICE_CREAM` behavior and edge-to-edge enforcement may drift.
- **Study notes:** Transparent system bars intentionally bypassed when edge-to-edge enforcement is active.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/QtWindowInterface.java`
- **Purpose:** Optional interface for window hierarchy operations with default no-op methods.
- **Important symbols/configuration:** top-level add/remove, child z-order methods.
- **Dependencies:** `@UsedFromNativeCode`.
- **Integration role:** Allows delegates to implement only needed window controls while preserving call compatibility.
- **Risks:** No-op defaults can hide missing implementation if caller assumes behavior.
- **Study notes:** Likely used as an adapter seam between native callbacks and activity/service delegates.

## FILE: `sources/desktop/qtbase/src/android/jar/src/org/qtproject/qt/android/UsedFromNativeCode.java`
- **Purpose:** Marker annotation to indicate classes/members referenced from JNI/native side.
- **Important symbols/configuration:** `@Retention(CLASS)`, broad targets (type/method/constructor/field).
- **Dependencies:** Java annotation runtime model.
- **Integration role:** Signals keep rules/documentation for native-referenced APIs, helping avoid accidental removal/renaming.
- **Risks:** `CLASS` retention means not visible at runtime; tooling must consume bytecode-level annotations if needed.
- **Study notes:** Important during refactors/minification to preserve JNI entry points.


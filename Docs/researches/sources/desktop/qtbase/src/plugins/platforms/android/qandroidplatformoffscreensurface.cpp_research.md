# Research: sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformoffscreensurface.cpp

Source group: `group-014552-a71cd558747f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes — group-014552-a71cd558747f

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidinputcontext.cpp`
- **Purpose:** Core Android IME bridge (`InputConnection` JNI callbacks -> Qt focus object editing, selection handles, composing/preedit lifecycle, software keyboard control).
- **Important symbols/config:** global `m_androidInputContext`; JNI method table `methods[]`; `BatchEditLock`; composing state (`m_composingText`, `m_composingTextStart`, `m_composingCursor`); handle modes (`Hidden/ShowCursor/ShowSelection/ShowEditPopup`); env flags `QT_QPA_NO_TEXT_HANDLES`; timer-based cursor-handle auto-hide.
- **Dependencies:** `QtAndroidInput` Java bridge, `QInputMethodEvent` / query events, `QGuiApplication::inputMethod()`, high-DPI transform helpers, `QAndroidPlatformIntegration` for screen geometry.
- **Integration role:** Implements `QPlatformInputContext` behavior used by `QAndroidPlatformIntegration::inputContext()`; keeps Android and Qt cursor/selection/preedit models synchronized.
- **Risks/study notes:** Threading relies on blocking queued `safeCall` and deadlock protector; multiple compatibility branches for old editors increase edge-case complexity; known TODOs (`update()`, `invokeAction()`, `copyURL()`); long-press loop appears to iterate `before.rbegin()` to `after.rend()` (worth verifying).

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidinputcontext.h`
- **Purpose:** Interface/contract for Android input context implementation.
- **Important symbols/config:** enums `CapsMode`, `EditContext`, `HandleMode`; `ExtractedText` struct mirrors Android extracted text fields; JNI-facing edit APIs (`commitText`, `setComposingText`, etc.) and UI slots (`updateSelectionHandles`, `handleLocationChanged`).
- **Dependencies:** `QPlatformInputContext`, JNI types, `QTimer`, Qt input/query events.
- **Integration role:** Declares the platform input context object owned by platform integration.
- **Risks/study notes:** Large mutable state surface; correctness depends on strict call ordering between batch edit/composition helpers.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformaccessibility.cpp`
- **Purpose:** Forwards selected Qt accessibility events to Android accessibility delegate.
- **Important symbols/config:** `notifyAccessibilityUpdate()` maps `QAccessible::Event` types to `QtAndroidAccessibility::*` notify calls; `setRootObject()` creates Android-side accessibility context.
- **Dependencies:** `QPlatformAccessibility`, `androidjniaccessibility`.
- **Integration role:** Minimal event bridge; Android side polls most state, Qt side emits only key deltas.
- **Risks/study notes:** Event coverage intentionally partial; unsupported event types silently ignored.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformaccessibility.h`
- **Purpose:** Declares Android `QPlatformAccessibility` specialization.
- **Important symbols/config:** overrides for `notifyAccessibilityUpdate`, `setRootObject`.
- **Dependencies:** QPA accessibility base.
- **Integration role:** Plugged into `QAndroidPlatformIntegration` when accessibility is enabled.
- **Risks/study notes:** Thin interface; behavior lives entirely in `.cpp`.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformclipboard.cpp`
- **Purpose:** Android clipboard backend for text/html/URI.
- **Important symbols/config:** JNI callback `onClipboardDataChanged`; Java manager object `QtClipboardManager`; precedence when writing (`urls` > `html` > `text`).
- **Dependencies:** `QPlatformClipboard`, `QMimeData`, JNI helpers/types.
- **Integration role:** Supplies platform clipboard implementation (`Clipboard` mode only).
- **Risks/study notes:** `mimeData()` refreshes cached `QMimeData` via `deleteLater`; mode support is intentionally limited.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformclipboard.h`
- **Purpose:** Clipboard class declaration + native registration API.
- **Important symbols/config:** `Q_DECLARE_JNI_CLASS(QtClipboardManager, ...)`; static native method declaration macro.
- **Dependencies:** QPA clipboard, JNI types.
- **Integration role:** Exposed to platform integration and JNI registration bootstrapping.
- **Risks/study notes:** Raw pointer ownership (`QMimeData *data`) requires lifecycle discipline.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformdialoghelpers.cpp`
- **Purpose:** Native Android message dialog helper implementation and JNI callback plumbing.
- **Important symbols/config:** `QAndroidPlatformMessageDialogHelper`; `htmlText()` conversion; `addButtons()` using Android button layout order; JNI `dialogResult` callback and `registerNatives`.
- **Dependencies:** `QPlatformMessageDialogHelper`, `QJniObject`, Android logging, Qt platform theme/button text.
- **Integration role:** Used by theme when native dialogs are enabled.
- **Risks/study notes:** No checkbox support; method name typo call (`setTile`) should be checked against Java side API.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformdialoghelpers.h`
- **Purpose:** Dialog helper class/interface declaration.
- **Important symbols/config:** modal `exec()` event loop, `show/hide`, slot `dialogResult`.
- **Dependencies:** QPA dialog helper, JNI env/object.
- **Integration role:** Factory target from platform theme.
- **Risks/study notes:** Re-entrancy depends on `m_shown`/event-loop handling.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformfiledialoghelper.cpp`
- **Purpose:** Android Storage Access Framework-based file dialog backend.
- **Important symbols/config:** request code `1305`; intent actions (`ACTION_OPEN_DOCUMENT`, `..._TREE`, `ACTION_CREATE_DOCUMENT`); persistable URI permission handling; MIME type synthesis from Qt filters.
- **Dependencies:** `QtAndroidPrivate::ActivityResultListener`, `QJniObject`, MIME DB, URL handling.
- **Integration role:** Native file picker path for Qt file dialogs on Android.
- **Risks/study notes:** Security-sensitive parser path (marked critical); URI strings from intent are trusted into `QUrl`; `EXTRA_INITIAL_URI` only API >= 26.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformfiledialoghelper.h`
- **Purpose:** File dialog helper declaration + activity-result listener contract.
- **Important symbols/config:** overrides for selection/directory APIs and `handleActivityResult`.
- **Dependencies:** QPA dialog helper, JNI helpers.
- **Integration role:** Instantiated by platform theme for `FileDialog`.
- **Risks/study notes:** Selected-name-filter APIs are no-op (Android picker model mismatch).

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformfileiconengine.cpp`
- **Purpose:** Generates file-type icons via Android `ContentResolver.MimeTypeInfo` and drawable rasterization.
- **Important symbols/config:** API-level gate (`MimeTypeInfo` requires 29); drawable -> bitmap -> `QPixmap` pipeline using `AndroidBitmap_lockPixels`.
- **Dependencies:** Android JNI types (`Icon`, `Drawable`, `Bitmap`, `Canvas`), `QtAndroid::createBitmap`.
- **Integration role:** Used by platform theme `fileIcon()`.
- **Risks/study notes:** Cache only by last requested size (`m_pixmap`); fallback required when no icon or API unavailable.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformfileiconengine.h`
- **Purpose:** File icon engine declaration (inherits `QAbstractFileIconEngine`).
- **Important symbols/config:** fixed `availableSizes`, optional `Drawable` cache.
- **Dependencies:** Qt icon engine internals, JNI types.
- **Integration role:** Android-specific icon resolution for file system views.
- **Risks/study notes:** `isNull()` entirely dependent on drawable validity.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformfontdatabase.cpp`
- **Purpose:** Android font DB using FreeType over `/system/fonts`.
- **Important symbols/config:** default font `"Roboto"`; scans `*.ttf/*.otf/*.ttc`; locale-based CJK fallback ordering; env-driven fallback lists (`QT_ANDROID_FONTS*`).
- **Dependencies:** `QFreeTypeFontDatabase`, `QLocale`, filesystem.
- **Integration role:** Platform font database for all text rendering.
- **Risks/study notes:** Hard-fails with `qFatal` if font dir missing; fallback quality depends on environment/config.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformfontdatabase.h`
- **Purpose:** Declares Android FreeType-backed font database overrides.
- **Important symbols/config:** `fontDir`, `populateFontDatabase`, `defaultFont`, `fallbacksForFamily`.
- **Dependencies:** Qt GUI private font DB.
- **Integration role:** Injected by platform integration.
- **Risks/study notes:** Interface is small; behavior concentrated in `.cpp`.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformforeignwindow.cpp`
- **Purpose:** Embeds/manages foreign Android `View` handles in Qt windows.
- **Important symbols/config:** `m_view`, `m_nativeViewInserted`; conditional behavior for embedding containers vs normal foreign views.
- **Dependencies:** `QAndroidPlatformWindow`, Android JNI helpers (`setViewVisibility`, native view setters).
- **Integration role:** Implements `ForeignWindows` capability path.
- **Risks/study notes:** Lifecycle races around app state transitions and add/remove native view operations.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformforeignwindow.h`
- **Purpose:** Foreign-window class declaration.
- **Important symbols/config:** override `isForeignWindow()`, `winId()`, visibility/state hooks.
- **Dependencies:** base Android platform window and JNI `View` type.
- **Integration role:** Created by `QAndroidPlatformIntegration::createForeignWindow`.
- **Risks/study notes:** Correctness depends on parent class surface/native-window lifecycle.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformiconengine.cpp`
- **Purpose:** Android themed icon engine using Material glyph fonts.
- **Important symbols/config:** `FontProvider::fetchFont/selectFont`; resource-first then Google Fonts provider (`QT_GOOGLE_FONTS_KEY`) fallback; large freedesktop-like icon-name -> glyph map.
- **Dependencies:** AndroidX font provider APIs, package signature verification, `QFontDatabase`, `QFontIconEngine`.
- **Integration role:** Supplies generic themed icons (`createIconEngine` in theme).
- **Risks/study notes:** Network/provider dependency for dynamic fetch; mapping table has many intentional gaps/comments.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformiconengine.h`
- **Purpose:** Declares `QFontIconEngine` specialization.
- **Important symbols/config:** `key()`, `clone()`, `string()` returning mapped glyph.
- **Dependencies:** Qt GUI private font icon engine.
- **Integration role:** Theme icon source when icon name is symbolic.
- **Risks/study notes:** If glyph map misses icon name, rendering may degrade to empty/fallback.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformintegration.cpp`
- **Purpose:** Main Android QPA integration (screens, rendering contexts, input, theme/services/clipboard/accessibility, native resources).
- **Important symbols/config:** capability gating (`OpenGL`, `ForeignWindows`, `ThreadedOpenGL`, etc.); EGL init/termination; display discovery via `QtDisplayManager`; style hints (`PasswordMaskDelay`); color scheme static state; JNI export for accessibility support.
- **Dependencies:** Nearly all Android platform plugin components, EGL/Vulkan conditionals, QPA factory interfaces, Android context/activity.
- **Integration role:** Central object instantiated by Qt platform plugin loader; owns subsystem singletons.
- **Risks/study notes:** High coupling and many conditional compile paths; dummy-screen fallback when no displays; device-specific renderloop workaround for specific Samsung models.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformintegration.h`
- **Purpose:** Integration and native-interface declarations.
- **Important symbols/config:** `QAndroidPlatformNativeInterface::nativeResourceFor*`; screen map `QFlatMap<int, QAndroidPlatformScreen*>`; static orientation/color-scheme fields; optional EGL/vulkan/accessibility interfaces.
- **Dependencies:** QPA integration base and Android subsystem headers.
- **Integration role:** Public contract for platform plugin internals.
- **Risks/study notes:** Header typo in include guard (`INTERATION`) is cosmetic but notable.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformmenu.cpp`
- **Purpose:** Android platform menu model and synchronization helpers.
- **Important symbols/config:** ordered list + ID hash (`m_menuItems`, `m_menuHash`, `m_nextMenuId`); mutex guarding item mutations; `showPopup` delegates to `QtAndroidMenu`.
- **Dependencies:** `QPlatformMenu`, Android JNI menu bridge.
- **Integration role:** Menu object consumed by menu bar/theme plumbing.
- **Risks/study notes:** `syncMenuItem` linear scans by tag; partial thread-safety (reads not always locked).

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformmenu.h`
- **Purpose:** Menu class declaration.
- **Important symbols/config:** item insertion/removal/sync, menu-id helpers, mutex accessor.
- **Dependencies:** QPA menu, Qt containers/mutex.
- **Integration role:** Created by platform theme.
- **Risks/study notes:** Exposes mutable internals (`menuItems()`, mutex) to external bridge code.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformmenubar.cpp`
- **Purpose:** Menu bar model and Android bridge registration.
- **Important symbols/config:** global registration via `QtAndroidMenu::addMenuBar/removeMenuBar`; menu list/hash with IDs; parent-window reparent handling.
- **Dependencies:** `QPlatformMenuBar`, Android JNI menu bridge.
- **Integration role:** Top-level menu coordinator for active window.
- **Risks/study notes:** Similar ID/hash maintenance pattern as menu class; relies on external synchronization correctness.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformmenubar.h`
- **Purpose:** Menu bar declaration.
- **Important symbols/config:** insert/remove/sync/reparent APIs; ID/tag lookup.
- **Dependencies:** QPA menu types, mutex.
- **Integration role:** Instantiated by theme.
- **Risks/study notes:** Thread safety depends on callers respecting mutex-protected access.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformmenuitem.cpp`
- **Purpose:** Stores menu item state and forwards relevant properties to attached submenu.
- **Important symbols/config:** state flags (`visible`, `separator`, `checkable`, `checked`, `enabled`), associated `QAndroidPlatformMenu*`.
- **Dependencies:** QPA menu item APIs.
- **Integration role:** Leaf/menu entry data object used by Android menu bridge.
- **Risks/study notes:** Several setters are intentionally no-op (`setFont`, `setShortcut`, `setIconSize`) due to platform limitations.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformmenuitem.h`
- **Purpose:** Menu item declaration.
- **Important symbols/config:** overrides all major `QPlatformMenuItem` mutators/accessors.
- **Dependencies:** QPA menu interfaces.
- **Integration role:** Theme-created menu item type.
- **Risks/study notes:** Behavior mostly passive state container plus propagation to submenu.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformoffscreensurface.cpp`
- **Purpose:** Wraps an Android `ANativeWindow` as a Qt offscreen EGL surface.
- **Important symbols/config:** chooses 8-bit RGBA format; `eglCreateWindowSurface` from native surface.
- **Dependencies:** EGL, `q_configFromGLFormat`.
- **Integration role:** Supports offscreen rendering paths with externally provided native surfaces.
- **Risks/study notes:** FIXME indicates format should be read from native surface; destructor destroys EGL surface unconditionally.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformoffscreensurface.h`
- **Purpose:** Offscreen-surface declaration implementing `QAndroidOffscreenSurface` native interface.
- **Important symbols/config:** exposes `surface()` and `nativeSurface()` (casts from `EGLSurface`).
- **Dependencies:** QPA offscreen surface + EGL.
- **Integration role:** Returned by integration for offscreen APIs.
- **Risks/study notes:** `nativeSurface()` cast semantics are non-obvious and worth validating in consumers.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformopenglcontext.cpp`
- **Purpose:** Android EGL context specialization with surface-lifecycle-safe `makeCurrent/swapBuffers`.
- **Important symbols/config:** window-surface locking around EGL calls; `eglSurfaceForPlatformSurface` dispatches window/offscreen/pbuffer.
- **Dependencies:** `QEGLPlatformContext`, `QAndroidPlatformOpenGLWindow`, offscreen surface wrapper.
- **Integration role:** GL rendering backend created by platform integration.
- **Risks/study notes:** Correctness strongly tied to lock ordering and Android surface destruction timing.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformopenglcontext.h`
- **Purpose:** Declaration of custom EGL platform context.
- **Important symbols/config:** overrides `swapBuffers`, `makeCurrent`, `eglSurfaceForPlatformSurface`.
- **Dependencies:** Qt EGL platform context internals.
- **Integration role:** Type used by integration’s OpenGL context factory.
- **Risks/study notes:** Minimal header; important logic in `.cpp`.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformopenglwindow.cpp`
- **Purpose:** Android OpenGL window surface management (`Surface` <-> `EGLSurface` lifecycle).
- **Important symbols/config:** waits on `m_surfaceWaitCondition` for Java-created surface; `ensureEglSurfaceCreated`; suspension/hidden state teardown; expose events on resize/new surface.
- **Dependencies:** Android native window APIs, EGL convenience helpers, event dispatcher stopper.
- **Integration role:** Window-side rendering surface used by OpenGL contexts.
- **Risks/study notes:** Sensitive to startup/suspend races; fatal on EGL surface creation failure.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformopenglwindow.h`
- **Purpose:** OpenGL window declaration.
- **Important symbols/config:** EGL display/surface/native window members; `eglSurface()` accessor and `ensureEglSurfaceCreated`.
- **Dependencies:** base platform window, EGL/JNI.
- **Integration role:** Concrete `QPlatformWindow` for GLES path.
- **Risks/study notes:** Lifecycle complexity inherited from async Android surface creation.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformscreen.cpp`
- **Purpose:** Android screen abstraction (geometry, DPI, modes, window stack/focus ordering).
- **Important symbols/config:** depth format controlled by `QT_ANDROID_RASTER_IMAGE_DEPTH`; display metrics and mode enumeration; window stack operations (`add/raise/lower/remove`); logical DPI formula from `QtAndroid::pixelDensity`.
- **Dependencies:** `QtDisplayManager`, `QtWindowInterface`, QWindowSystemInterface, Android JNI display APIs.
- **Integration role:** Screen objects managed by platform integration; drives focus/expose/menu top-window updates.
- **Risks/study notes:** Multi-display dynamic updates depend on external callbacks; static `defaultAvailableGeometry` bootstrap behavior is special-case.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformscreen.h`
- **Purpose:** Screen class declaration with Android native interface exposure.
- **Important symbols/config:** geometry/mode overrides, top-level hit testing, slots for runtime updates.
- **Dependencies:** QPA screen, JNI object wrappers.
- **Integration role:** Core display representation for plugin.
- **Risks/study notes:** Maintains mutable window stack and display metrics; update ordering matters.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformservices.cpp`
- **Purpose:** Android `QPlatformServices` implementation (`openUrl/openDocument`, intent handling).
- **Important symbols/config:** scheme default `"file"`; file-provider path for SDK >=24; authority discovery from manifest providers; recursion guard via `m_handlingUrl`; intent listener for `ACTION_VIEW`.
- **Dependencies:** desktop services config, JNI, AndroidX FileProvider, package manager/provider metadata.
- **Integration role:** Routes Qt desktop-service API to Android intents safely.
- **Risks/study notes:** Manifest/provider misconfiguration leads to failures; authority selection heuristic prefers non-`qtprovider`.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformservices.h`
- **Purpose:** Service backend declaration.
- **Important symbols/config:** conditional `NewIntentListener` inheritance, private URL-opening helper methods.
- **Dependencies:** QPA services, Android JNI helpers.
- **Integration role:** Owned by platform integration.
- **Risks/study notes:** Behavior gated by `QT_CONFIG(desktopservices)`.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformtheme.cpp`
- **Purpose:** Android platform theme: palettes/fonts/style loading, menus, icon engines, dialog helper selection, color-scheme bridging.
- **Important symbols/config:** `AndroidStyle::loadStyleData()` from `ANDROID_STYLE_PATH` (+ `darkUiMode/`); env flags `QT_USE_ANDROID_NATIVE_STYLE`, `QT_USE_ANDROID_NATIVE_DIALOGS`, `QT_ANDROID_MINIMUM_MOUSE_DOUBLE_CLICK_DISTANCE`; singleton `QAndroidPlatformTheme::instance`.
- **Dependencies:** many plugin components (menus/dialog/file dialog/icon engines/font DB), high-DPI scaling, JNI UI insets controller.
- **Integration role:** Supplies theme objects/hints and style resources to Qt UI on Android.
- **Risks/study notes:** Heavy runtime/config dependency on generated `style.json`; fallback palette paths exist but style parsing failures can reduce fidelity.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformtheme.h`
- **Purpose:** Theme and Android-style data structure declarations.
- **Important symbols/config:** `AndroidStyle` caches style JSON/palettes/fonts; theme APIs for menus, icons, hints, dialogs, color scheme/contrast.
- **Dependencies:** QPA theme interfaces, Qt GUI types.
- **Integration role:** Theme singleton used by platform integration/native interface.
- **Risks/study notes:** Singleton lifecycle and shared style data need careful synchronization with runtime theme updates.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformvulkaninstance.cpp`
- **Purpose:** Vulkan platform instance bootstrap for Android.
- **Important symbols/config:** loads `vulkan` shared library; enables required extension `VK_KHR_android_surface`.
- **Dependencies:** `QBasicPlatformVulkanInstance`, `QLibrary`.
- **Integration role:** Created by integration when Vulkan is configured.
- **Risks/study notes:** If library load fails, Vulkan path degrades early with warning.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformvulkaninstance.h`
- **Purpose:** Declaration of Android Vulkan instance wrapper.
- **Important symbols/config:** `createOrAdoptInstance()` override; owns `QLibrary`.
- **Dependencies:** Qt Vulkan platform internals.
- **Integration role:** Platform-specific Vulkan instance management.
- **Risks/study notes:** Thin wrapper; runtime dependency on system Vulkan loader.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformvulkanwindow.cpp`
- **Purpose:** Vulkan window surface lifecycle (`ANativeWindow` -> `VkSurfaceKHR`).
- **Important symbols/config:** lazy resolve of `vkCreateAndroidSurfaceKHR`/`vkDestroySurfaceKHR`; waits for Android surface creation; app-state teardown via `destroyAndClearSurface`.
- **Dependencies:** base Android window, JNI/native window APIs, Vulkan WSI.
- **Integration role:** `QPlatformWindow` implementation for `QSurface::VulkanSurface`.
- **Risks/study notes:** Similar race sensitivity as OpenGL window; warns if window lacks bound `QVulkanInstance`.

### `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformvulkanwindow.h`
- **Purpose:** Vulkan window declaration and Android WSI enablement.
- **Important symbols/config:** `VK_USE_PLATFORM_ANDROID_KHR`; `vkSurface()` accessor; function pointer members for create/destroy.
- **Dependencies:** Vulkan + base platform window.
- **Integration role:** Concrete Vulkan window type created by platform integration.
- **Risks/study notes:** Surface/resource lifetime is explicit and error-prone; depends on proper lock/clear sequencing.


# Research: sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformwindow.cpp

Source group: `group-014553-736178bc5b6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformwindow.cpp`

- **Purpose:** Main Android QPA window implementation. Bridges `QWindow` lifecycle/geometry/focus/expose/safe-area/surface handling to Java `QtWindow` and Android UI APIs.
- **Important symbols/config:**
  - `QAndroidPlatformWindow::initialize()` creates Java-side window (`QtWindow`), computes initial native geometry, registers top-level windows with `QAndroidPlatformScreen`.
  - `QT_ANDROID_SURFACE_CONTAINER_TYPE` env var controls `SurfaceContainer` (`SurfaceView` vs `TextureView`); fallback prefers `SurfaceView` for first window.
  - Surface lifecycle: `createSurface()`, `destroySurface()`, `onSurfaceChanged()`, `m_androidSurfaceCreated`, `m_androidSurfaceObject`, `m_surfaceWaitCondition`.
  - JNI callback entrypoints: `setSurface`, `windowFocusChanged`, `safeAreaMarginsChanged`, `updateWindows`; registered via `registerNatives()`.
  - UI mode control: `updateSystemUiVisibility()` calls `QtWindowInsetsController` (`showFullScreen/showExpanded/showNormal`) on Android main thread.
  - Global atomic counter: `g_surfacesCounter` with increment/decrement helpers.
- **Dependencies:**
  - Qt QPA core (`QPlatformWindow`, `QWindowSystemInterface`, `QHighDpi`), Android backend (`QtAndroid::backendRegister()`, `QtAndroid::windowFromId()`), JNI wrappers (`QJniObject`, `QJniEnvironment`, `QtJniTypes`), Android app native interface.
- **Integration role:**
  - Central adapter between Qt window semantics and Android window/surface/focus behavior.
  - Collaborates with `QAndroidPlatformScreen` for z-order and top-level tracking.
  - Emits platform events (`handleGeometryChange`, `handleExposeEvent`, `handleFocusWindowChanged`, `handleSafeAreaMarginsChanged`) into Qt event system.
- **Risks/edge cases:**
  - JNI callbacks can race with object teardown; guarded by `destructionGuard()`, but coverage depends on correct usage in all callback paths.
  - Surface validity and thread synchronization are delicate; missed wake/clear ordering can cause render stalls or stale surfaces.
  - `setVisible()` and geometry/system-UI updates are stateful; unusual flag/state transitions may produce inconsistent fullscreen/expanded behavior.
  - `decrementSurfacesCount()` spin-CAS loop is simple but assumes low contention.
- **Study notes:**
  - Trace call chain from Java `QtWindow` callbacks to `QWindowSystemInterface` events.
  - Compare behavior for embedded mode (`isEmbeddingContainer()`) vs Qt-owned app mode.
  - Verify how subclasses (e.g., OpenGL/raster variants) consume `m_isRaster`, surface lock/wait, and counter helpers.

## `sources/desktop/qtbase/src/plugins/platforms/android/qandroidplatformwindow.h`

- **Purpose:** Declaration of Android platform window class and JNI-facing hooks.
- **Important symbols/config:**
  - Class `QAndroidPlatformWindow : QPlatformWindow`.
  - `SurfaceContainer` enum (`SurfaceView`, `TextureView`) and `m_surfaceContainerType`.
  - JNI-native static methods declared in-class: `setSurface`, `windowFocusChanged`, `safeAreaMarginsChanged`.
  - Thread-safety primitives: `m_surfaceMutex`, `m_surfaceWaitCondition`, `m_destructionMutex`.
  - State fields: `m_nativeViewId`, `m_nativeQtWindow`, parent native window handle, safe-area margins, surface-created flag.
- **Dependencies:**
  - Qt Core JNI types and QPA abstractions; forward dependency on `QAndroidPlatformScreen`.
- **Integration role:**
  - Defines the contract consumed by Android window subclasses and JNI registration logic.
  - Exposes protected extension points (`clearSurface`, `createSurface`, `destroySurface`) for backend-specific rendering windows.
- **Risks/edge cases:**
  - Manual locking API (`lockSurface`/`unlockSurface`) can be misused by callers if not carefully paired.
  - Multiple mutable fields touched from callback and UI paths; correctness relies on external locking discipline.
- **Study notes:**
  - Map which methods are overridden in derived Android platform window classes.
  - Confirm where `incrementSurfacesCount()` / `decrementSurfacesCount()` are invoked (not visible in this header alone).

## `sources/desktop/qtbase/src/plugins/platforms/android/qandroidsystemlocale.cpp`

- **Purpose:** Android-specific `QSystemLocale` implementation for locale/date/time/currency/query behavior, including 24-hour format handling from Java.
- **Important symbols/config:**
  - `getLocaleFromJava()` resolves locale from Android `Resources.Configuration.locale` (or `Locale.getDefault()` fallback), builds locale name from language/script/country/variant, and reads `DateFormat.is24HourFormat(...)`.
  - `query(QueryType, QVariant&&)` implements broad `QSystemLocale` query matrix (formats, names, symbols, currency, quotations, list formatting, UI languages).
  - `convertTo24hFormat()` strips AM/PM markers from format strings outside quoted segments when `m_24hFormat` is true.
  - `UILanguages` path uses `LocaleList.getDefault().toLanguageTags()` when SDK >= 24.
- **Dependencies:**
  - Android JNI classes (`Locale`, `Resources`, `Configuration`, `LocaleList`, `DateFormat`) plus Qt locale internals (`qlocale_p.h`, `localeData()`).
- **Integration role:**
  - Supplies platform locale data to Qt core internationalization paths via `QSystemLocale`.
  - Reacts to `LocaleChanged` query by refreshing from Java and caching under lock.
- **Risks/edge cases:**
  - Uses legacy `Configuration.locale`; may not reflect newer multi-locale preference semantics as fully as `LocaleList`.
  - AM/PM stripping is heuristic string manipulation; nonstandard patterns/localized markers could be imperfect.
  - Locale/UI language behavior varies by device vendor formatting quirks (`[]` handling already patched defensively).
- **Study notes:**
  - Compare this with non-Android `QSystemLocale` backends for behavioral differences.
  - Validate whether `LocaleChanged` notifications are triggered frequently enough to keep cache fresh in runtime locale switches.

## `sources/desktop/qtbase/src/plugins/platforms/android/qandroidsystemlocale.h`

- **Purpose:** Interface for Android locale backend subclassing `QSystemLocale`.
- **Important symbols/config:**
  - Public overrides: `query(...)`, `fallbackLocale()`.
  - Private helpers: `getLocaleFromJava()`, `convertTo24hFormat()`, `timeToString()`, `dateTimeToString()`.
  - Mutable cached state with synchronization: `m_locale`, `m_24hFormat`, `m_lock` (`QReadWriteLock`).
- **Dependencies:**
  - Qt private locale internals (`private/qlocale_p.h`) and lock primitives.
- **Integration role:**
  - Defines thread-safe cache boundary used by Qt locale queries on Android.
- **Risks/edge cases:**
  - Mutable cached fields in `const` methods require strict lock correctness; future modifications must preserve read/write lock discipline.
- **Study notes:**
  - Review caller paths to ensure `LocaleChanged` query is issued on Android config changes.


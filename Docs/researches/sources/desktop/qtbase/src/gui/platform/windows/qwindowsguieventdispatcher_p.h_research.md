# Research: sources/desktop/qtbase/src/gui/platform/windows/qwindowsguieventdispatcher_p.h

Source group: `group-014390-ddfaeb7278ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/platform/windows/qwindowsguieventdispatcher.cpp`
- Purpose: Windows-specific GUI event dispatcher implementation on top of `QEventDispatcherWin32`, with extra dispatch of QPA window-system events.
- Important symbols/configuration: `QWindowsGuiEventDispatcher::processEvents()`, `sendPostedEvents()`, `m_flags`, `windowsMessageName()`, `messageDebugEntries[]` (`WM_*` mapping + `interesting` marker), compile-time `#ifdef` message guards.
- Dependencies: `QEventDispatcherWin32` (Core private Win backend), `QWindowSystemInterface`, Win32 message constants/types.
- Integration role: Bridges Win32 event loop processing with Qt window-system event delivery (`QWindowSystemInterface::sendWindowSystemEvents(m_flags)`), and provides message-name lookup for diagnostics around `qWindowsWndProc`.
- Risks: `m_flags` is assigned in `processEvents()` and later read in `sendPostedEvents()`; correctness depends on call ordering. Message table has duplicate entries (for example repeated `WM_IME_NOTIFY`) and at least one suspicious label (`WM_IME_KEYDOWN` labeled `"WM_IMECHAR"`), which can mislead debugging output. Lookup is linear.
- Study notes: Verify where `interesting` is consumed; inspect `qWindowsWndProc` call flow to confirm `sendPostedEvents()` always sees a valid flag state.

### `sources/desktop/qtbase/src/gui/platform/windows/qwindowsguieventdispatcher_p.h`
- Purpose: Private declaration of the Windows GUI dispatcher class.
- Important symbols/configuration: `QWindowsGuiEventDispatcher : QEventDispatcherWin32`, override of `processEvents()` with `QT_ENSURE_STACK_ALIGNED_FOR_SSE`, `sendPostedEvents()`, private `m_flags`.
- Dependencies: `QtCore/private/qeventdispatcher_win_p.h`, `QtGui/qtguiglobal.h`.
- Integration role: Defines the private Qt Windows event-dispatcher type used by the platform plugin.
- Risks: Private header explicitly unstable across Qt versions; consumers outside Qt internals are fragile.
- Study notes: Stack-alignment macro is a platform ABI detail worth tracing if debugging low-level x86/SSE crashes.

### `sources/desktop/qtbase/src/gui/platform/windows/qwindowsmimeconverter.cpp`
- Purpose: Implements lifecycle and registration plumbing for custom MIME↔Windows clipboard/drag-drop converters.
- Important symbols/configuration: `QWindowsMimeConverter` ctor/dtor auto `registerMime()`/`unregisterMime()`, static `registerMimeType()`, extensive docs of built-in mappings (`CF_UNICODETEXT`, `CF_HDROP`, `CF_HTML`, etc.).
- Dependencies: `QGuiApplicationPrivate::platformIntegration()`, `QNativeInterface::Private::QWindowsApplication`, Win COM clipboard types.
- Integration role: Extension point for platform clipboard/DnD conversion; converters are discovered/used by Windows platform integration.
- Risks: Requires a valid `QGuiApplication` and Windows platform integration; `Q_ASSERT` guards debug builds, but misuse/order issues can still fail hard in production.
- Study notes: Key practical path is subclassing and implementing the pure virtual conversion methods; confirm ownership/lifetime semantics at registration sites.

### `sources/desktop/qtbase/src/gui/platform/windows/qwindowsmimeconverter.h`
- Purpose: Public abstract interface for Windows MIME conversion.
- Important symbols/configuration: Pure virtual API (`canConvertFromMime`, `convertFromMime`, `formatsForMime`, `canConvertToMime`, `convertToMime`, `mimeForFormat`), `registerMimeType()`, `Q_DISABLE_COPY`.
- Dependencies: Forward-declared COM types (`FORMATETC`, `STGMEDIUM`, `IDataObject`) and Qt types (`QMimeData`, `QVariant`, `QMetaType`).
- Integration role: Contract used by QtGui Windows backend to map Qt MIME data to native clipboard/DnD formats and back.
- Risks: Memory/ownership rules for `STGMEDIUM` are implicit in COM conventions, not explicit in this header; implementers must get them right.
- Study notes: Review existing converter subclasses for correct `STGMEDIUM` allocation/release patterns.

### `sources/desktop/qtbase/src/gui/platform/windows/qwindowsnativeinterface.cpp`
- Purpose: Binds Windows native-interface classes to platform integration and documents their behavior.
- Important symbols/configuration: `QT_DEFINE_NATIVE_INTERFACE(QWGLContext/QWindowsScreen)`, `QT_DEFINE_PRIVATE_NATIVE_INTERFACE(QWindowsGLIntegration/QWindowsApplication/QWindowsWindow)`, `QWGLContext::openGLModuleHandle()`, `QWGLContext::fromNative()`, `#ifndef QT_NO_OPENGL`.
- Dependencies: `QGuiApplicationPrivate`, `QPlatformIntegration`, platform OpenGL/window/screen headers.
- Integration role: Thin dispatch layer from public/native API calls into backend-specific implementations (`platformIntegration()->call<...>()`).
- Risks: Runtime depends on platform integration availability and correct backend implementation; OpenGL-related API absent under `QT_NO_OPENGL`.
- Study notes: Most content is API contract documentation; functional behavior is mostly in platform plugin implementations, not here.

### `sources/desktop/qtbase/src/gui/platform/windows/qwindowsthemecache.cpp`
- Purpose: Caches `HTHEME` handles per `HWND` and theme type to reduce repeated `OpenThemeData()` calls.
- Important symbols/configuration: `themeNames[]` (must match `QWindowsVistaStylePrivate::Theme` enum), `ThemeArray`, global `QHash<HWND, ThemeArray>` via `Q_GLOBAL_STATIC`, `createTheme()`, `clearThemeCache()`, `clearAllThemeCaches()`.
- Dependencies: Win32 UxTheme APIs (`OpenThemeData`, `CloseThemeData`), Qt Core (`QHash`, logging).
- Integration role: Shared utility for Windows style/theme consumers that need native theme handles.
- Risks: Cache clear functions close handles but do not remove hash entries, so stale keys can accumulate. No explicit synchronization; assumes GUI-thread access.
- Study notes: Audit call sites for `clearThemeCache(HWND)` on window destruction and global clears on theme-change/shutdown events.

### `sources/desktop/qtbase/src/gui/platform/windows/qwindowsthemecache_p.h`
- Purpose: Private declarations for Windows theme-cache utilities.
- Important symbols/configuration: Namespace `QWindowsThemeCache` with exported functions `themeName`, `createTheme`, `clearThemeCache`, `clearAllThemeCaches`.
- Dependencies: `QtGui/private/qtguiglobal_p.h`, `qt_windows.h`, `uxtheme.h`.
- Integration role: Internal API surface for Windows QtGui components needing cached `HTHEME` access.
- Risks: Private header instability; theme index contract relies on enum alignment defined elsewhere.
- Study notes: Keep enum-to-name alignment in sync when adding theme categories.


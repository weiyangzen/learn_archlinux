# Research: sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikurasterbackingstore.cpp

Source group: `group-014577-6af28a836485`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/haiku.json`
- **Purpose:** Plugin metadata advertising platform key(s) this backend handles.
- **Important symbols/config:** `"Keys": ["haiku"]`.
- **Dependencies:** Consumed by Qt plugin loader via `Q_PLUGIN_METADATA`.
- **Integration role:** Enables `-platform haiku` / auto-selection matching.
- **Risks:** Mis-typed key breaks plugin discovery.
- **Study notes:** Small but critical for runtime plugin resolution.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/main.cpp`
- **Purpose:** Factory entry for creating Haiku platform integration.
- **Important symbols/config:** `QHaikuIntegrationPlugin::create`, `"haiku"_L1` case-insensitive compare.
- **Dependencies:** `QPlatformIntegrationPlugin`, `QHaikuIntegration`.
- **Integration role:** Instantiates backend only when system name matches `haiku`.
- **Risks:** No fallback behavior beyond `nullptr`; caller must handle.
- **Study notes:** Standard Qt QPA plugin pattern.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/main.h`
- **Purpose:** Declares plugin class and metadata.
- **Important symbols/config:** `Q_PLUGIN_METADATA(... FILE "haiku.json")`.
- **Dependencies:** Qt plugin system (`qplatformintegrationplugin.h`).
- **Integration role:** Bridges compile-time class to runtime plugin registry.
- **Risks:** IID/JSON mismatch breaks loading.
- **Study notes:** Minimal declaration; behavior is in `main.cpp`.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuapplication.cpp`
- **Purpose:** Haiku `BApplication` subclass for app-level OS events.
- **Important symbols/config:** `QuitRequested()`, `RefsReceived(BMessage*)`.
- **Dependencies:** Haiku `BApplication/BMessage/BPath`, Qt `QWindowSystemInterface`, `QFileOpenEvent`.
- **Integration role:** Converts Haiku quit/open-file events into Qt event stream.
- **Risks:** File-open refs are posted asynchronously; ordering/race with startup possible.
- **Study notes:** Calls base `RefsReceived` after Qt event posting.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuapplication.h`
- **Purpose:** Interface for `QHaikuApplication`.
- **Important symbols/config:** Overrides `QuitRequested`, `RefsReceived`.
- **Dependencies:** Haiku `<Application.h>`.
- **Integration role:** Defines OS-to-Qt application event bridge surface.
- **Risks:** None beyond lifecycle coupling with Haiku app thread.
- **Study notes:** No `Q_OBJECT`; purely native subclass.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikubuffer.cpp`
- **Purpose:** Wraps Haiku `BBitmap` as Qt `QImage`.
- **Important symbols/config:** `QHaikuBuffer(BBitmap*)`, `image()`, `nativeBuffer()`.
- **Dependencies:** Haiku bitmap memory layout + Qt `QImage`.
- **Integration role:** Shared pixel buffer used by raster backing store.
- **Risks:** Width/height use `Bounds().right/bottom` (Haiku rects are inclusive), potential off-by-one sizing.
- **Study notes:** No ownership transfer logic; caller controls `BBitmap` lifetime.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikubuffer.h`
- **Purpose:** Declares lightweight native/Qt buffer adapter.
- **Important symbols/config:** `m_buffer`, `m_image`.
- **Dependencies:** Forward `BBitmap`, Qt `QImage`.
- **Integration role:** Reusable utility between rendering components.
- **Risks:** Dangling `QImage` data if native bitmap deleted first.
- **Study notes:** `rect()` delegates to `QImage::rect()`.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuclipboard.cpp`
- **Purpose:** Implements Qt clipboard on top of Haiku clipboard service.
- **Important symbols/config:** `mimeData`, `setMimeData`, watcher via `be_clipboard->StartWatching`.
- **Dependencies:** Qt `QPlatformClipboard/QMimeData`; Haiku `BClipboard/BMessage/BHandler`.
- **Integration role:** Syncs MIME payloads both directions and emits Qt clipboard change notifications.
- **Risks:** Raw byte handling for all formats; ownership semantics of `m_userMimeData` can be subtle; returns `0` not `nullptr` (style only).
- **Study notes:** Supports only `QClipboard::Clipboard` mode, no selection/find buffers.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuclipboard.h`
- **Purpose:** Clipboard adapter declaration + message handler.
- **Important symbols/config:** Dual inheritance `QPlatformClipboard` + `BHandler`.
- **Dependencies:** Guarded by `!QT_NO_CLIPBOARD`.
- **Integration role:** Receives native change notifications in `MessageReceived`.
- **Risks:** Compile-time feature guard must align with integration construction paths.
- **Study notes:** Keeps separate cached system/user `QMimeData`.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikucursor.cpp`
- **Purpose:** Maps Qt cursor shapes to Haiku system cursors.
- **Important symbols/config:** `m_cursorIds` initialization, `changeCursor`.
- **Dependencies:** Qt cursor API, Haiku `BCursor/BView`.
- **Integration role:** Per-window cursor updates via focused `BView`.
- **Risks:** `m_cursors` allocated `BCursor*` are never freed (leak); assumes one focused child view per window.
- **Study notes:** Locks looper around `SetViewCursor` for thread safety.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikucursor.h`
- **Purpose:** Cursor backend interface.
- **Important symbols/config:** `QHash<Qt::CursorShape, BCursorID>` and cached `BCursor*`.
- **Dependencies:** `QPlatformCursor`, Haiku cursor types.
- **Integration role:** Exposed through `QHaikuScreen::cursor()`.
- **Risks:** Missing destructor cleanup in current design.
- **Study notes:** `changeCursor` compiled out under `QT_NO_CURSOR`.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuintegration.cpp`
- **Purpose:** Core QPA integration bootstrap for Haiku.
- **Important symbols/config:** Spawns `QHaikuApplication` thread, creates `QHaikuScreen`, services/clipboard factories.
- **Dependencies:** Qt QPA interfaces, Haiku app/thread APIs.
- **Integration role:** Central object returned by plugin factory; wires windows, backing store, event dispatcher.
- **Risks:** Thread/lifecycle complexity (`be_app`, looper lock/unlock, shutdown ordering); clipboard object created unconditionally though API is feature-guarded in header.
- **Study notes:** Uses generic Unix event dispatcher (`createUnixEventDispatcher()`).

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuintegration.h`
- **Purpose:** Declares platform integration implementation.
- **Important symbols/config:** Overrides window/backingstore/event dispatcher/services/font DB.
- **Dependencies:** `QPlatformIntegration`.
- **Integration role:** Contract surface Qt GUI stack calls into.
- **Risks:** `m_services` lazy mutable pointer requires careful destruction (handled in cpp).
- **Study notes:** Clipboard method is conditionally declared.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikukeymapper.cpp`
- **Purpose:** Translates Haiku key scan codes to Qt key enums.
- **Important symbols/config:** `Haiku_ScanCodes`, `Haiku_ScanCodes_Numlock`, `translateKeyCode`.
- **Dependencies:** Qt key constants, Haiku scan code values.
- **Integration role:** Used by window/view key event bridge before emitting Qt key events.
- **Risks:** Static table appears to contain a likely typo (`Qt::Key_N` and `Qt::Key_M` both mapped to `0x51`), causing wrong key translation.
- **Study notes:** Table-driven linear scan; returns `0` when unknown.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikukeymapper.h`
- **Purpose:** Declares key translation utility.
- **Important symbols/config:** `static uint32 translateKeyCode(uint32, bool)`.
- **Dependencies:** Haiku `uint32` typedef and Qt namespace keys.
- **Integration role:** Helper with no instance state.
- **Risks:** Constructor declared but unnecessary for static-only usage.
- **Study notes:** Keep table and header synchronized when adding keys.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikurasterbackingstore.cpp`
- **Purpose:** Raster backing store for software rendering path.
- **Important symbols/config:** `paintDevice`, `resize`, `flush`.
- **Dependencies:** Qt `QPlatformBackingStore`, Haiku `BBitmap/BView`, `QHaikuBuffer`.
- **Integration role:** Provides `QPaintDevice` for QWidget/QWindow raster painting and blits to native view.
- **Risks:** `BRect(0,0,w,h)` may allocate one extra pixel due to inclusive coords; `flush` ignores dirty region/offset (always full draw).
- **Study notes:** Lock/unlock around `DrawBitmap` done in `flush`.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikurasterbackingstore.h`
- **Purpose:** Declares raster backing store class.
- **Important symbols/config:** Keeps native bitmap + wrapped `QHaikuBuffer`.
- **Dependencies:** Qt backing store API.
- **Integration role:** Instantiated by `QHaikuIntegration::createPlatformBackingStore`.
- **Risks:** Header guard name (`QHAIKURASTERWINDOWSURFACE_H`) is legacy/misaligned naming.
- **Study notes:** Buffer size tracked to avoid unnecessary reallocations.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikurasterwindow.cpp`
- **Purpose:** Native view proxy + raster window event bridge.
- **Important symbols/config:** `HaikuViewProxy` emits Qt-friendly signals for mouse/wheel/key/enter/leave/draw.
- **Dependencies:** Haiku `BView/BWindow/BMessage`, Qt event/meta-type system, `QHaikuKeyMapper`.
- **Integration role:** Converts low-level Haiku input and expose notifications into `QWindowSystemInterface` calls via `QHaikuWindow` slots.
- **Risks:** Modifier mapping intentionally remaps Haiku control/command to Qt Alt/Control; easy source of shortcut mismatches; heavy signal churn on mouse move.
- **Study notes:** Uses `CurrentMessage()` for key parsing; wheel deltas scaled by `-120` to Qt convention.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikurasterwindow.h`
- **Purpose:** Declarations for `HaikuViewProxy` and `QHaikuRasterWindow`.
- **Important symbols/config:** Signal signatures mirror Qt event payloads.
- **Dependencies:** Qt QObject/signals + Haiku `BView`.
- **Integration role:** Typed boundary between native callbacks and QPA window implementation.
- **Risks:** Multiple inheritance (`QObject`, `BView`) requires careful lifetime handling (done in cpp).
- **Study notes:** `nativeViewHandle()` exposes `BView*` to backing store.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuscreen.cpp`
- **Purpose:** Screen abstraction (geometry/depth/format/cursor/screenshot).
- **Important symbols/config:** `grabWindow`, `geometry`, `depth`, `format`, `cursor`.
- **Dependencies:** Haiku `BScreen/BBitmap/BWindow`, Qt pixmap/image APIs, `QHaikuUtils`.
- **Integration role:** Registered once in integration startup to represent main display.
- **Risks:** Potential off-by-one conversions between `BRect` and Qt sizes; screenshot path copies full screen then crops (costly).
- **Study notes:** Only main screen (`B_MAIN_SCREEN_ID`) is modeled.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuscreen.h`
- **Purpose:** Declares platform screen implementation.
- **Important symbols/config:** Holds `BScreen*` and `QHaikuCursor*`.
- **Dependencies:** `QPlatformScreen`.
- **Integration role:** Exposes display properties and cursor backend.
- **Risks:** Single-screen model may limit multi-monitor behavior.
- **Study notes:** Destructor owns both members.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuservices.cpp`
- **Purpose:** Implements `QDesktopServices`-style URL/document launching.
- **Important symbols/config:** `openUrl`, `openDocument`, `desktopEnvironment`.
- **Dependencies:** Qt MIME DB + URL/file utilities; Haiku `be_roster`.
- **Integration role:** Enables platform-specific open-with-default-app behavior.
- **Risks:** `openUrl` depends on MIME resolution from URL string; nonstandard schemes may fail.
- **Study notes:** Returns `"Haiku"` for DE identifier.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuservices.h`
- **Purpose:** Services adapter interface.
- **Important symbols/config:** Overrides URL/document open methods.
- **Dependencies:** `QPlatformServices`.
- **Integration role:** Lazily created by `QHaikuIntegration::services()`.
- **Risks:** None notable in header.
- **Study notes:** Very small class; behavior fully in cpp.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuutils.cpp`
- **Purpose:** Conversion helpers between Qt image formats and Haiku color spaces.
- **Important symbols/config:** `imageFormatToColorSpace`, `colorSpaceToImageFormat`.
- **Dependencies:** Qt `QImage::Format`, Haiku `color_space`.
- **Integration role:** Shared by screen capture/rendering code to keep pixel format mapping centralized.
- **Risks:** Unsupported formats trigger `Q_ASSERT(false)` plus warning; debug abort risk if new formats appear.
- **Study notes:** Mapping is symmetric for supported subset.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuutils.h`
- **Purpose:** Declares format/color-space conversion API.
- **Important symbols/config:** `namespace QHaikuUtils`.
- **Dependencies:** Qt `QImage`, Haiku `GraphicsDefs.h`.
- **Integration role:** Utility boundary used across plugin components.
- **Risks:** Adding formats requires updating both conversion directions.
- **Study notes:** Pure functions, no state.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuwindow.cpp`
- **Purpose:** Core native window wrapper mapping Haiku window lifecycle/events/flags to Qt.
- **Important symbols/config:** `HaikuWindowProxy` callbacks/signals; `QHaikuWindow` overrides for geometry/visibility/state/flags/title/size hints.
- **Dependencies:** Qt `QPlatformWindow` + `QWindowSystemInterface`; Haiku `BWindow` API.
- **Integration role:** Fundamental windowing layer used by raster window subclass and event dispatch.
- **Risks:** Frequent cross-thread native calls require looper safety discipline; state sync around zoom/minimize can drift if external changes are missed.
- **Study notes:** `QuitRequested` returns `false` to keep ownership with Qt side and avoid native self-destruction surprises.

### `sources/desktop/qtbase/src/plugins/platforms/haiku/qhaikuwindow.h`
- **Purpose:** Declarations for native window proxy and QPA window class.
- **Important symbols/config:** Slot set for all translated events (`haikuMouseEvent`, `haikuKeyEvent`, etc.); stored `m_windowState`.
- **Dependencies:** `QPlatformWindow`, Haiku `BWindow`.
- **Integration role:** Defines event/state translation contract used by `qhaikurasterwindow.cpp`.
- **Risks:** Two-level event forwarding (proxy signals -> slots -> `QWindowSystemInterface`) increases complexity.
- **Study notes:** `QHaikuWindow` inherits `QObject` + `QPlatformWindow` to use Qt signal/slot plumbing directly.


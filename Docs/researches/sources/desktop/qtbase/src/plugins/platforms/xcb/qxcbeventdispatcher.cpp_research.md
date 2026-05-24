# Research: sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbeventdispatcher.cpp

Source group: `group-014637-66d3d23f090b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbconnection_xi2.cpp`
- **Purpose:** Core XI2 input backend for XCB: device discovery, registration, per-window event selection, and runtime handling for mouse/touch/tablet/scroll/gesture events.
- **Important symbols/configuration:** `xi2SetupDevices()`, `xi2SetupSlavePointerDevice()`, `populateTouchDevices()`, `xi2HandleEvent()`, `xi2ProcessTouch()`, `xi2HandleScrollEvent()`, `xi2SetMouseGrabEnabled()`. Feature gates: `QT_CONFIG(tabletevent)`, `QT_CONFIG(gestures)`, XI version checks (`isAtLeastXI22()`, `isAtLeastXI24()`).
- **Dependencies:** XInput2 (`xcb/xinput.h`), Qt input abstractions (`QPointingDevice`, `QInputDevicePrivate`), platform bridge (`QWindowSystemInterface`), XCB window/screen/keyboard classes.
- **Integration role:** Converts raw XI2 protocol events and device metadata into Qt device objects and high-level Qt events; keeps Qt’s input device registry synchronized with X server hierarchy changes.
- **Risks:** Heavy heuristic paths (tablet detection by names/tool IDs), multiple device-type fallbacks, complex valuator normalization; easy to regress seat/device mapping. Touch/move-resize paths are stateful and sensitive to ordering. Potential arithmetic inconsistency in touchpad end-path Y delta formula deserves verification.
- **Study notes:** Read in this order: event-mask setup -> device enumeration -> `xi2HandleEvent()` dispatch -> touch/tablet/scroll specializations. Keep an eye on `m_touchDevices`, `m_xiMasterPointerIds`, `m_xiSlavePointerIds`, and grab-related branches.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbcursor.cpp`
- **Purpose:** Cursor management on X11/XCB: cursor shape resolution, theme lookup, bitmap/pixmap cursor creation, per-window cursor updates, pointer query/warp.
- **Important symbols/configuration:** `QXcbCursor::changeCursor()`, `createFontCursor()`, `createNonStandardCursor()`, `createBitmapCursor()`, `updateContext()`, static cursor name tables and bitmap data arrays.
- **Dependencies:** `xcb-cursor`, `xfixes`, optional Xlib cursorfont constants, Qt theme hints (`QPlatformTheme`), `QXcbImage` helpers for pixmap/ARGB cursor paths.
- **Integration role:** Implements `QPlatformCursor` for XCB plugin and maps Qt cursor shapes to theme names/X11 glyphs/fallback bitmaps with caching.
- **Risks:** Mapping table is explicitly incomplete (`QTBUG-71423` note), fallback behavior varies by server/extensions, resource lifecycle relies on correct cache ownership and callback deregistration.
- **Study notes:** Focus on resolution order: theme name -> custom bitmap fallback -> glyph fallback; also how GTK cursor theme changes invalidate cache/context.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbcursor.h`
- **Purpose:** Declares cursor backend class and cache key types.
- **Important symbols/configuration:** `QXcbCursorCacheKey`, `qHash(...)`, `QXcbCursor` methods (`changeCursor`, `pos`, `setPos`, `updateContext`, `xcbCursor`), `CachedCursor` RAII wrapper.
- **Dependencies:** `QPlatformCursor`, `QXcbScreen`, `xcb_cursor_context_t`, Qt cache/hash containers.
- **Integration role:** Public-facing plugin interface for cursor operations used by windows and drag/drop code.
- **Risks:** Hash only uses shape/bitmap/mask (not hotspot hash field), so equality disambiguates collisions; correctness depends on `operator==`.
- **Study notes:** Useful for understanding cursor reuse semantics and cursor object lifetime rules.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbcursorfont.h`
- **Purpose:** Local fallback copy of X11 cursor glyph ID constants when Xlib header is unavailable.
- **Important symbols/configuration:** `XC_*` glyph numeric macros.
- **Dependencies:** None beyond preprocessor use in cursor creation.
- **Integration role:** Keeps cursor glyph fallback working in non-`xcb_xlib` builds.
- **Risks:** Constant drift if upstream X11 definitions ever changed (unlikely).
- **Study notes:** Pure compatibility shim; no runtime logic.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbdrag.cpp`
- **Purpose:** XDND protocol implementation for both drag source and drop target behavior over X11.
- **Important symbols/configuration:** `QXcbDrag::startDrag/move/drop/endDrag/cancel`, `handleEnter/Position/Leave/Drop/Status/Finished`, selection transfer in `handleSelectionRequest`, `QXcbDropData`.
- **Dependencies:** XCB atoms/properties/client messages, clipboard selection machinery (`QXcbClipboard`), MIME conversion (`QXcbMime`), Qt drag interfaces (`QBasicDrag`, `QWindowSystemInterface`).
- **Integration role:** Bridges Qt drag-and-drop API to XDND wire protocol including action negotiation, target discovery/proxy handling, and delayed data transfer.
- **Risks:** Protocol/state machine complexity, timestamp-based transaction matching, external-client timeouts, non-compliant environments (explicit Unity workaround), shape-aware hit-testing corner cases.
- **Study notes:** Trace protocol lifecycle: `XdndEnter -> XdndPosition/XdndStatus loop -> XdndDrop -> XdndFinished`; then read selection request path for actual payload retrieval.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbdrag.h`
- **Purpose:** Declares XCB drag manager class, state, and protocol handlers.
- **Important symbols/configuration:** transaction tracking struct, timeout (`XdndDropTransactionTimeout`), target/proxy fields, `findXdndAwareTarget`, conversion helpers (`toDropAction`, `toXdndAction`).
- **Dependencies:** `QPlatformDrag`, `QBasicDrag`, `QXcbWindowEventListener`, XCB event structs.
- **Integration role:** Central state holder for ongoing source/target drag sessions in plugin.
- **Risks:** Many mutable flags (`waiting_for_status`, `dropped`, `canceled`) and multi-window/proxy state can desynchronize if message ordering is unexpected.
- **Study notes:** Use header as map to understand which methods handle source-side vs target-side events.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbeventdispatcher.cpp`
- **Purpose:** Integrates XCB event pumping into Qt event dispatchers (UNIX and optional GLib).
- **Important symbols/configuration:** `QXcbUnixEventDispatcher::processEvents`, GLib `GSource` callbacks (`prepare/check/dispatch`), `QXcbEventDispatcher::createEventDispatcher`.
- **Dependencies:** Qt core dispatchers, `QXcbConnection::processXcbEvents`, `QWindowSystemInterface`.
- **Integration role:** Ensures XCB events are processed in main loop and forwarded to Qt window system event delivery.
- **Risks:** Duplicate/ordering assumptions around explicit `sendWindowSystemEvents` workaround comments; GLib wake-up logic tied to private dispatcher state.
- **Study notes:** Compare UNIX vs GLib path to understand where XCB processing is scheduled.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbeventdispatcher.h`
- **Purpose:** Declarations for XCB-specific event dispatcher wrappers.
- **Important symbols/configuration:** `QXcbUnixEventDispatcher`, `QXcbGlibEventDispatcher`, private class for GLib variant, factory `QXcbEventDispatcher`.
- **Dependencies:** `QEventDispatcherUNIX`, optional `QEventDispatcherGlib`, `glib.h`.
- **Integration role:** Type-level separation so integration can pick GLib-aware or plain UNIX dispatcher at runtime.
- **Risks:** GLib path compiled conditionally; behavior divergence possible between builds.
- **Study notes:** Small but key for understanding event-loop coupling points.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbeventqueue.cpp`
- **Purpose:** Dedicated reader-thread queue for XCB events with lock-free-ish single-linked buffering and pooling.
- **Important symbols/configuration:** thread `run()`, `takeFirst()`, `flushBufferedEvents()`, `peekEventQueue()`, peeker ID cache, close-connection sentinel logic.
- **Dependencies:** `QThread`, atomics, condition variable/mutex, XCB wait/poll APIs, dispatcher wake-up.
- **Integration role:** Decouples blocking XCB event reads from main-thread processing while still supporting peeking/filtering semantics used by Qt/X11 APIs.
- **Risks:** Concurrency correctness is subtle (memory ordering, deferred node handling, peeker cache invalidation). Queue mutation during peeker callbacks is explicitly guarded but fragile.
- **Study notes:** Start with constructor comments (design rationale), then follow producer (`run`) vs consumer (`takeFirst/peek`) invariants.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbeventqueue.h`
- **Purpose:** Declares event-node structure and queue APIs, including generic peeking modes.
- **Important symbols/configuration:** `QXcbEventNode`, `PeekOption` enum (`PeekConsumeMatch*`, `PeekFromCachedIndex`), templated `peek()`.
- **Dependencies:** Qt threading/sync types, XCB event structs, atomics.
- **Integration role:** Public/internal interface consumed by connection/event-processing layers and external X11Extras-style peeking.
- **Risks:** `PeekOption` values are numeric alternatives (not bit flags) despite `Q_DECLARE_FLAGS`; callers must use intended modes carefully.
- **Study notes:** Read alongside `.cpp` to align template behavior with queue invariants and caching rules.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbexport.h`
- **Purpose:** Export/import macro for XCB plugin symbols.
- **Important symbols/configuration:** `Q_XCB_EXPORT` based on `QT_BUILD_XCB_PLUGIN`.
- **Dependencies:** Qt global export macros.
- **Integration role:** Controls symbol visibility across plugin/shared library boundaries.
- **Risks:** Minimal; incorrect build define would break linkage ABI visibility.
- **Study notes:** Standard Qt module export pattern.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbimage.cpp`
- **Purpose:** XCB image/pixmap conversion utilities and ARGB cursor creation via XRender.
- **Important symbols/configuration:** `qt_xcb_imageFormatForVisual`, `qt_xcb_pixmapFromXPixmap`, `qt_xcb_XPixmapFromBitmap`, `qt_xcb_createCursorXRender`.
- **Dependencies:** XCB core/image/render/renderutil APIs, Qt image formats and endian helpers.
- **Integration role:** Shared low-level pixel format bridge used by cursor and other XCB rendering paths.
- **Risks:** Format detection is mask/endianness-sensitive; unsupported visuals degrade with warnings. Manual alpha fix-up and raw buffer handling must stay aligned with server format metadata.
- **Study notes:** Key to debug “wrong colors/channel order” and cursor pixmap issues on unusual visuals (e.g., 30-bit formats).

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbimage.h`
- **Purpose:** Declarations for XCB image/pixmap/cursor helper functions.
- **Important symbols/configuration:** API for format probing, pixmap extraction, bitmap upload, XRender cursor creation.
- **Dependencies:** `QXcbScreen`, `QImage`, `QPixmap`, `xcb_image`.
- **Integration role:** Utility header used by cursor/backend components for pixel transport.
- **Risks:** None beyond caller misuse of visual/depth parameters.
- **Study notes:** Small API surface; main logic is in `.cpp`.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbintegration.cpp`
- **Purpose:** Main QPA integration entry for XCB plugin: startup, capability reporting, platform object factories, theme/style/input/accessibility/service wiring.
- **Important symbols/configuration:** constructor arg parsing (`-display`, `-name`, `-nograb`, `-dograb`, `-visual`), `initialize()`, `createPlatformWindow`, `createEventDispatcher`, `drag()`, `styleHint()`, `wmClass()`.
- **Dependencies:** Most XCB plugin subsystems (`QXcbConnection`, screen/window/cursor/keyboard/drag/event queue), GL integrations (GLX/EGL), optional Vulkan/session/accessibility.
- **Integration role:** Top-level orchestrator that binds Qt GUI abstractions to concrete XCB implementations and runtime environment policies.
- **Risks:** Many conditional paths by build flags/env vars; startup failure path if connection unavailable; behavior toggles from debugger/env may surprise users.
- **Study notes:** Good entry point for architecture. Read ctor + `initialize()` first, then factory methods and style/theme plumbing.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbintegration.h`
- **Purpose:** Declares the XCB `QPlatformIntegration` implementation and exposed factory/capability methods.
- **Important symbols/configuration:** overridden creation APIs, capability checks, `connection()`, static `instance()`, optional native GL/EGL interfaces.
- **Dependencies:** Qt QPA interfaces, XCB types, optional GL/EGL/Vulkan/session/accessibility features.
- **Integration role:** Contract boundary between QtGui and XCB backend.
- **Risks:** Feature-flag permutations can change ABI surface and behavior.
- **Study notes:** Use as index for integration responsibilities before diving into cpp.

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbkeyboard.cpp`
- **Purpose:** Keyboard mapping and key event translation for XCB, with XKB-first path and core-protocol fallback.
- **Important symbols/configuration:** `updateKeymap()`, `keymapFromCore()`, `translateModifiers()`, `updateXKBState*()`, `handleKeyEvent()`, modifier mapping (`rmod_masks`, `vmod_masks`), auto-repeat detection via queue peek.
- **Dependencies:** xkbcommon/xkb-x11, XCB XKB and keysyms APIs, event queue for repeat inference, platform input context and window event delivery.
- **Integration role:** Converts native keycode/state into Qt key events/modifiers/text and keeps keymap/modifier state synced with server.
- **Risks:** Core fallback keymap synthesis is complex and potentially layout-edge-case prone; modifier conflict resolution (Meta/Super/Hyper) can vary across environments; synthetic events need careful state isolation.
- **Study notes:** Follow two tracks separately: keymap construction/synchronization, then per-event translation path (`handleKeyPress/Release -> handleKeyEvent`).

## `sources/desktop/qtbase/src/plugins/platforms/xcb/qxcbkeyboard.h`
- **Purpose:** Declares keyboard backend class, XKB state/keymap holders, and translation/update APIs.
- **Important symbols/configuration:** `KeysymModifierMap`, state update methods, modifier mask structures, `coreDeviceId()`, event handlers.
- **Dependencies:** `QPlatformKeyMapper`, xkbcommon, xcb keysyms/xkb headers.
- **Integration role:** Defines keyboard service interface used by connection/input dispatch code.
- **Risks:** Internal state fields (`m_config`, repeat fields, modifier masks) must stay consistent with update sequence.
- **Study notes:** Best read with cpp to map private state to update/event pathways.


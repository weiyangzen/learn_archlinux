# Research: sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxabstractvirtualkeyboard.cpp

Source group: `group-014595-94a70b693d91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/CMakeLists.txt`
- Purpose: Build definition for the QNX QPA platform plugin (`qqnx`).
- Important symbols/configuration: `qt_internal_add_plugin(QQnxIntegrationPlugin)`, conditional `qt_internal_extend_target(...)` blocks for `QT_FEATURE_egl`, `QT_FEATURE_qqnx_pps`, `QT_FEATURE_clipboard`, `QT_FEATURE_qqnx_imf`, `QT_FEATURE_vulkan`, `lgmon`.
- Dependencies: Qt Core/Gui public+private, QNX `screen`, optional `EGL::EGL`, `PPS::PPS`, `lgmon`.
- Integration role: Assembles feature-gated source set and link graph that determines runtime capabilities.
- Risks: Feature mismatch at build time can silently remove subsystems (IMF/PPS/Vulkan/clipboard); `NO_PCH_SOURCES` hints legacy code paths.
- Study notes: Treat this file as the capability matrix for the plugin.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/main.cpp`
- Purpose: Plugin factory entrypoint creating QNX integration instance.
- Important symbols/configuration: `QQnxIntegrationPlugin::create`, system key check `"qnx"_L1`, `qqnxLgmonInit()`.
- Dependencies: `QQnxIntegration`, optional lgmon shim.
- Integration role: Decides whether this plugin handles requested platform name.
- Risks: Returns `0` for non-qnx keys; startup hooks only run on exact match.
- Study notes: Minimal dispatch point, good first breakpoint for plugin load issues.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/main.h`
- Purpose: Declares Qt plugin class for QPA integration.
- Important symbols/configuration: `Q_PLUGIN_METADATA(... FILE "qnx.json")`, override `create(...)`.
- Dependencies: `QPlatformIntegrationPlugin`.
- Integration role: Exposes plugin metadata and factory to Qt plugin loader.
- Risks: Metadata/file mismatch breaks platform discovery.
- Study notes: Confirms plugin IID and metadata source.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qnx.json`
- Purpose: Plugin key metadata.
- Important symbols/configuration: `"Keys": ["qnx"]`.
- Dependencies: Consumed by Qt plugin system.
- Integration role: Maps `-platform qnx` style selection to this plugin.
- Risks: Wrong key string means plugin never selected.
- Study notes: Keep in sync with `main.cpp` system name compare.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxabstractcover.h`
- Purpose: Small interface for cover-window update behavior.
- Important symbols/configuration: pure virtual `updateCover()`.
- Dependencies: None beyond C++ base class semantics.
- Integration role: Contract for cover-specific implementations elsewhere.
- Risks: No ownership/threading semantics in interface.
- Study notes: Marker abstraction; search implementers for runtime behavior.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxabstractnavigator.cpp`
- Purpose: Shared URL invocation logic for navigator backends.
- Important symbols/configuration: `invokeUrl`, logging category `lcQpaQnxNavigator`.
- Dependencies: `QUrl`, virtual `requestInvokeUrl(QByteArray)`.
- Integration role: Validates URL then delegates protocol-specific send.
- Risks: Uses `toString().toUtf8()` intentionally (not encoded) for scheme compatibility.
- Study notes: Key place explaining camera-style URL handling rationale.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxabstractnavigator.h`
- Purpose: Abstract navigator service wrapper.
- Important symbols/configuration: `invokeUrl`, pure virtual `requestInvokeUrl`.
- Dependencies: `QObject`, logging category declaration.
- Integration role: Uniform interface for PPS-based navigator implementations.
- Risks: Backend errors only reflected as bool; limited error detail.
- Study notes: Useful seam for mocking navigator behavior.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxabstractvirtualkeyboard.cpp`
- Purpose: Base state machine for virtual keyboard visibility/mode/locale.
- Important symbols/configuration: mode selection from `Qt::InputMethodHints`, `qtEnterKeyTypeToQnx`, signal emission rules.
- Dependencies: Qt input hints, `QLocale`.
- Integration role: Common logic reused by concrete keyboard backend (PPS).
- Risks: Height/visibility coupling can produce subtle UI geometry timing effects.
- Study notes: Understand this before debugging input panel sizing.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxabstractvirtualkeyboard.h`
- Purpose: Abstract virtual keyboard interface and enums.
- Important symbols/configuration: `KeyboardMode`, `EnterKeyType`, pure virtual `showKeyboard/hideKeyboard/applyKeyboardOptions`.
- Dependencies: `QObject`, `QLocale`.
- Integration role: Contract between input context and keyboard transport layer.
- Risks: Enum mapping drift vs platform protocol strings.
- Study notes: Central type bridge between Qt IM hints and QNX keyboard options.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxbuffer.cpp`
- Purpose: Wraps `screen_buffer_t` and exposes `QImage` view plus cache invalidation.
- Important symbols/configuration: screen format -> `QImage::Format` mapping, `msync(...MS_INVALIDATE|MS_CACHE_ONLY)`.
- Dependencies: QNX screen APIs, POSIX `msync`.
- Integration role: Core pixel buffer object for raster window rendering/blits.
- Risks: Unsupported format and null pointers are fatal; strict failure policy.
- Study notes: Critical for understanding raster pipeline memory coherency.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxbuffer.h`
- Purpose: Buffer wrapper declaration.
- Important symbols/configuration: `nativeBuffer()`, `image()`, `invalidateInCache()`.
- Dependencies: `QImage`, `screen/screen.h`.
- Integration role: Shared type across raster classes.
- Risks: Shallow copies of image wrapper around external memory.
- Study notes: Lifetime tied to underlying screen buffer ownership.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxbuttoneventnotifier.cpp`
- Purpose: Reads hardware button states from PPS and injects Qt key events.
- Important symbols/configuration: PPS path `/pps/system/buttons/status`, `parsePPS`, mapping to `Qt::Key_VolumeUp/Down/Play/PowerDown`.
- Dependencies: PPS file IO, `QSocketNotifier`, `QWindowSystemInterface`.
- Integration role: Bridges platform hardware buttons into Qt input stream.
- Risks: Parser is simple; malformed/unexpected fields may be ignored; global focus-window targeting.
- Study notes: Event edge detection is stateful (`m_state[]`), so startup state matters.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxbuttoneventnotifier.h`
- Purpose: Hardware button notifier API.
- Important symbols/configuration: `ButtonId`, `ButtonState`, `start()` slot.
- Dependencies: `QObject`, socket notifier forward-decl.
- Integration role: Owned by integration when PPS enabled.
- Risks: Fixed enum assumes specific button set.
- Study notes: Check `ButtonCount` and enum-key reflection when extending buttons.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxclipboard.cpp`
- Purpose: Filesystem-backed clipboard implementation for QNX desktop mode.
- Important symbols/configuration: `QQNX_CLIPBOARD` env + `.qnxclipboard` sentinel, format file mapping (`/` -> `@`), inner `MimeData`.
- Dependencies: `QPlatformClipboard`, file APIs, MIME/QImage conversion.
- Integration role: Provides clipboard for Qt apps where clipboard service directory exists.
- Risks: `clear()` deletes all files in target dir except sentinel; relies on env correctness.
- Study notes: Owner-change is simulated via queued `releaseOwnership()` due to API limits.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxclipboard.h`
- Purpose: Clipboard class declaration.
- Important symbols/configuration: overrides `mimeData`/`setMimeData`; helper read/write/has/clear methods.
- Dependencies: `QPlatformClipboard`, QtCore file/dir/logging.
- Integration role: Lazily instantiated by integration.
- Risks: Compiled out with `QT_NO_CLIPBOARD`.
- Study notes: Server availability gate (`m_serverAvailable`) controls all operations.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxcursor.cpp`
- Purpose: QNX cursor adapter (position tracking + optional native shape updates).
- Important symbols/configuration: env gate `QT_QPA_QNX_CUSTOM_CURSOR`, `mapQtCursorToScreenCursor`, session setup.
- Dependencies: QNX screen session APIs, `QPlatformCursor`.
- Integration role: Supplies cursor backend per screen.
- Risks: Native cursor change path can freeze input without BSP config (documented in code).
- Study notes: Feature intentionally opt-in; default path tracks position only.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxcursor.h`
- Purpose: Cursor backend declaration.
- Important symbols/configuration: overrides `changeCursor` (if enabled) and `setPos/pos`.
- Dependencies: `screen/screen.h`, QPA cursor API.
- Integration role: Attached to `QQnxScreen`.
- Risks: Session lifecycle tied to object; no explicit thread guards.
- Study notes: `m_customCursorEnabled` is environment-derived at construction.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxeglwindow.cpp`
- Purpose: OpenGL/EGL window specialization.
- Important symbols/configuration: surface recreation coordination (`m_newSurfaceRequested`, mutex), usage flags (`SCREEN_USAGE_OPENGL_ES2/ES3`), `pixelFormat()` from `QSurfaceFormat`.
- Dependencies: EGL, `QQnxGLContext`, `QQnxWindow`.
- Integration role: Manages native window buffers + EGLSurface lifecycle for GL rendering.
- Risks: Fatal exits on unsupported formats/types; resize races handled manually.
- Study notes: `ensureInitialized()` is the synchronization pivot for resize/surface recreation.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxeglwindow.h`
- Purpose: EGL window class declaration.
- Important symbols/configuration: `ensureInitialized`, `surface`, overridden `setGeometry`, `pixelFormat`, `resetBuffers`.
- Dependencies: `QQnxWindow`, EGL types, `QMutex`, `QAtomicInt`.
- Integration role: Platform window for `QSurface::OpenGLSurface`.
- Risks: Correctness depends on calling from GL context thread as documented.
- Study notes: Buffer-size request state is intentionally decoupled from immediate geometry.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxforeignwindow.cpp`
- Purpose: Wraps externally-created native windows as Qt platform windows.
- Important symbols/configuration: constructor taking existing `screen_window_t`, `isForeignWindow()`.
- Dependencies: `QQnxWindow`, QNX window property query.
- Integration role: Enables `QWindow::fromWinId` style interop.
- Risks: Limited control over external window lifecycle/properties.
- Study notes: Pixel format read dynamically from native window.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxforeignwindow.h`
- Purpose: Foreign window class declaration.
- Important symbols/configuration: overrides `isForeignWindow`, `pixelFormat`, no-op `resetBuffers`.
- Dependencies: `QQnxWindow`.
- Integration role: Distinct behavior branch in integration capability `ForeignWindows`.
- Risks: No buffer reset semantics for externally-owned buffers.
- Study notes: Minimal wrapper by design.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxglcontext.cpp`
- Purpose: QNX EGL platform OpenGL context implementation.
- Important symbols/configuration: `makeFlags()` toggles surfaceless support option; `eglSurfaceForPlatformSurface` ensures window init.
- Dependencies: `QEGLPlatformContext`, `QQnxIntegration`, `QQnxEglWindow`.
- Integration role: Context object used by Qt GL stack on QNX.
- Risks: Assumes `QPlatformSurface` is `QQnxEglWindow` via static cast.
- Study notes: Swap path notifies window posted state before `QEGLPlatformContext::swapBuffers`.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxglcontext.h`
- Purpose: GL context class declaration.
- Important symbols/configuration: overrides `makeCurrent`, `swapBuffers`, `doneCurrent`, `eglSurfaceForPlatformSurface`.
- Dependencies: Qt EGL private API.
- Integration role: Backend context type created by integration.
- Risks: Uses private Qt headers; sensitive to Qt internals changes.
- Study notes: Thin wrapper; most heavy lifting in base class.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxglobal.cpp`
- Purpose: Shared logging/error helper for screen API calls.
- Important symbols/configuration: `qScreenCheckError`, optional forced `screen_flush_context` via option.
- Dependencies: `QQnxIntegration` singleton, errno/strerror.
- Integration role: Centralizes warning/critical behavior for screen API results.
- Risks: Implicit flush in error-check macro path can affect performance/timing.
- Study notes: Used pervasively through `Q_SCREEN_CHECKERROR` macros.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxglobal.h`
- Purpose: Declares global logging category and screen error macros.
- Important symbols/configuration: `Q_SCREEN_CHECKERROR`, `Q_SCREEN_CRITICALERROR`.
- Dependencies: Qt logging, `qglobal.h`.
- Integration role: Common diagnostic surface for plugin.
- Risks: Macro usage can obscure control flow.
- Study notes: Read with `qqnxglobal.cpp` for semantics.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxinputcontext_imf.cpp`
- Purpose: Full IMF-backed input context with composition, session control, key forwarding, spell-check, and keyboard panel integration.
- Important symbols/configuration: dynamic `libinput_client.so.1` loading, `connection_interface_t ic_funcs` callbacks, `QQnxImfRequest` cross-thread dispatch, static global sessions/state.
- Dependencies: IMF headers/libs, Qt input method APIs, screen event filter path, virtual keyboard abstraction.
- Integration role: Handles advanced text input path when both `qqnx_imf` and PPS features are enabled.
- Risks: Complex cross-thread blocking calls, heavy static/global state, manual allocations for `spannable_string_t`, dynamic symbol loading failures.
- Study notes: Highest-complexity file in module; map lifecycle (`openSession`/`closeSession`/focus changes) first when debugging IM issues.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxinputcontext_imf.h`
- Purpose: IMF input context class declaration.
- Important symbols/configuration: inherits `QPlatformInputContext` + `QQnxScreenEventFilter`, highlight/spellcheck statics.
- Dependencies: IMF types, integration/keyboard classes.
- Integration role: Interface boundary used by integration and native interface hooks.
- Risks: Header declares methods not obviously defined in shown cpp (`onGetCursorCapsMode`, `onForceUpdate`) indicating potential dead/deferred API.
- Study notes: Important to trace which methods are callback-driven vs Qt event-driven.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxinputcontext_noimf.cpp`
- Purpose: Simplified non-IMF input context fallback.
- Important symbols/configuration: visibility/locale sync with virtual keyboard, focus handling based on `inputMethodAccepted()`.
- Dependencies: Qt input method APIs, `QQnxAbstractVirtualKeyboard`.
- Integration role: Provides software-keyboard behavior when IMF support is not built.
- Risks: `hasPhysicalKeyboard()` stub always false; limited event processing.
- Study notes: Good baseline path for isolating IMF-specific bugs.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxinputcontext_noimf.h`
- Purpose: Declaration for fallback input context.
- Important symbols/configuration: overrides core panel/locale/filter methods.
- Dependencies: `QPlatformInputContext`.
- Integration role: Alternate compile-time implementation.
- Risks: Different `handleKeyboardEvent` signature vs IMF filter interface highlights split responsibilities.
- Study notes: Compare with IMF header for capability deltas.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxintegration.cpp`
- Purpose: Main QNX platform integration implementation.
- Important symbols/configuration: option parsing (`no-fullscreen`, `flush-screen-context`, `rootwindow`, `disable-EGL_KHR_surfaceless_context`, `desktop`), screen context creation, display management, window/context/backingstore factories, lazy services/clipboard, event thread wiring.
- Dependencies: Nearly all module components + Qt private QPA internals + QNX screen/EGL/PPS features.
- Integration role: Central orchestrator for platform lifecycle and capability dispatch.
- Risks: Large constructor/destructor with many feature branches; singleton dependency; multiple async starts via queued invokes; fatal failures on key platform API calls.
- Study notes: Primary file for architecture understanding; read with header and CMake feature gates.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxintegration.h`
- Purpose: Integration class API and state declaration.
- Important symbols/configuration: `Options` bitflags, factory overrides, screen/window maps, optional feature members.
- Dependencies: QPA interfaces, screen/EGL types.
- Integration role: Defines plugin’s public platform surface to Qt.
- Risks: Friend/private coupling (`QQnxWindow`), many mutable lazily-created members.
- Study notes: Use as dependency map for subsystem ownership.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxkeytranslator.h`
- Purpose: Inline keycode translation helpers from QNX private-use codes to Qt keys/strings.
- Important symbols/configuration: `qtKeyForPrivateUseQnxKey`, `keyStringForPrivateUseQnxKey`, `isKeypadKey`.
- Dependencies: `<sys/keycodes.h>`, Qt key enums.
- Integration role: Used by screen event handler keyboard injection.
- Risks: Header-defined non-`static` functions can be ODR-sensitive depending on inclusion pattern.
- Study notes: Translation coverage is explicit; unknown keys fall back to `Qt::Key_unknown`.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxlgmon.cpp`
- Purpose: Defines global first-frame flag for lgmon integration.
- Important symbols/configuration: `bool qqnxLgmonFirstFrame = true`.
- Dependencies: lgmon header wrapper.
- Integration role: Supports “app ready” signaling on first non-cover frame.
- Risks: Global mutable state.
- Study notes: Only relevant when `QQNX_LGMON` build define enabled.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxlgmon.h`
- Purpose: Conditional lgmon hooks with no-op fallbacks.
- Important symbols/configuration: `qqnxLgmonInit`, `qqnxLgmonFramePosted`, `QQNX_LGMON` guards.
- Dependencies: optional `<lgmon.h>`.
- Integration role: Startup/perf instrumentation integration without hard dependency.
- Risks: Behavior silently absent when lgmon not linked.
- Study notes: Called from plugin creation and window-post paths.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxnativeinterface.cpp`
- Purpose: Exposes native resources/properties through Qt native interface API.
- Important symbols/configuration: resource keys (`vkSurface`, `windowGroup`, `screenContext`, `egldisplay`, `eglcontext`), settable property `qnxWindowGroup`, optional IMF function exports.
- Dependencies: integration, window/screen/vulkan/gl context classes.
- Integration role: Bridge for app/framework code needing platform handles.
- Risks: Returns raw pointers with lifetime assumptions; string-key API prone to typo misuse.
- Study notes: Check feature guards to know which resources exist at runtime.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxnativeinterface.h`
- Purpose: Native interface class declaration.
- Important symbols/configuration: overrides resource lookup methods and property setter.
- Dependencies: `QPlatformNativeInterface`.
- Integration role: Installed by integration as native API endpoint.
- Risks: No compile-time validation for resource key strings.
- Study notes: Key extension surface for platform-specific app integrations.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxnavigatoreventhandler.cpp`
- Purpose: Handles high-level navigator events and emits Qt signals/actions.
- Important symbols/configuration: orientation check/change, swipe down, exit, window group state signals.
- Dependencies: Qt core/app APIs.
- Integration role: Logic endpoint used by PPS notifier and connected screens.
- Risks: `handleOrientationCheck` always accepts orientation.
- Study notes: Keeps policy decisions separate from PPS parsing/IO.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxnavigatoreventhandler.h`
- Purpose: Navigator event handler API.
- Important symbols/configuration: signal set (`rotationChanged`, window-group state, `swipeDown`).
- Dependencies: `QObject`.
- Integration role: Signal hub between notifier and screen/integration.
- Risks: No backpressure/error channel.
- Study notes: Simple event contract.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxnavigatoreventnotifier.cpp`
- Purpose: Reads navigator PPS control events and routes them to handler; sends replies.
- Important symbols/configuration: path `/pps/services/navigator/control`, `parsePPS`, `replyPPS`, message handling (`orientationCheck`, `orientation`, `SWIPE_DOWN`, `exit`, active/inactive).
- Dependencies: PPS-like file descriptor IO, `QSocketNotifier`.
- Integration role: Async navigator event ingress.
- Risks: Unrecognized PPS attributes/messages can `qFatal`; strict parser.
- Study notes: Distinct from `QQnxNavigatorPps` (request/response client path).

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxnavigatoreventnotifier.h`
- Purpose: Notifier declaration.
- Important symbols/configuration: `start()` slot, internal parser/reply helpers.
- Dependencies: QObject, socket notifier.
- Integration role: Owned by integration when PPS enabled.
- Risks: Manual fd lifecycle.
- Study notes: One instance per integration.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxnavigatorpps.cpp`
- Purpose: Navigator command client implementation (invoke URLs via PPS).
- Important symbols/configuration: `requestInvokeUrl`, `sendPpsMessage`, synchronous read loop until response.
- Dependencies: `QQnxAbstractNavigator`, safe unix IO wrappers.
- Integration role: Backend for `QPlatformServices::openUrl/openDocument`.
- Risks: Blocking round-trip per request; parser fatal on invalid object header.
- Study notes: Couples service calls to PPS responsiveness.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxnavigatorpps.h`
- Purpose: PPS navigator backend declaration.
- Important symbols/configuration: private `openPpsConnection`, `parsePPS`.
- Dependencies: abstract navigator base, `QHash`.
- Integration role: Concrete navigator selected when `qqnx_pps` enabled.
- Risks: Single fd shared across invocations.
- Study notes: Straightforward request/reply adapter.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxrasterbackingstore.cpp`
- Purpose: Raster backing store implementation and posting/scroll strategy.
- Important symbols/configuration: deferred resize (`m_requestedSize`), `m_needsPosting`, optional incremental update path, high-DPI native pixel conversion.
- Dependencies: `QQnxRasterWindow`, `QQnxScreen`, QPA backing store APIs.
- Integration role: Paint device and flush bridge for raster surfaces.
- Risks: Complex scroll/post interplay can cause stale regions if state mishandled.
- Study notes: Read with `QQnxRasterWindow::post` for complete double-buffer logic.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxrasterbackingstore.h`
- Purpose: Raster backing store declaration.
- Important symbols/configuration: overrides `paintDevice/flush/resize/scroll/beginPaint/endPaint`.
- Dependencies: QPA backing store API.
- Integration role: Factory target for raster windows.
- Risks: Internal flags (`m_needsPosting`, `m_scrolled`) are correctness-critical.
- Study notes: Lightweight API; behavior in cpp.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxrasterwindow.cpp`
- Purpose: Raster window with screen render-buffer management and posting.
- Important symbols/configuration: double-buffer bookkeeping (`m_currentBufferIndex`, `m_previousBufferIndex`), `renderBuffer()`, `post()`, `blitPreviousToCurrent`.
- Dependencies: `QQnxWindow`, `QQnxBuffer`, screen blit/post APIs.
- Integration role: Native window backend for raster `QWindow`.
- Risks: Rendering correctness depends on dirty/scrolled region accounting; fatal on key screen failures.
- Study notes: Core of software rendering path performance behavior.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxrasterwindow.h`
- Purpose: Raster window declaration.
- Important symbols/configuration: buffer accessors, post/scroll APIs, buffer adjust/reset hooks.
- Dependencies: QQnx base classes.
- Integration role: Created by integration for raster surface type.
- Risks: Exposes low-level operations to backing store; tight coupling.
- Study notes: `MAX_BUFFER_COUNT` comes from base/window context.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxscreen.cpp`
- Purpose: QPlatformScreen implementation with geometry/orientation/window hierarchy/foreign-window tracking.
- Important symbols/configuration: physical size fallback logic (`QQNX_PHYSICAL_SCREEN_SIZE` env), rotation handling, overlay/underlay z-ordering, `grabWindow`, keyboard-height adjusted available geometry.
- Dependencies: QNX screen APIs, `QQnxWindow`, cursor, window system interface.
- Integration role: Represents each display and mediates per-screen window behavior.
- Risks: Large mutable state and legacy `Q_FOREACH`; privileged `grabWindow` path and multi-display edge cases.
- Study notes: Important for orientation bugs, z-order issues, and foreign overlay behavior.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxscreen.h`
- Purpose: Screen class declaration.
- Important symbols/configuration: geometry/orientation APIs, window hierarchy methods, foreign window signals.
- Dependencies: `QPlatformScreen`, `QQnxWindow`, screen constants compatibility shims.
- Integration role: Public platform-screen object used by Qt GUI.
- Risks: Header contains pre-1.0 screen compatibility defines that can affect behavior.
- Study notes: Good index of all screen responsibilities.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxscreeneventfilter.h`
- Purpose: Interface for keyboard-event interception from screen event handler.
- Important symbols/configuration: pure virtual `handleKeyboardEvent(..., sequenceId)`.
- Dependencies: None besides Qt namespace macros.
- Integration role: Allows IMF input context to intercept/consume keyboard events.
- Risks: Contract is narrow (keyboard only), so other event types bypass filter chain.
- Study notes: Key extension point for IME preprocessing.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxscreeneventhandler.cpp`
- Purpose: Main translator from QNX screen events to Qt window-system events.
- Important symbols/configuration: handlers for touch/mouse/keyboard/create/close/display/property/manager events, device registration, key translation utilities, event-thread processing loop.
- Dependencies: integration, screen/window classes, key translator, `QWindowSystemInterface`.
- Integration role: Central runtime event pump on GUI thread.
- Risks: High complexity and statefulness (last mouse window/buttons, touch arrays per screen); many platform assumptions and manual conversions.
- Study notes: Primary file for input/activation/focus anomalies.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxscreeneventhandler.h`
- Purpose: Event handler declaration.
- Important symbols/configuration: `addScreenEventFilter`, `injectKeyboardEvent`, `setScreenEventThread`, slots for event processing.
- Dependencies: QPA event interfaces, QNX screen types.
- Integration role: Bridges event thread pulses to Qt input/window events.
- Risks: Internal arrays sized by `MaximumTouchPoints`; must stay consistent with runtime use.
- Study notes: Read with cpp to map event ownership and state fields.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxscreeneventthread.cpp`
- Purpose: Dedicated thread receiving QNX pulses for screen and post-update notifications.
- Important symbols/configuration: channel/connection creation, pulse codes (`c_screenCode`, `c_armCode`, `c_quitCode`, `c_postCode`), `registerUpdateNotification`.
- Dependencies: QNX Neutrino messaging (`MsgReceive`, pulses), screen notify APIs.
- Integration role: Decouples low-level event signaling from GUI-thread event handling.
- Risks: Channel/registration failures are fatal at construction; pulse protocol correctness critical.
- Study notes: Understand `armEventsPending()` handshake when debugging missed events.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxscreeneventthread.h`
- Purpose: Event thread declaration.
- Important symbols/configuration: signals `eventsPending`, `postEventReceived`; update notification APIs.
- Dependencies: `QThread`, screen types, signal structs.
- Integration role: Async event source owned by integration.
- Risks: Stores raw `sigevent` map keyed by window handles.
- Study notes: Lifecycle ends via explicit pulse-based `shutdown()`.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxscreentraits.h`
- Purpose: Template traits mapping screen object types to property names and destroy routines.
- Important symbols/configuration: specializations for context/device/display/group/pixmap/session/stream/window.
- Dependencies: screen API.
- Integration role: Utility for generic close-event cleanup in event handler.
- Risks: Missing specialization for new object types would skip cleanup.
- Study notes: Small but important for resource release correctness.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxservices.cpp`
- Purpose: QPlatformServices implementation delegating URL/document opens to navigator.
- Important symbols/configuration: `openUrl`, `openDocument`, internal `navigatorInvoke`.
- Dependencies: `QQnxAbstractNavigator`.
- Integration role: Platform services facade exposed via integration.
- Risks: No fallback when navigator unavailable.
- Study notes: Very thin wrapper; behavior mostly in navigator backend.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxservices.h`
- Purpose: Services class declaration.
- Important symbols/configuration: overrides for URL/document open.
- Dependencies: `QPlatformServices`.
- Integration role: Lazily created by integration.
- Risks: Assumes navigator pointer remains valid for object lifetime.
- Study notes: Straightforward delegation object.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxvirtualkeyboardpps.cpp`
- Purpose: PPS-backed virtual keyboard transport implementation.
- Important symbols/configuration: path `/pps/services/input/control`, encoder/decoder setup, `show/hide/options/info` message handling, keyboard mode/enter-key string mapping.
- Dependencies: `sys/pps.h`, socket notifier, abstract virtual keyboard base.
- Integration role: Concrete keyboard backend used with PPS feature.
- Risks: Reconnect-on-read errors, strict buffer sizing, protocol parsing assumptions.
- Study notes: `applyKeyboardOptions()` runs before each show because hide resets options on platform side.

### `sources/desktop/qtbase/src/plugins/platforms/qnx/qqnxvirtualkeyboardpps.h`
- Purpose: Declaration of PPS virtual keyboard class.
- Important symbols/configuration: overrides `showKeyboard/hideKeyboard/applyKeyboardOptions`; slots `start` and `ppsDataReady`.
- Dependencies: abstract keyboard + PPS types.
- Integration role: Instantiated by integration when no external QPA input context is provided.
- Risks: Manual resource cleanup for fd and pps encoder/decoder buffers.
- Study notes: Protocol formatting helpers (`keyboardModeStr`, `enterKeyTypeStr`) are key for feature compatibility.


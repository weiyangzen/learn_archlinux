# Research: sources/desktop/qtbase/src/plugins/platforms/vnc/qvncintegration.cpp

Source group: `group-014598-5b06979bcc7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/vnc/CMakeLists.txt`
- **Purpose:** Builds the Qt platform plugin `QVncIntegrationPlugin` (`qvnc`) under QPA `platforms`.
- **Important symbols/config:** `qt_internal_add_plugin`, `OUTPUT_NAME qvnc`, `PLUGIN_TYPE platforms`, `DEFAULT_IF "vnc" IN_LIST QT_QPA_PLATFORMS`, `QT_NO_FOREACH`.
- **Dependencies:** Core/Gui/Network plus private Qt internals (`CorePrivate`, `GuiPrivate`, `FbSupportPrivate`); optionally `InputSupportPrivate`.
- **Integration role:** Declares all VNC backend sources and links needed for runtime loading via `-platform vnc`.
- **Risks:** Heavy reliance on private Qt modules increases ABI/churn sensitivity between Qt versions.
- **Study notes:** `DEFAULT_IF` means this platform can be included in configured QPA set without explicit manual plugin wiring.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/vnc/main.cpp`
- **Purpose:** Plugin entrypoint/factory for QPA integration.
- **Important symbols/config:** `QVncIntegrationPlugin : QPlatformIntegrationPlugin`, `Q_PLUGIN_METADATA(... FILE "vnc.json")`, `create(system, paramList)`.
- **Dependencies:** `qplatformintegrationplugin.h`, `qvncintegration.h`, plugin metadata JSON.
- **Integration role:** Returns `new QVncIntegration(paramList)` only when platform key equals `"vnc"` (case-insensitive).
- **Risks:** Minimal; incorrect key/metadata mismatch would prevent plugin activation.
- **Study notes:** The plugin key path is split: runtime check here + static `vnc.json` keys.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/vnc/qvnc.cpp`
- **Purpose:** Core VNC protocol/server-side implementation pieces: dirty tracking, RFB message encode/decode helpers, raw framebuffer sending, cursor updates, server connection lifecycle.
- **Important symbols/config:**
  - Logging: `Q_LOGGING_CATEGORY(lcVnc, "qt.qpa.vnc")`.
  - Dirty tiles: `MAP_TILE_SIZE`-based `QVncDirtyMap` + `QVncDirtyMapOptimized<T>::setDirty`.
  - Env toggle: `QT_VNC_NO_COMPAREBUFFER` forces dirty marking.
  - RFB structs: `QRfbRect`, `QRfbPixelFormat`, `QRfbServerInit`, event parsers.
  - Encoder: `QRfbRawEncoder::write()`.
  - Server: `QVncServer` (`listen`, `newConnection`, `discardClient`, `setDirty`).
- **Dependencies:** Qt Network sockets/server, Qt GUI image/window/cursor, endian helpers, optional cursor feature.
- **Integration role:** Bridges screen image/dirty region to wire protocol, manages connected `QVncClient` objects and power state transitions.
- **Risks:**
  - Multiple `read()` calls assume full byte availability after initial checks; partial TCP reads can still be fragile.
  - No authentication logic here; server accepts connections directly.
  - Manual buffer management (`new[]/delete[]`) requires careful maintenance.
- **Study notes:** Raw encoding is actively used; hextile classes are declared elsewhere but not selected in this file’s active path.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/vnc/qvnc_p.h`
- **Purpose:** Internal header defining shared protocol/data/encoder/server primitives for VNC plugin.
- **Important symbols/config:** `QVncDirtyMap*`, `QRfb*` message classes, `QRfbEncoder` hierarchy (`Raw`, `Hextile` templates), `QVncClientCursor`, `QVncServer`.
- **Dependencies:** QtCore containers/logging, QPA cursor APIs, forward declarations for Qt network/socket classes.
- **Integration role:** Central contract used by `qvnc.cpp`, `qvncclient.cpp`, and `qvncscreen.cpp`.
- **Risks:** Private header with many low-level protocol fields; subtle layout/endian mistakes can break interoperability.
- **Study notes:** `MAP_TILE_SIZE=16` mirrors hextile semantics and underpins dirty map granularity.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/vnc/qvncclient.cpp`
- **Purpose:** Per-client VNC session state machine, handshake, capability negotiation, input event handling, and update scheduling.
- **Important symbols/config:**
  - States: `Protocol`, `Authentication`, `Init`, `Connected`.
  - Protocol versions detected: RFB 3.3/3.7/3.8; server banner hardcoded `RFB 003.003\n`.
  - Message handlers: `setPixelFormat`, `setEncodings`, `frameBufferUpdateRequest`, `keyEvent`, `pointerEvent`, `clientCutText`.
  - Update pump: `scheduleUpdate()` posts `QEvent::UpdateRequest`, `checkUpdate()` writes framebuffer/cursor.
  - Pixel pipeline: `convertPixels`, `pixelConversionNeeded`.
- **Dependencies:** `QVncServer`, RFB helper structs, Qt network, `QWindowSystemInterface` for injecting input.
- **Integration role:** Converts wire-level client requests into Qt input/events and serializes framebuffer updates back to socket.
- **Risks:**
  - Authentication effectively absent (`V3_3` path sends “no auth”).
  - `buttonState` is function-static in `pointerEvent` (shared across clients), potential multi-client interference.
  - Encoding negotiation sets feature flags but currently falls back to raw encoder if none instantiated.
- **Study notes:** Input events are routed with `nullptr` window target, relying on Qt’s global dispatch behavior.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/vnc/qvncclient.h`
- **Purpose:** Declaration of `QVncClient` session object and protocol enums/state.
- **Important symbols/config:** `ClientMsg` ids, `ClientState`, `ProtocolVersion`, support bitfields (`m_supportHextile`, `m_supportCursor`, etc.), dirty/update flags.
- **Dependencies:** QObject, `qvnc_p.h` protocol types.
- **Integration role:** Encapsulates one connected socket + encoder + negotiation and dispatch logic.
- **Risks:** Dense mutable state machine; correctness depends on strict transitions and buffer accounting.
- **Study notes:** `clientBytesPerPixel()` derives directly from negotiated pixel format (`bitsPerPixel/8`), used in encoders.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/vnc/qvncintegration.cpp`
- **Purpose:** Implements Qt platform integration layer for VNC backend.
- **Important symbols/config:**
  - Parses params: `port=(\d+)`, default `5900`.
  - Creates `QVncScreen` + `QVncServer`, wires `m_primaryScreen->vncServer`.
  - `initialize()` adds screen and sets up input context/native interface/device counts.
  - Capabilities: `ThreadedPixmaps=true`, `WindowManagement=false`, `RhiBasedRendering=false`.
- **Dependencies:** Qt generic Unix font/services/event dispatcher, QtFbSupport backing store/window/cursor, QPA input context/device manager.
- **Integration role:** Connects Qt GUI subsystem with framebuffer-based screen and network VNC server.
- **Risks:** Re-calls `m_primaryScreen->initialize()` though constructor also initializes screen; potential duplicate setup assumptions.
- **Study notes:** This backend is explicitly non-window-manager and non-RHI, consistent with framebuffer-style platform plugins.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/vnc/qvncintegration.h`
- **Purpose:** Interface declaration for `QVncIntegration` (QPA platform + native interface provider).
- **Important symbols/config:** Overridden creation methods (`createPlatformWindow`, `createPlatformBackingStore`, `createEventDispatcher`), services/font/input/native accessors.
- **Dependencies:** QPA base interfaces.
- **Integration role:** Declares integration touchpoints Qt calls during platform bring-up.
- **Risks:** `m_server` marked `mutable`; lifecycle correctness depends on destructor ordering with screen removal.
- **Study notes:** Class inherits both `QPlatformIntegration` and `QPlatformNativeInterface`; `nativeInterface()` returns owned instance rather than using `this`.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/vnc/qvncscreen.cpp`
- **Purpose:** Screen/framebuffer implementation and dirty-region production for VNC transport.
- **Important symbols/config:**
  - Arg parsing: `size=WxH`, `mmsize=WxH`, `depth=N`.
  - Defaults: geometry `1024x768`, depth `32`, DPI-derived physical size.
  - Depth support: 32/16/8 -> selects `QVncDirtyMapOptimized<quint32/16/8>`.
  - Redraw path: `doRedraw()` accumulates `dirtyRegion` then `vncServer->setDirty()`.
  - Cursor mode switching: normal `QFbCursor` vs `QVncClientCursor`.
- **Dependencies:** QtFbSupport screen/window/cursor, QtGui painting/screen types, VNC internals.
- **Integration role:** Produces the image source consumed by encoders and controls when updates are pushed to clients.
- **Risks:**
  - Only limited depths supported; unsupported depth aborts initialization.
  - Calls `initialize()` in ctor and is also invoked from integration layer; potential repeated init implications.
  - `vncServer` assumed set when redraw occurs.
- **Study notes:** Power state toggled off initially, turned on when first client connects via server logic.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/vnc/qvncscreen.h`
- **Purpose:** Declaration of `QVncScreen` extending `QFbScreen` with VNC-specific state.
- **Important symbols/config:** `dirty` map pointer, `dirtyRegion`, `vncServer`, optional `clientCursor`, `clearDirty()`, `doRedraw()`, `image()`.
- **Dependencies:** Qt framebuffer private screen API.
- **Integration role:** Shared object between compositor/redraw path and network server path.
- **Risks:** Public mutable members (`dirtyRegion`, `vncServer`) simplify access but reduce encapsulation safety.
- **Study notes:** Exposes raw `QImage*` framebuffer via `image()` for encoder efficiency.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/vnc/vnc.json`
- **Purpose:** Plugin metadata key registration.
- **Important symbols/config:** `"Keys": ["vnc"]`.
- **Dependencies:** Consumed by Qt plugin loader via `Q_PLUGIN_METADATA`.
- **Integration role:** Enables selection through `-platform vnc` or equivalent platform key resolution.
- **Risks:** Key mismatch with factory logic would break loading; currently consistent with `main.cpp`.
- **Study notes:** Minimal metadata; behavior is primarily controlled by compiled plugin code.


# Research: sources/desktop/gtk/gdk/broadway/gdkcairocontext-broadway.c

Source group: `group-010467-6824a5d1de5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/broadway/TODO.broadway`
- **Purpose:** Outstanding backend/frontend Broadway issues list.
- **Important items:** shm surface caching, implicit grabs, keyboard focus, JS WM resize/title support, disconnect reset events, RGBA support, selection bug in gedit, backdrop mode, `/dev/shm` cleanup.
- **Integration role:** Serves as roadmap for protocol/server/client parity gaps.
- **Risks:** Multiple listed items map to correctness bugs (focus/grab/resize) and resource leaks (`/dev/shm`).
- **Study notes:** Cross-check each TODO against current `broadway-server.c` + `broadway.js` behavior before changing protocol.

## `sources/desktop/gtk/gdk/broadway/broadway-output.c`
- **Purpose:** Server-side encoder for Broadway outbound commands over WebSocket.
- **Important symbols/config:** `BroadwayOutput`, `broadway_output_send_cmd()`, serial management (`get/set_next_serial`), op emitters (`*_surface`, `*_texture`, pointer grab/ungrab), node diff emitters (`append_node_ops`, patch ops).
- **Dependencies:** GLib/GIO (`GOutputStream`, `GString`, `GHashTable`), protocol enums in `broadway-protocol.h`, node helpers from server side.
- **Integration role:** Converts server state changes into compact binary command stream for browser runtime.
- **Risks:** Unaligned casts in header writes, no WS masking, fragmented-write behavior, buffer/error handling is minimal, complex node reuse logic is correctness-sensitive.
- **Study notes:** Understand `SET_NODES` diff path first; it drives most rendering efficiency and DOM mutation ordering.

## `sources/desktop/gtk/gdk/broadway/broadway-output.h`
- **Purpose:** Public interface for output encoder.
- **Important symbols/config:** `BroadwayWSOpCode`, constructor/destructor, flush/serial APIs, surface/node/texture/pointer command APIs.
- **Dependencies:** `glib`, `gio`, `broadway-protocol.h`, `broadway-server.h` (`BroadwayNode`).
- **Integration role:** Contract between core server logic and transport serializer.
- **Risks:** Header tightly couples output layer with server internals via `BroadwayNode`.
- **Study notes:** Keep enum/op values synced with JS and protocol header.

## `sources/desktop/gtk/gdk/broadway/broadway-protocol.h`
- **Purpose:** Canonical wire protocol definition (ops/events/requests/replies + payload structs).
- **Important symbols/config:** `BroadwayNodeType`, `BroadwayNodeOpType`, `BroadwayEventType`, `BroadwayOpType`, `BroadwayRequestType`, packed-ish request/reply unions.
- **Dependencies:** GLib integer types.
- **Integration role:** Shared ABI between GTK client, daemon, and browser JS.
- **Risks:** Any enum/order mismatch breaks interop; mixed signed/unsigned fields and implicit host/network conversions are fragile.
- **Study notes:** Treat this file as source of truth before touching parser/serializer code.

## `sources/desktop/gtk/gdk/broadway/broadway-server.c`
- **Purpose:** Broadway HTTP/WebSocket server and compositor-side state manager.
- **Important symbols/config:** `BroadwayServer`, `BroadwaySurface`, `BroadwayTexture`, input parsing/state update, pointer grab/focus tracking, node decode/hash/diff preparation, resync-on-reconnect, roundtrip tracking.
- **Dependencies:** GLib/GIO/GObject networking, UNIX socket/TCP APIs, `broadway-output`.
- **Integration role:** Central runtime bridging browser events to GDK event stream and GDK requests to browser commands.
- **Risks:** Complex state machine (focus/grab/surface lifetimes), reconnect serial continuity, WebSocket frame parsing assumptions, manual memory/refcount paths.
- **Study notes:** Follow flow: request -> mutate model -> output command; and input frame -> parse -> queue -> `broadway_events_got_input`.

## `sources/desktop/gtk/gdk/broadway/broadway-server.h`
- **Purpose:** Public server/node API for daemon and peer modules.
- **Important symbols/config:** `BroadwayNode` layout (incl. diff scratch fields), full server operation API (surface, grab, texture, nodes, roundtrip, query).
- **Dependencies:** `broadway-protocol.h`, GObject.
- **Integration role:** Boundary for daemon (`broadwayd.c`) and output layer.
- **Risks:** Exposes mutable `BroadwayNode` internals broadly.
- **Study notes:** `reused/consumed/output_id` fields are transient diff machinery, not stable scene data.

## `sources/desktop/gtk/gdk/broadway/broadway.js`
- **Purpose:** Browser runtime implementing Broadway protocol decoding, DOM rendering, input capture, and WS transport.
- **Important symbols/config:** Protocol constants mirrored from C; `Texture`, `TransformNodes`, command pipeline (`handleCommands`, `handleOutstanding`), pointer grab emulation, keyboard/touch translation, `connect()`.
- **Dependencies:** DOM APIs, WebSocket, Blob/URL, Promise/image decode, browser event models.
- **Integration role:** Frontend compositor/event source counterpart to `broadway-server.c`.
- **Risks:** Protocol lockstep required; large hand-rolled keymap/input logic is brittle; async texture decode + deferred display ops can cause subtle ordering bugs.
- **Study notes:** Start with `handleMessage` -> `BinCommands` -> `handleCommands`; then study input send path (`sendInput`).

## `sources/desktop/gtk/gdk/broadway/broadwayd.c`
- **Purpose:** Broadway daemon main process handling GTK client socket connections and dispatching requests to `BroadwayServer`.
- **Important symbols/config:** `BroadwayClient`, client↔daemon serial mapping, FD-passed texture upload handling, per-request switch in `client_handle_request`, main loop/listeners.
- **Dependencies:** GLib/GIO socket APIs, UNIX FD passing, `broadway-server`.
- **Integration role:** Multiplexes multiple GTK clients onto one browser-facing server session.
- **Risks:** Serial mapping correctness is critical for grab/event ordering; FD handling has a likely index bug (`fds[i]` vs `fds[j]` loop), plus lifetime/cleanup sensitivity.
- **Study notes:** Verify request/reply framing and serial translation before debugging event-order issues.

## `sources/desktop/gtk/gdk/broadway/client.html`
- **Purpose:** Minimal loader page for Broadway client runtime.
- **Important symbols/config:** Includes `broadway.js`, `onload="connect()"`, viewport/mobile settings.
- **Dependencies:** Browser DOM + loaded JS.
- **Integration role:** Entry point served by Broadway HTTP server.
- **Risks:** Minimal UX/error surface; relies entirely on JS for behavior.
- **Study notes:** Useful anchor for injecting diagnostics during runtime debugging.

## `sources/desktop/gtk/gdk/broadway/gdkbroadway-server.c`
- **Purpose:** GDK-side client transport to Broadway daemon (native process side).
- **Important symbols/config:** `_gdk_broadway_server_*` request methods, sync/reply wait logic, nonblocking input parser, texture upload via shared memory + FD passing, incoming event dispatch to `_gdk_broadway_events_got_input`.
- **Dependencies:** GObject/GIO sockets, UNIX FD messages, texture serialization (`gdk_texture_save_to_png_bytes`), protocol header.
- **Integration role:** Backend adapter used by GDK Broadway display implementation.
- **Risks:** Blocking wait paths can stall if protocol mismatches; shared-memory upload path must match daemon expectations; `_lookahead_event` currently always `FALSE`.
- **Study notes:** Compare request constructors here with daemon request handlers for strict field compatibility.

## `sources/desktop/gtk/gdk/broadway/gdkbroadway-server.h`
- **Purpose:** API for GDK Broadway transport layer.
- **Important symbols/config:** Constructors, sync/flush, event query, surface lifecycle, grab APIs, texture/node APIs.
- **Dependencies:** `gdktypes`, `broadway-protocol.h`.
- **Integration role:** Internal contract used by Broadway display/surface code.
- **Risks:** Internal API breadth means behavior changes ripple through backend quickly.
- **Study notes:** Good checklist for end-to-end feature coverage when adding protocol ops.

## `sources/desktop/gtk/gdk/broadway/gdkbroadway.h`
- **Purpose:** Umbrella public include for Broadway-specific GDK types.
- **Important symbols/config:** Includes display/surface/monitor headers under include guard policy.
- **Dependencies:** Core `gdk/gdk.h` and Broadway headers.
- **Integration role:** User-facing include surface for Broadway backend types.
- **Risks:** Low; mostly packaging/visibility.
- **Study notes:** Confirms intended public API surface.

## `sources/desktop/gtk/gdk/broadway/gdkbroadwaydisplay.h`
- **Purpose:** Type/API declaration for Broadway display object.
- **Important symbols/config:** `GdkBroadwayDisplay` type macros, deprecated keyboard/scale helpers.
- **Dependencies:** GDK type system.
- **Integration role:** Public/ABI declaration for display-level Broadway features.
- **Risks:** Deprecated APIs signal migration pressure; behavior likely routed through newer mechanisms.
- **Study notes:** Track where deprecated methods are still called internally.

## `sources/desktop/gtk/gdk/broadway/gdkbroadwaymonitor.h`
- **Purpose:** Type declaration for Broadway monitor abstraction.
- **Important symbols/config:** `GdkBroadwayMonitor` GType + macros.
- **Dependencies:** `gdkmonitor.h`.
- **Integration role:** Exposes monitor object for backend-consistent API.
- **Risks:** Low in this header alone.
- **Study notes:** Implementation details likely elsewhere; header is mostly ABI scaffolding.

## `sources/desktop/gtk/gdk/broadway/gdkbroadwaysurface.h`
- **Purpose:** Type declaration for Broadway surface abstraction.
- **Important symbols/config:** `GdkBroadwaySurface` macros and `gdk_broadway_surface_get_type()`.
- **Dependencies:** GDK core.
- **Integration role:** Public type bridge from generic `GdkSurface` to Broadway backend type.
- **Risks:** Low at declaration layer.
- **Study notes:** Pair with backend source for behavior (move/resize/nodes/focus).

## `sources/desktop/gtk/gdk/broadway/gdkcairocontext-broadway.c`
- **Purpose:** Cairo draw context backend for Broadway surfaces.
- **Important symbols/config:** `GdkBroadwayCairoContext`; frame lifecycle (`begin_frame`, `end_frame`), repaint to ARGB image surface, texture upload via display cache, emits a single `BROADWAY_NODE_TEXTURE` node.
- **Dependencies:** Cairo, GDK draw context APIs, Broadway display/surface private helpers.
- **Integration role:** Converts Cairo-rendered content into Broadway node/texture updates.
- **Risks:** `add_float()` encodes float as fixed-point (`*256`) in `guint32`; must remain aligned with Broadway node decoding expectations.
- **Study notes:** This path currently flattens frame to one texture node, so optimization likely depends on texture churn control.

## `sources/desktop/gtk/gdk/broadway/gdkcairocontext-broadway.h`
- **Purpose:** Type declaration for Broadway Cairo context.
- **Important symbols/config:** Type macros, struct with `paint_surface`.
- **Dependencies:** `gdkcairocontextprivate.h`, Cairo.
- **Integration role:** Internal class declaration used by Broadway backend.
- **Risks:** Minimal.
- **Study notes:** Useful for locating per-context state ownership.

## `sources/desktop/gtk/gdk/broadway/gdkcursor-broadway.c`
- **Purpose:** Cursor backend hooks for Broadway display.
- **Important symbols/config:** `_gdk_broadway_cursor_display_finalize()`, `_gdk_broadway_cursor_update_theme()`.
- **Dependencies:** GDK cursor/display internals.
- **Integration role:** Placeholder integration points for cursor cache/theme behavior.
- **Risks:** Functions are effectively no-ops; cursor theming/caching may be incomplete by design.
- **Study notes:** Check callers to confirm no missing functionality is expected here.


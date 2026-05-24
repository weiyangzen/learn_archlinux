# Research: sources/desktop/kwin/src/xwayland/xwaylandlauncher.cpp

Source group: `group-011460-5edeeb42fbff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/xwayland/CMakeLists.txt`
- **Purpose:** Builds the Xwayland server-side object module for KWin’s X11↔Wayland bridge stack.
- **Important symbols/config:** `KWinXwaylandServerModule` includes clipboard, primary selection, DND, transfer, launcher, and core Xwayland files; optional `KF6::Notifications` linkage behind `if(TARGET KF6::Notifications)`.
- **Dependencies:** `kwin`, `Qt::Concurrent`, `KF6::I18n`, `KWinXwaylandCommon`, `XCB` (`XCB`, `RANDR`, `XFIXES`, `COMPOSITE`), `XKB`.
- **Integration role:** Central wiring point that ensures all bridge components are compiled and linked together.
- **Risks:** Missing optional deps change runtime behavior (e.g., crash notifications); object-library composition means symbol/link issues surface late in higher-level targets.
- **Study notes:** Start here to map source file membership and external library surface.

## `sources/desktop/kwin/src/xwayland/clipboard.cpp`
- **Purpose:** Implements CLIPBOARD selection bridge between X11 owners and Wayland seat selection.
- **Important symbols/config:** `Clipboard : Selection`; hidden X window with `PROPERTY_CHANGE` + `SUBSTRUCTURE_NOTIFY`; `onSelectionChanged()`, `onActiveWindowChanged()`, `targetsReceived()`.
- **Dependencies:** `SeatInterface`, `Workspace`, `X11Window`, XFixes selection notifications, `XwlDataSource`.
- **Integration role:** Pushes Wayland selection to X only when an X11 window is active; imports X-owned selection into Wayland via proxy datasource.
- **Risks:** Focus-gated policy can surprise apps; lifetime sensitivity during destruction handled via disconnect/reset patterns.
- **Study notes:** Compare directly with `primary.cpp`; logic is intentionally almost identical but bound to seat selection API.

## `sources/desktop/kwin/src/xwayland/clipboard.h`
- **Purpose:** Declares `Clipboard` specialization of `Selection`.
- **Important symbols/config:** Overrides `selectionDisowned`, `selectionClaimed`, `targetsReceived`; private focus/access helpers.
- **Dependencies:** Inherits all selection machinery from `selection.h`.
- **Integration role:** Type-level separation for clipboard atom handling.
- **Risks:** Minimal in header; behavior risk is in inherited virtual contract correctness.
- **Study notes:** Use as quick map of clipboard-specific extension points.

## `sources/desktop/kwin/src/xwayland/databridge.cpp`
- **Purpose:** Aggregates bridge subsystems: clipboard, DND, primary selection.
- **Important symbols/config:** `init()` constructs `Clipboard`, `Dnd`, `Primary` using atoms; `dispatchEvent()` fan-out; `dragMoveFilter()` delegates to DND.
- **Dependencies:** global `atoms`, XCB event stream, `Window`.
- **Integration role:** Single per-session router for Xwayland data-sharing events.
- **Risks:** Event handling order is fixed (`clipboard || dnd || primary`); accidental overlap could mask later handlers.
- **Study notes:** Entry point for understanding who consumes XCB events before general KWin dispatch.

## `sources/desktop/kwin/src/xwayland/databridge.h`
- **Purpose:** Declares `DataBridge` façade for selection/DND handling.
- **Important symbols/config:** Pointers to `Clipboard`, `Dnd`, `Primary`; `dispatchEvent`, `dragMoveFilter`, `dnd()`.
- **Dependencies:** `QObject`, XCB generic events, KWin `Window`.
- **Integration role:** Exposes just enough API for `Xwayland` runtime loop and drag plumbing.
- **Risks:** Raw pointer members rely on QObject parent ownership assumptions.
- **Study notes:** Good top-level interface before diving into per-selection logic.

## `sources/desktop/kwin/src/xwayland/datasource.cpp`
- **Purpose:** Implements `XwlDataSource`, a Wayland `AbstractDataSource` backed by X selection bridge.
- **Important symbols/config:** `requestData()` calls `Selection::startTransferToWayland`; tracks mime types, accepted state, DnD action/support; emits destruction and DND lifecycle signals.
- **Dependencies:** `Selection`, Wayland abstract data source API.
- **Integration role:** Proxy object representing X-owned data to Wayland clients.
- **Risks:** `cancel()` is empty; behavior depends on higher-level cleanup paths.
- **Study notes:** Core abstraction joining selection transfer and Wayland data-offer semantics.

## `sources/desktop/kwin/src/xwayland/datasource.h`
- **Purpose:** Declares sealed `XwlDataSource` with DND and selection semantics.
- **Important symbols/config:** Final class note about destructor emitting `aboutToBeDestroyed`; inline overrides for `dropPerformed`, `dndFinished`, `dndCancelled`.
- **Dependencies:** `wayland/abstract_data_source.h`.
- **Integration role:** Canonical bridge datasource type used by clipboard, primary, and X-origin DND.
- **Risks:** If unsealed later, destruction-signal contract can break consumers.
- **Study notes:** Read with `drag_x.cpp` and `drag_wl.cpp` to follow signal-driven state transitions.

## `sources/desktop/kwin/src/xwayland/dnd.cpp`
- **Purpose:** Implements XDND selection owner and drag session controller.
- **Important symbols/config:** XDND version constant `5`; bridge window marked `xdnd_aware`; `startDrag()` selects `XToWlDrag` vs `WlToXDrag`; action atom mapping helpers.
- **Dependencies:** `Selection`, `SeatInterface` drag signals, `XwlDropHandler`, drag subclasses, atoms.
- **Integration role:** Central state machine deciding drag direction and dispatching XDND client messages.
- **Risks:** Assumes left-button start for X-origin drags; old-drag list cleanup relies on `finish` signal correctness.
- **Study notes:** Key orchestration file for bidirectional DND behavior.

## `sources/desktop/kwin/src/xwayland/dnd.h`
- **Purpose:** Declares DND-specific `Selection` subclass.
- **Important symbols/config:** `dropHandler()`, `dragMoveFilter()`, static action mapping, current/old drag tracking.
- **Dependencies:** `selection.h`, `AbstractDataSource` enums.
- **Integration role:** Public control surface for drag routing via `DataBridge` and `Xwayland`.
- **Risks:** Manual `Drag*` lifetime management requires consistent signal emission.
- **Study notes:** Header captures DND state ownership model at a glance.

## `sources/desktop/kwin/src/xwayland/drag.cpp`
- **Purpose:** Base drag utility implementation, especially X client-message sending.
- **Important symbols/config:** `Drag::sendClientMessage()` constructs fixed-size `xcb_client_message_event_t` with `static_assert(sizeof(event)==32)`.
- **Dependencies:** XCB connection from `kwinApp()`.
- **Integration role:** Shared transport primitive used by both drag directions and visit objects.
- **Risks:** Low-level X11 messaging correctness is critical; wrong masks/types silently break interop.
- **Study notes:** Small but security-relevant due to stack-leak guard assert.

## `sources/desktop/kwin/src/xwayland/drag.h`
- **Purpose:** Declares abstract drag session interface.
- **Important symbols/config:** pure virtual `handleClientMessage()` and `moveFilter()`; `finish(Drag*)` signal.
- **Dependencies:** QObject, XCB event types, KWin `Window`.
- **Integration role:** Polymorphic contract for `XToWlDrag` and `WlToXDrag`.
- **Risks:** No virtual state guards; subclasses must enforce valid lifecycle.
- **Study notes:** Use as schema for comparing direction-specific drag implementations.

## `sources/desktop/kwin/src/xwayland/drag_wl.cpp`
- **Purpose:** Implements Wayland→X drag flow (`WlToXDrag`) and per-target X visit session (`Xvisit`).
- **Important symbols/config:** XDND enter/position/status/finished handling; mime atom export (`xdnd_type_list` for >3 mimes); action negotiation (`preferred`, `supported`, `proposed`); deferred drop until enter+position roundtrip.
- **Dependencies:** `Dnd`, `AbstractDataSource`, `SeatInterface`, X11 atoms/properties, `X11Window`.
- **Integration role:** Translates Wayland drag offers/events into XDND protocol transactions with target X windows.
- **Risks:** Protocol sequencing complexity; stale pending/cached position or missing finished message can leave dangling visit state.
- **Study notes:** This is the densest protocol logic; trace state fields `m_state` and `m_pos` when debugging.

## `sources/desktop/kwin/src/xwayland/drag_wl.h`
- **Purpose:** Declares `WlToXDrag` and `Xvisit`.
- **Important symbols/config:** `Xvisit` state bundles for position and lifecycle; QPointer to datasource to survive source destruction.
- **Dependencies:** `drag.h`, `abstract_data_source.h`, X11/Wayland bridge types.
- **Integration role:** Type definitions for Wayland-origin drag protocol engine.
- **Risks:** Raw target window pointer plus async events requires external lifetime discipline.
- **Study notes:** Header fields give quick checklist for protocol state debugging.

## `sources/desktop/kwin/src/xwayland/drag_x.cpp`
- **Purpose:** Implements X→Wayland drag flow (`XToWlDrag`) and proxy XDND receiver window (`WlVisit`).
- **Important symbols/config:** Source advertises all actions initially; `WlVisit` creates overlay proxy window with `xdnd_aware`; parses `XdndEnter/Position/Drop/Leave`; sends `XdndStatus/Finished`; timeout fallback after drop (`QTimer::singleShot(2000)`).
- **Dependencies:** `XwlDataSource`, `Dnd`, `SeatInterface`, workspace overlay APIs, atoms.
- **Integration role:** Bridges X client drag stream into Wayland drop target handling, then returns XDND completion.
- **Risks:** Proxy-window overlay and async finish paths can leak stale visits if finish signals are missed; action negotiation assumes copy fallback.
- **Study notes:** Pair with `drag_wl.cpp` to understand mirror-image direction handling.

## `sources/desktop/kwin/src/xwayland/drag_x.h`
- **Purpose:** Declares X-origin drag classes and visit session.
- **Important symbols/config:** `XToWlDrag::selection()`, visit lifecycle/status accessors, entered/finish signals.
- **Dependencies:** datasource + drag abstractions, XCB types.
- **Integration role:** Public interfaces used by `Dnd` for X-origin drag state.
- **Risks:** Mixed ownership (`m_visit`, `m_oldVisits`) means cleanup depends on explicit code paths.
- **Study notes:** Good map of cross-object callbacks before reading cpp details.

## `sources/desktop/kwin/src/xwayland/primary.cpp`
- **Purpose:** Implements PRIMARY selection bridge (middle-click selection semantics) analogous to clipboard.
- **Important symbols/config:** Uses seat `primarySelectionChanged` / `primarySelection`; focus-gating through active `X11Window`; creates `XwlDataSource` on X owner target discovery.
- **Dependencies:** same stack as clipboard (`Selection`, seat, workspace, xfixes, datasource).
- **Integration role:** Maintains separate X atom and Wayland primary selection channel.
- **Risks:** Same focus-policy caveats as clipboard; duplicated logic increases drift risk.
- **Study notes:** Compare with `clipboard.cpp` for any subtle behavior divergences.

## `sources/desktop/kwin/src/xwayland/primary.h`
- **Purpose:** Declares `Primary` selection bridge subtype.
- **Important symbols/config:** same override set as `Clipboard`.
- **Dependencies:** `selection.h`.
- **Integration role:** Distinguishes primary selection atom handling in bridge wiring.
- **Risks:** Comment says “clipboard” though class is primary; minor documentation mismatch.
- **Study notes:** Lightweight declaration; behavior entirely in implementation + base class.

## `sources/desktop/kwin/src/xwayland/selection.cpp`
- **Purpose:** Core bidirectional X selection bridge engine for clipboard/primary/XDND selection atoms.
- **Important symbols/config:** Event multiplexer `filterEvent`; ownership tracking via XFixes; `setWlSource()` and `ownSelection()`; target list/timestamp replies; transfer startup (`startTransferToWayland`, `startTransferToX`); 5s timeout timer for stuck transfers.
- **Dependencies:** `atoms`, `XwlDataSource`, `TransferWltoX`/`TransferXtoWl`, `Pipe`, xcb utils, active-window checks via `workspace`.
- **Integration role:** Shared protocol backbone used by `Clipboard`, `Primary`, and `Dnd`.
- **Risks:** Security-sensitive focus gate and timestamp semantics; event-order/lifetime races mitigated by list-copy iteration patterns; unknown mime atom mapping leads to silent drop.
- **Study notes:** Most important file for selection behavior; understand source ownership toggling and transfer lifecycle first.

## `sources/desktop/kwin/src/xwayland/selection.h`
- **Purpose:** Declares base `Selection` abstraction and transfer/event APIs.
- **Important symbols/config:** dual-source model (`m_waylandSource` vs `m_xSource`), virtual hooks (`selectionClaimed`, `selectionDisowned`, `targetsReceived`, optional client-message handler).
- **Dependencies:** XCB events, file descriptor wrapper, transfer forward declarations.
- **Integration role:** Contract shared by clipboard/primary/DND implementations.
- **Risks:** Mutual exclusivity of source pointers is by convention/enforcement in code, not type system.
- **Study notes:** Read this before any subclass to understand legal state transitions.

## `sources/desktop/kwin/src/xwayland/transfer.cpp`
- **Purpose:** Implements data transfer engines between Wayland pipes and X11 properties, including INCR protocol.
- **Important symbols/config:** `Transfer` base with timeout/socket notifier; `TransferWltoX` chunking (`63*1024`), INCR handshake, property-delete driven flushing; `TransferXtoWl` conversion window, incremental chunk retrieval, `DataReceiver` zero-copy property view.
- **Dependencies:** XCB property APIs, unix `read/write`, `Selection::sendSelectionNotify`, atoms (`incr`, `wl_selection`).
- **Integration role:** Concrete transport layer used by `Selection` for payload movement.
- **Risks:** Complex INCR edge cases and partial I/O handling; timeout is coarse (two ticks then abort) and can terminate slow clients; manual property/event-mask manipulation can interfere if mishandled.
- **Study notes:** Critical for large clipboard payload bugs; follow both non-INCR and INCR paths separately.

## `sources/desktop/kwin/src/xwayland/transfer.h`
- **Purpose:** Declares transfer base and direction-specific transfer classes.
- **Important symbols/config:** `finished()`-driven external cleanup contract; notifier helpers; `DataReceiver` helper; request metadata and chunk buffers.
- **Dependencies:** Qt socket notifier, XCB selection/property types, file descriptor wrapper.
- **Integration role:** Shared API boundary between selection logic and transport internals.
- **Risks:** Ownership expectations are implicit (owner must delete via finished handlers).
- **Study notes:** Header clarifies lifecycle and responsibilities better than cpp comments alone.

## `sources/desktop/kwin/src/xwayland/xwayland.cpp`
- **Purpose:** Runtime controller for launching, connecting, dispatching, and tearing down Xwayland integration in KWin.
- **Important symbols/config:** `XrandrEventFilter` updates primary output; `XwaylandInputFilter` eavesdrops key/mouse based on options; connection setup/teardown; event loop dispatch via socket notifier + dispatcher hooks; claims `WM_S0` and `_NET_WM_CM_S0`; creates `DataBridge`.
- **Dependencies:** `XwaylandLauncher`, `DataBridge`, `Workspace`, `SeatInterface`, XCB/RandR, KWin input stack, options.
- **Integration role:** Top-level orchestrator connecting Xwayland process lifecycle to compositor internals.
- **Risks:** Event dispatch must stop promptly on broken X connection to avoid hangs; eavesdropping filter can impact input privacy/behavior if misconfigured.
- **Study notes:** Start here for system-level flow, then descend into `DataBridge` and selection/DND modules.

## `sources/desktop/kwin/src/xwayland/xwayland.h`
- **Purpose:** Declares `Xwayland` implementation of `XwaylandInterface`.
- **Important symbols/config:** lifecycle methods (`init`, ready/finished handlers), event dispatch mode enum, drag/drop bridge overrides.
- **Dependencies:** `config-kwin.h` guard (`KWIN_BUILD_X11`), launcher/data bridge/filter forward declarations.
- **Integration role:** Public control surface for Xwayland backend within KWin.
- **Risks:** Compile-time X11 guard prevents misuse in non-X11 builds.
- **Study notes:** Good API summary of responsibilities in `xwayland.cpp`.

## `sources/desktop/kwin/src/xwayland/xwayland_interface.h`
- **Purpose:** Minimal abstract interface for Xwayland drag integration points.
- **Important symbols/config:** pure virtual `dragMoveFilter()` and `xwlDropHandler()`.
- **Dependencies:** `Window`, `AbstractDropHandler`, Qt point types via globals include.
- **Integration role:** Allows consumers to interact with drag/drop bridge without concrete `Xwayland` dependency.
- **Risks:** Small interface; misuse risk is mostly null handler assumptions by callers.
- **Study notes:** Useful seam for testing or alternative implementations.

## `sources/desktop/kwin/src/xwayland/xwaylandlauncher.cpp`
- **Purpose:** Starts/stops Xwayland process, sets up FDs/environment, handles readiness and crash policy.
- **Important symbols/config:** `enable()/start()/stop()`; creates display pipe + WM socketpair + WAYLAND_SOCKET; passes listen fds; ready detected by readable `displayfd`; crash throttling with 10-minute counter reset and policy (`Restart`/`Stop`); optional notification on crash.
- **Dependencies:** `XwaylandSocket`, `Pipe`, `SocketPair`, `waylandServer()`, `options`, `QProcess`, POSIX fd ops.
- **Integration role:** Process-management backend used by `Xwayland` controller.
- **Risks:** FD flag mutation in child-process modifier is fragile; repeated crashes disable backend; readiness signal depends on displayfd semantics.
- **Study notes:** Key file for startup failures, wrapper integration, and crash-loop debugging.

## `sources/desktop/kwin/src/xwayland/xwaylandlauncher.h`
- **Purpose:** Declares launcher API and lifecycle signals.
- **Important symbols/config:** configurable listen fds/display/xauthority/env vars/preserved fds; signals `ready`, `started`, `finished`, `errorOccurred`.
- **Dependencies:** `FileDescriptor`, `QProcess`, `QSocketNotifier`, timer/socket helpers.
- **Integration role:** Formal interface consumed by `Xwayland` runtime.
- **Risks:** Ownership caveat for externally provided listen FDs is documented but easy to misuse.
- **Study notes:** Reference for external wrapper scenarios and launcher customization points.

## `sources/desktop/kwin/src/xwayland/xwldrophandler.cpp`
- **Purpose:** Implements Wayland-side drop handler that targets X windows via `Xvisit`.
- **Important symbols/config:** Tracks `m_currentVisit` and `m_visits`; `updateDragTarget()` resolves X11 window by surface and handles enter/leave transitions; `motion()` forwards pointer positions; `drop()` triggers visit drop.
- **Dependencies:** `Dnd`, `Xvisit`, `workspace` client lookup, seat drag source.
- **Integration role:** Bridge adapter between generic Wayland drop-handler callbacks and XDND visit sessions.
- **Risks:** Visit lifecycle relies on finished-signal cleanup; target switching correctness is crucial to avoid stale drop state.
- **Study notes:** Smaller coordination layer; logic is mostly delegation to `Xvisit`.

## `sources/desktop/kwin/src/xwayland/xwldrophandler.h`
- **Purpose:** Declares `XwlDropHandler` specialization of `AbstractDropHandler`.
- **Important symbols/config:** overrides `updateDragTarget` and `motion`; private `drop`; keeps active and historical visits.
- **Dependencies:** abstract drop handler API, XCB client-message type.
- **Integration role:** Object passed outward by `Dnd`/`XwaylandInterface` for compositor drag pipeline integration.
- **Risks:** Internal list of raw `Xvisit*` requires strict signal-driven deletion discipline.
- **Study notes:** Read alongside `xwldrophandler.cpp` and `drag_wl.*` for full drop-path understanding.


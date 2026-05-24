# Research: sources/desktop/kwin/src/xdgshellintegration.cpp

Source group: `group-011236-39621e42f55e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/x11window.cpp`
- **Purpose:** Core X11/Xwayland window implementation (`X11Window`) in KWin: lifecycle (track/manage/release/destroy), mapping state, geometry, focus/activation, transiency/grouping, decorations, EWMH/ICCCM state sync, sync-request handshake, and client interaction (close/kill/ping).
- **Important symbols/configuration:** `SUPPORTED_MANAGED_WINDOW_TYPES_MASK`, `SUPPORTED_UNMANAGED_WINDOW_TYPES_MASK`; `MappingState` (`Withdrawn/Mapped/Unmapped/Kept`); `SyncRequest`; fullscreen/maximize state handling; env toggles `KWIN_X11_NO_FRAME_CALLBACK_HEARTBEAT`, `KWIN_X11_NO_SYNC_REQUEST`, `KWIN_NO_XWAYLAND_ALLOW_COMMITS`.
- **Dependencies:** Heavy use of `Workspace`, `WaylandServer`, `Window` base APIs, `Xcb::*` wrappers, `NETWinInfo/WinInfo`, `KDecoration3`, `KStartupInfo`, `KX11Extras`, X11 extensions (shape, sync, res).
- **Integration role:** Bridge from raw X11 windows into KWin’s unified window model, including Wayland-side commit gating for Xwayland and policy/rules integration.
- **Risks:** Very stateful and branch-heavy code paths (manage/placement/activation/transiency); async X11 + Wayland sync interactions can regress easily; transiency/group loop prevention logic is complex and expensive; behavior depends on legacy hints and environment variables.
- **Study notes:** Read in flows: `manage()` startup path, `updateVisibility()` + `internalShow/Hide/Keep()`, sync path (`sendSyncRequest` → `ackSync/ackSyncTimeout` → `handleCommitted`), and transiency (`verifyTransientFor`, `checkGroup`, `checkGroupTransients`).

### `sources/desktop/kwin/src/x11window.h`
- **Purpose:** Public/protected contract and internal state for `X11Window`.
- **Important symbols/configuration:** Declares lifecycle APIs (`track/manage/release/destroy`), geometry conversion/resizing helpers, EWMH/ICCCM actions, activation/focus, sync-request plumbing, transiency/group APIs, and `X11GeometryUpdatesBlocker` RAII helper.
- **Dependencies:** `Window` base class, XCB/NETWM types, Qt object/signals, KWin rule and grouping infrastructure.
- **Integration role:** Defines how X11-specific behavior plugs into generic `Window` virtual interface.
- **Risks:** Large mutable state surface (`m_syncRequest`, grouping/transiency ids, mapping state, geometry block counters) means invariants are easy to break when extending behavior.
- **Study notes:** Use header to map state fields to cpp logic; key invariants are around `m_managed`, `m_unmanaged`, `mapping_state`, and geometry-block pairing.

### `sources/desktop/kwin/src/xdgactivationv1.cpp`
- **Purpose:** Implements xdg-activation-v1 integration: token issuance and activation requests for Wayland surfaces.
- **Important symbols/configuration:** `isPrivilegedInWindowManagement()` privilege check via `requestedInterfaces`; `requestToken()` admission checks against input serial/active surface; `activateSurface()` applies token via `workspace()->mayActivate`; startup feedback lifecycle (`m_lastToken`, `m_activation`, `effects->startupAdded/Removed`).
- **Dependencies:** Wayland server (`ClientConnection`, `SurfaceInterface`, protocol interface), `Workspace`, `Input`, effects subsystem, desktop file parsing (`KDesktopFile`).
- **Integration role:** Policy gate between protocol-level activation requests and KWin focus/attention behavior.
- **Risks:** Token generation is simple incremental (`kwin-%N`); denial path uses a sentinel string; correctness depends on serial validation assumptions and privileged-client tagging.
- **Study notes:** Trace token flow end-to-end: creator callback → `workspace()->setActivationToken()` → later `activateRequested` handling.

### `sources/desktop/kwin/src/xdgactivationv1.h`
- **Purpose:** Interface for `XdgActivationV1Integration`.
- **Important symbols/configuration:** Public privileged token helper; private `requestToken` and feedback cleanup; state for last token/app and activation feedback object.
- **Dependencies:** Qt object model; Wayland activation-related forward declarations.
- **Integration role:** Small façade used by compositor setup and potentially privileged callers.
- **Risks:** Minimal by itself; semantics are in cpp.
- **Study notes:** Pair with cpp; header clarifies that privileged vs non-privileged behavior is intentional API surface.

### `sources/desktop/kwin/src/xdgshellintegration.cpp`
- **Purpose:** Factory/integration layer for xdg-shell roles; creates `XdgToplevelWindow` and `XdgPopupWindow` on protocol object creation.
- **Important symbols/configuration:** `registerXdgToplevel`, `createXdgToplevelWindow`, `registerXdgPopup`; ping timeout pass-through (`pingTimeout`, `setPingTimeout`).
- **Dependencies:** `XdgShellInterface`, `WaylandServer::display`, `Workspace`, concrete window classes.
- **Integration role:** Entry point from Wayland protocol objects into KWin window objects.
- **Risks:** Early-creation race before workspace initialization is handled with warnings and drop; reset behavior recreates toplevel wrappers and must preserve correctness.
- **Study notes:** Understand this as object-factory glue; real window behavior lives in `xdgshellwindow.cpp`.

### `sources/desktop/kwin/src/xdgshellintegration.h`
- **Purpose:** Declaration of xdg-shell integration factory class.
- **Important symbols/configuration:** Owns `XdgShellInterface *m_shell`; exposes ping timeout getters/setters.
- **Dependencies:** `WaylandShellIntegration` base and xdg interface forward declarations.
- **Integration role:** Protocol integration component instantiated during Wayland server setup.
- **Risks:** Low complexity; correctness tied to signal wiring in cpp.
- **Study notes:** Use with cpp to see lifecycle and emitted `windowCreated` ownership expectations.

### `sources/desktop/kwin/src/xdgshellwindow.cpp`
- **Purpose:** Main Wayland xdg-shell window implementations: `XdgSurfaceWindow` base plus `XdgToplevelWindow` and `XdgPopupWindow`, including configure/ack state machine, geometry computation, decoration negotiation, capabilities, session restore/save, transient handling, and ping/unresponsive UX.
- **Important symbols/configuration:**  
  - Configure pipeline: `scheduleConfigure()`, `sendConfigure()`, `handleConfigureAcknowledged()`, `handleCommit()`.  
  - Geometry model: bounding rect + client window geometry intersection, pixel snapping, gravity application.  
  - Toplevel state: requested vs acknowledged maximize/fullscreen states, `m_nextStates`, decoration policy/mode (`xdg-decoration` and server-decoration), app menu/palette hooks, ping reasons.  
  - Popup state: relative placement from `XdgPositioner`, reactive relayout, explicit grab tracking.
- **Dependencies:** `WaylandWindow`/`Window` base, xdg-shell protocol objects, plasma shell, decoration bridge, input, placement/workspace, desktops/activities, session protocol, appmenu/palette/xdg-dialog extensions.
- **Integration role:** Canonical Wayland-native window path in KWin; mirrors much of X11 behavior with protocol-correct configure/commit synchronization.
- **Risks:** Async configure-ack-commit ordering is subtle; state duplication (requested/acknowledged/current) can drift if extensions interact; decoration and session restore paths have many conditional branches; popup-parent lifecycle coupling must stay robust.
- **Study notes:** Start with `XdgSurfaceWindow::handleCommit()` and `handleNextWindowGeometry()` to understand core timing; then `XdgToplevelWindow::initialize()` for initial policy/session application; finally popup flow (`initialize` → `updateRelativePlacement` → `relayout`).


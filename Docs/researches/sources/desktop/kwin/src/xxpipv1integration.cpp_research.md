# Research: sources/desktop/kwin/src/xxpipv1integration.cpp

Source group: `group-011237-8f40d854fc2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/xdgshellwindow.h`

- **Purpose:** Declares KWin’s Wayland xdg-shell window hierarchy: generic `XdgSurfaceWindow`, plus role-specific `XdgToplevelWindow` and `XdgPopupWindow`; also declares configure payload structs and session-restore data.
- **Important symbols/config:** `XdgSurfaceConfigure` (`bounds`, `gravity`, `serial`, `flags`, `scale`), configure queue/ack flow in `XdgSurfaceWindow` (`scheduleConfigure()`, `sendConfigure()`, `m_configureEvents`, `m_lastAcknowledgedConfigure`), toplevel state tracking (`m_nextStates`, `m_acknowledgedStates`, maximize/fullscreen/decoration policy), popup placement/reposition (`m_relativePlacement`, `m_repositionToken`), and `XdgToplevelSessionData` optional persisted fields.
- **Dependencies:** Strong coupling to Wayland protocol interfaces (`Xdg*Interface`, `SeatInterface`, `OutputInterface`, `SurfaceInterface`), KWin window core (`WaylandWindow`, `WindowType`, tiling/output/desktop concepts), and KDecoration3.
- **Integration role:** Core declaration point for how protocol requests/acks map into compositor-managed geometry, focus, decorations, capabilities, and interactive move/resize behavior.
- **Risks:** Complex async state machine (configure serials + commits + role acks) can desync geometry/state; many optional protocol objects (`QPointer`) require lifetime-safe checks; decoration mode arbitration can regress client/server decoration behavior.
- **Study notes:** Follow implementation of `handleRolePrecommit/Commit`, configure serial lifecycle, and `handleStatesAcknowledged()` paths first; then map session restore helpers to startup behavior.

## FILE: `sources/desktop/kwin/src/xkb.cpp`

- **Purpose:** Implements keyboard keymap/state management around libxkbcommon for KWin, including layout loading, modifier/LED tracking, key symbol conversion, and forwarding state to Wayland seat/input method.
- **Important symbols/config:** `EVDEV_OFFSET=8`; large `g_rgSymXToQT` translation table; `Xkb::reconfigure()` load order (config/locale1/default); env override handling (`XKB_DEFAULT_*`, `KWIN_XKB_DEFAULT_KEYMAP`); startup NumLock policy (`KConfig` “Keyboard/NumLock”); compose handling (`xkb_compose_*`); shortcut-relevant modifier filtering (`modifiersRelevantForGlobalShortcuts`); custom temporary keymap creation (`createKeymapForKeysym`).
- **Dependencies:** libxkbcommon (+ compose), Qt (`QXkbCommon`, `QKeyCombination`, `QDBusConnection`), KConfig, KWin Wayland seat/keyboard/input method interfaces, Linux input keycodes.
- **Integration role:** Central keyboard backend between kernel scan codes and compositor/Wayland clients; emits `ledsChanged` and `modifierStateChanged`, updates seat keymap/modifiers, and supports layout switching and synthetic keysym workflows.
- **Risks:** Static translation table must stay aligned with Qt internals; modifier/consumed-modifier logic can break global shortcuts subtly; custom keymap generation assumes `"pc+us"` base and may not reflect user layout; locale1/dbus dependence can fail at runtime.
- **Study notes:** Trace `updateKeymap()` and `updateModifiers()` first (state truth source), then inspect `keysymsFromQtKey()` and `keycodeFromKeysym()` for reverse-mapping behavior and performance implications.

## FILE: `sources/desktop/kwin/src/xkb.h`

- **Purpose:** Public class interface for KWin keyboard handling (`Xkb`), exposing reconfigure, key updates, modifier/layout queries, layout switching, and keysym/keycode utilities.
- **Important symbols/config:** `Modifier` enum + `Q_DECLARE_FLAGS`, `KeyCode` struct (`keyCode`, `level`, `modifiers`), `reconfigure()` slot, signals (`ledsChanged`, `modifierStateChanged`), and seat/keymap plumbing APIs (`setSeat`, `keymapContents`, `forwardModifiers`).
- **Dependencies:** `input.h` (`KeyboardKeyState`, `LEDs`), libxkbcommon types, Qt object/signal system, KConfig.
- **Integration role:** Contract used by other KWin subsystems to consume keyboard state without touching raw xkbcommon details.
- **Risks:** State-heavy API exposes raw pointers (`xkb_keymap*`, `xkb_state*`) and depends on correct call ordering (`setConfig`/`setSeat`/`reconfigure`).
- **Study notes:** Read alongside `xkb.cpp`; treat header as lifecycle map for when each method is safe to call.

## FILE: `sources/desktop/kwin/src/xxpipv1integration.cpp`

- **Purpose:** Registers and wires the experimental `xx-pip-v1` shell integration, creating KWin window objects for new/reset PiP surfaces.
- **Important symbols/config:** `XXPipShellV1Interface`, `registerPipV1Surface()`, `createPipV1Window()`, handling `pipCreated` and `resetOccurred`.
- **Dependencies:** Wayland server display, workspace readiness, `XXPipV1Window`.
- **Integration role:** Entry point bridging protocol object creation to compositor window lifecycle via `windowCreated`.
- **Risks:** Surface creation before workspace init is treated as compositor bug (logged, dropped); reset path creates new window object, so consumers must tolerate recreation.
- **Study notes:** Verify who owns/cleans up old window instances on reset, and where `windowCreated` is consumed.

## FILE: `sources/desktop/kwin/src/xxpipv1integration.h`

- **Purpose:** Declaration for `XXPipV1Integration` shell integration class.
- **Important symbols/config:** Private helpers `registerPipV1Surface()` and `createPipV1Window()`.
- **Dependencies:** Inherits `WaylandShellIntegration`; forward-declares `XXPipV1Interface`.
- **Integration role:** Lightweight interface boundary for xx-pip-v1 wiring.
- **Risks:** Minimal in header itself; behavior risk is in cpp lifecycle/event handling.
- **Study notes:** Use as topology reference when tracing shell integration registration.

## FILE: `sources/desktop/kwin/src/xxpipv1window.cpp`

- **Purpose:** Implements PiP window behavior on top of `XdgSurfaceWindow` for `xx-pip-v1` surfaces.
- **Important symbols/config:** Constructor defaults (`activeOutput`, all desktops/activities), role configure path (`sendRoleConfigure()` sets preferred scale/transform/color and configure size), interaction handlers (`handleMoveRequested`, `handleResizeRequested`), app-id propagation (`setResourceClass`, `setDesktopFileName`), focus/input policy (`wantsInput=false`, `acceptsFocus=false`).
- **Dependencies:** `XXPipV1Interface`, workspace/output APIs, input serial-to-anchor lookup, interactive move/resize machinery from base window classes.
- **Integration role:** Concrete window model for PiP protocol objects, translating protocol requests into KWin move/resize/configure actions.
- **Risks:** Non-focusable/non-input PiP may conflict with UX expectations; resize flow depends on valid grab serial/anchor; geometry-empty path auto-suggests 25% of work area which may be surprising for clients.
- **Study notes:** Inspect how `moveResizeGeometry()` is initialized before first configure and how serial validation in input subsystem protects against spoofed move/resize requests.

## FILE: `sources/desktop/kwin/src/xxpipv1window.h`

- **Purpose:** Declares `XXPipV1Window`, a final `XdgSurfaceWindow` specialization for PiP.
- **Important symbols/config:** Overrides for PiP capability flags (`isPictureInPicture`, movable/resizable/closeable), role configure + output preference update hooks.
- **Dependencies:** `wayland/xxpip_v1.h` and base `xdgshellwindow.h`.
- **Integration role:** Type definition that lets KWin treat xx-pip surfaces as first-class managed windows with custom policy.
- **Risks:** Raw `XXPipV1Interface *m_shellSurface` requires correct destruction sequencing (mitigated in cpp by signal disconnect + base role-destroy handling).
- **Study notes:** Read with cpp to understand the exact behavioral deltas from regular xdg toplevel/popup windows.


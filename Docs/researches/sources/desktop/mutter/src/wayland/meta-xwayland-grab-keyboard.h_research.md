# Research: sources/desktop/mutter/src/wayland/meta-xwayland-grab-keyboard.h

Source group: `group-011720-df7f898b58d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/src/wayland/meta-xwayland-dnd.c`
- **Purpose:** Implements XDND bridge between X11/Xwayland clients and Wayland drag-and-drop in Mutter.
- **Important symbols/config:**
  - `MetaXWaylandDnd`: runtime DnD state (`owner`, `source`, `focus_surface`, two internal `dnd_window[]`, timestamps).
  - `MetaWaylandDataSourceXWayland`: Wayland data source wrapper for X11-origin drags.
  - XDND atoms table (`XdndEnter`, `XdndPosition`, `XdndStatus`, etc.), `XDND_VERSION=5`.
  - Internal helper windows (`create_dnd_windows`) are `InputOnly` + override-redirect, used as proxy peers over Wayland targets.
- **Dependencies:** Xlib/XFixes atoms/events/properties; Mutter Wayland data-device/seat/drag-grab APIs; Clutter input sprite state; workspace/window lookup and stage↔protocol coordinate transforms.
- **Integration role:** Central Xevent handler path (`meta_xwayland_dnd_handle_xevent`) for ClientMessage + XFixes selection notifications; exports drag-dest callback vtable via `meta_xwayland_selection_get_drag_dest_funcs()` for Xwayland surfaces.
- **Risks/edge cases:**
  - Complex bidirectional state machine (Wayland grab state vs XDND enter/leave/drop ordering).
  - MIME type parsing depends on atom properties (`XdndTypeList`), potential malformed source behavior.
  - Timestamp/source-window correctness is critical; wrong values can break target acceptance.
  - Heavy reliance on X error traps; silent protocol failures degrade UX.
- **Study notes:** Trace two flows separately: (1) X11 source → Wayland target via selection notify + `drag_xgrab_*`, (2) Wayland source → X11 target via `meta_x11_drag_dest_*` and `xdnd_send_*`. The window flip/flop (`next_dnd_window`) is key to stable proxying.

## FILE: `sources/desktop/mutter/src/wayland/meta-xwayland-grab-keyboard.c`
- **Purpose:** Implements unstable `zwp_xwayland_keyboard_grab_manager_v1` protocol support so Xwayland can request keyboard-grab behavior under policy control.
- **Important symbols/config:**
  - `MetaXwaylandKeyboardActiveGrab`: per-grab state (surface, seat, event handler, signal hooks, wl_resource).
  - Grant logic: `meta_xwayland_grab_is_granted()` combines deny-list, client self-declared `xwayland-may-grab-keyboard`, then allow-list.
  - Focus-lock condition for override-redirect windows: `meta_xwayland_grab_should_lock_focus()`.
  - Global access filter only allows the Xwayland wl_client.
- **Dependencies:** Wayland globals/resources, Mutter filter manager, seat/input event-handler chaining, `MetaSettings` allow/deny pattern lists, window metadata (`res_class`, `res_name`, override-redirect).
- **Integration role:** Created from `meta_xwayland_init()` path; controls shortcut inhibition and optional focus-lock event handler during active grabs.
- **Risks/edge cases:**
  - Policy misconfiguration in allow/deny patterns can over-grant or block valid grabs.
  - Lifecycle complexity: grab depends on surface/window association timing (`window-associated` signal).
  - Resource/interface creation should match protocol object types exactly; worth validating against generated protocol header.
- **Study notes:** Verify protocol XML for `grab` request new_id type and confirm `wl_resource_create()` interface choice; audit signal cleanup paths in `meta_xwayland_keyboard_grab_end()` for leak/dangling safety.

## FILE: `sources/desktop/mutter/src/wayland/meta-xwayland-grab-keyboard.h`
- **Purpose:** Public/private header for Xwayland keyboard grab initialization and protocol type exposure.
- **Important symbols/config:**
  - Includes generated unstable protocol server header.
  - Declares `meta_xwayland_grab_keyboard_init()`.
  - Declares `META_TYPE_XWAYLAND_KEYBOARD_ACTIVE_GRAB` GObject type.
- **Dependencies:** Wayland server API, Mutter wayland/core window types, generated protocol interfaces.
- **Integration role:** Consumed by Xwayland manager initialization code.
- **Risks/edge cases:** Header declares a final GObject type; implementation shown uses a plain struct lifecycle via `g_new0/g_free`. This may be intentional split across files, but if not, indicates API/implementation drift.
- **Study notes:** Confirm whether `meta_xwayland_keyboard_active_grab_get_type()` exists elsewhere; if absent, cleanup header declarations.

## FILE: `sources/desktop/mutter/src/wayland/meta-xwayland-private.h`
- **Purpose:** Internal interface for Xwayland manager setup, startup/shutdown, DnD interop, event handling, and optional EI portal toggle.
- **Important symbols/config:**
  - Core lifecycle: `meta_xwayland_init`, `meta_xwayland_init_display`, `meta_xwayland_setup_xdisplay`.
  - DnD API boundary: init/shutdown/handle-xevent and drag-dest funcs accessor.
  - Async xserver startup API (`start_xserver` + `_finish`).
- **Dependencies:** Mutter compositor/display/X11 types; Wayland server.
- **Integration role:** Contract between `meta-xwayland.c` and other Wayland/X11 integration modules.
- **Risks/edge cases:** Typo in prototype parameter name (`manger`) is harmless but suggests low-level API hygiene issues.
- **Study notes:** Use as map of module boundaries before deeper source tracing.

## FILE: `sources/desktop/mutter/src/wayland/meta-xwayland-surface.c`
- **Purpose:** Implements the Xwayland-specific `MetaWaylandActorSurface` role and binds Wayland surfaces to Xwayland `MetaWindow`s.
- **Important symbols/config:**
  - `MetaXwaylandSurface` stores associated `MetaWindow` and signal handler IDs.
  - `meta_xwayland_surface_associate_with_window()` handles re-association and actor/reactive updates.
  - Emits `"window-associated"` signal.
  - Overrides surface-role hooks: `assigned`, `pre_apply_state`, coordinate mapping, toplevel/window retrieval, preferred-scale monitor.
- **Dependencies:** Wayland surface role/actor classes, window actor/compositor path, Xwayland window wrapper, DnD funcs from Xwayland DnD module.
- **Integration role:** Glue between Xwayland window management and Wayland surface lifecycle; installs DnD destination funcs on assigned surfaces.
- **Risks/edge cases:**
  - Re-association during decorate/undecorate transitions must avoid stale window-surface links.
  - Correct cleanup on `unmanaging` is critical to avoid reactive actor and mapping inconsistencies.
  - Relative coordinate math multiplies by applied scale; scaling mismatches can affect input targeting.
- **Study notes:** Follow signal edges (`unmanaging`, `highest-scale-monitor-changed`, `"window-associated"`) to understand cross-module timing dependencies.

## FILE: `sources/desktop/mutter/src/wayland/meta-xwayland-surface.h`
- **Purpose:** Declares `MetaXwaylandSurface` role type and association API.
- **Important symbols/config:**
  - `G_DECLARE_FINAL_TYPE` for `MetaXwaylandSurface` deriving `MetaWaylandActorSurface`.
  - `meta_xwayland_surface_associate_with_window()`.
- **Dependencies:** Mutter type system and Wayland actor-surface base class.
- **Integration role:** Shared type/API used by Xwayland manager when associating wl_surface IDs to X windows.
- **Risks/edge cases:** Minimal; correctness depends on `.c` lifecycle handling.
- **Study notes:** Entry point to role-level behavior implemented in `meta-xwayland-surface.c`.

## FILE: `sources/desktop/mutter/src/wayland/meta-xwayland.c`
- **Purpose:** Main Xwayland manager implementation: display/socket selection, auth setup, Xwayland subprocess lifecycle, X11 display integration, scaling and RandR coordination.
- **Important symbols/config:**
  - Display/socket setup: lock files `/tmp/.X*-lock`, abstract/unix sockets under `/tmp/.X11-unix`.
  - Security checks: ownership/sticky-bit/writeability validation for `/tmp/.X11-unix`.
  - Auth file generation via `XauWriteAuth` + random cookie.
  - Startup flags/macros: `HAVE_XWAYLAND_LISTENFD`, `HAVE_XWAYLAND_INITFD`, byte-swapped clients, terminate delay/autoclose experimental feature, optional EI portal flag.
  - Recovery policy via `MetaX11DisplayPolicy` (`MANDATORY`, `ON_DEMAND`, etc.).
- **Dependencies:** GLib/GIO subprocess and fd watchers, Wayland server client creation, X11/XFixes/XRandR/Xauth APIs, Mutter settings/monitor manager/display lifecycle.
- **Integration role:** Orchestrator module; initializes keyboard-grab protocol, DnD, xrandr hooks, IO error handlers, and routes Xevents through DnD + RandR handling.
- **Risks/edge cases:**
  - Race/resource handling around sockets, lock files, and subprocess restarts.
  - Incorrect cleanup could leave stale lock/socket/auth artifacts.
  - Policy-dependent behavior (on-demand restart, mandatory exit) affects compositor stability semantics.
  - X IO error handler behavior is critical during unexpected Xwayland termination.
- **Study notes:** Read in phases: (1) socket/lock/auth prep, (2) subprocess launch args/fd mapping, (3) display init/shutdown hooks, (4) event path and scaling logic.

## FILE: `sources/desktop/mutter/src/wayland/meta-xwayland.h`
- **Purpose:** Public-facing Xwayland API surface for other Mutter components/tests.
- **Important symbols/config:**
  - Surface association APIs (`meta_xwayland_handle_wl_surface_id`, `meta_xwayland_associate_window_with_surface`).
  - Control/query APIs: signal Xwayland process, effective/UI scaling factors, public display name, Xauthority path.
  - Test-exported helpers (`META_EXPORT_TEST`) for display override and signaling.
- **Dependencies:** Core Mutter types and Wayland types.
- **Integration role:** Stable-ish API layer above internal manager implementation in `meta-xwayland.c`.
- **Risks/edge cases:** External callers must respect lifecycle timing (e.g., querying display/auth only after init).
- **Study notes:** Useful as top-level index of supported Xwayland operations; pair with `meta-xwayland-private.h` for internal-only APIs.


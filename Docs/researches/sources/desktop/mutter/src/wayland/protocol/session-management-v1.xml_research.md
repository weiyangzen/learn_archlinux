# Research: sources/desktop/mutter/src/wayland/protocol/session-management-v1.xml

Source group: `group-011721-7ee92903a77f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/wayland/protocol/gtk-shell.xml`

**Purpose**
- Defines private/desktop-specific Wayland protocol `gtk` for GTK-aware compositor integration beyond core `xdg-shell` behavior.
- Exposes compositor capabilities and per-surface controls (menus, modal hints, focus/present requests, titlebar gestures, accessibility metadata).

**Important symbols / configuration**
- Interface versions: `gtk_shell1` v7, `gtk_surface1` v7.
- `gtk_shell1`:
  - `capability` enum: `global_app_menu`, `global_menu_bar`, `desktop_icons`.
  - Event: `capabilities(uint bitmask-like payload)`.
  - Requests: `get_gtk_surface`, `set_startup_id`, `system_bell`, `notify_launch` (since v3).
- `gtk_surface1`:
  - Metadata: `set_dbus_properties(...)` for app/menu/object path and bus identity.
  - Window hints/actions: `set_modal`, `unset_modal`, `present(time)`, `request_focus(startup_id)` (since v3), `release` destructor (since v4).
  - State/constraints events: `configure(states array)`, `configure_edges(constraints array)` (since v2).
  - Gesture handling (since v5): `gesture` enum, `titlebar_gesture(serial, seat, gesture)`, `error.invalid_gesture`.
  - Accessibility (since v7): `set_a11y_properties(a11y_dbus_name, toplevel_object_path)`.
- Version notes explicitly document non-API semantic assertion in v6 (surface offsets support).

**Dependencies**
- Wayland core objects: `wl_surface`, `wl_seat`.
- Likely tied to `xdg_toplevel` lifecycle externally, though not referenced directly here.
- DBus integration is implied via object paths/bus names.

**Integration role**
- Acts as a bridge between GTK clients and Mutter/GNOME desktop shell behaviors (menus, launch/focus semantics, bell, titlebar interactions, accessibility plumbing).
- Supplements standard shell protocols with desktop-environment-specific UX hooks.

**Risks**
- Non-portable protocol (GTK/Mutter specific); clients must feature-detect and gracefully degrade.
- Version-sensitive behavior (`since` gates) can cause mismatches if client/compositor negotiate different versions.
- Gesture and focus APIs may be security/policy-sensitive; compositor validation is critical.
- DBus path/name fields are trust boundaries; malformed or spoofed values need compositor-side checks.

**Study notes**
- Track where XML is compiled to protocol stubs and where Mutter implements each request/event path.
- Confirm exact encoding semantics of `capabilities` and `states/constraints` arrays in generated C code.
- Compare v6 “surface offsets implemented” assertion against actual compositor code paths.

---

## `sources/desktop/mutter/src/wayland/protocol/mutter-x11-interop.xml`

**Purpose**
- Minimal helper protocol `mutter_x11_interop` to associate a Wayland surface with an X11 parent window, primarily for portal-backed dialogs.

**Important symbols / configuration**
- Single interface `mutter_x11_interop` version 1.
- Requests:
  - `destroy` destructor.
  - `set_x11_parent(surface: wl_surface, xwindow: uint)`.

**Dependencies**
- Wayland `wl_surface`.
- X11 window ID represented as unsigned integer (`xwindow`), implying Xwayland/X11 interop context.

**Integration role**
- Lets compositor map Wayland dialogs as modal/transient over X11 windows, addressing mixed Wayland/X11 app stacks (notably desktop portals).

**Risks**
- Trust/ownership validation of `xwindow` is crucial; incorrect mapping could cause focus/modality bugs or spoofing-like UI issues.
- Protocol is tiny and private; behavior depends heavily on compositor-side policy not visible in this XML.

**Study notes**
- Locate Mutter implementation handling `set_x11_parent` and verify checks against client identity/window ownership.
- Check how portal backend acquires and passes X11 window IDs and how failures are reported (no explicit error enum here).

---

## `sources/desktop/mutter/src/wayland/protocol/session-management-v1.xml`

**Purpose**
- Experimental session restoration protocol (`xx_session_management_v1`) for persisting/restoring application toplevel window-management state across app/compositor restarts.

**Important symbols / configuration**
- Marked as testing-phase protocol; compatibility caveat explicitly stated.
- Interfaces:
  - `xx_session_manager_v1` (v1): entry point for `get_session(reason, session?)`.
  - `xx_session_v1` (v1): manages one logical session and associated toplevels.
  - `xx_toplevel_session_v1` (v1): per-toplevel handle.
- Key enums:
  - Manager `error.in_use`.
  - Manager `reason`: `launch`, `recover`, `session_restore`.
  - Session errors: `invalid_restore`, `name_in_use`, `already_mapped`.
- Key lifecycle:
  - Create/restore session via `get_session`.
  - Register or restore windows via `add_toplevel` / `restore_toplevel` (must happen before first `wl_surface` commit).
  - Session events: `created`, `restored`, `replaced`.
  - Per-window events: `xx_toplevel_session_v1.restored` emitted before first `xdg_toplevel.configure`.

**Dependencies**
- Uses `xdg_toplevel` objects and Wayland object model heavily.
- Implies compositor persistent storage for session and per-window state.
- Relies on precise ordering relative to initial surface commit/configure sequence.

**Integration role**
- Provides structured contract for clients/compositor to coordinate state continuity and crash/session recovery semantics.
- Supports takeover semantics (`replaced`) when another client claims the same session token.

**Risks**
- Race/order sensitivity: restore calls after initial commit trigger protocol errors (`already_mapped`).
- Session token reuse and “in use” handling introduce multi-client contention edge cases.
- Persistent storage consistency and cleanup (`remove`) are correctness-critical.
- Protocol is experimental (`xx_` prefix, testing warning), so churn risk is high.

**Study notes**
- Verify how Mutter persists session metadata and what exact state dimensions are restored (size, position, workspace, stacking, etc. are described as compositor-defined).
- Inspect error generation paths for `name_in_use`/`already_mapped` and takeover flow for `replaced`.
- Confirm client obligations around destroy/remove semantics to avoid inert-object misuse.


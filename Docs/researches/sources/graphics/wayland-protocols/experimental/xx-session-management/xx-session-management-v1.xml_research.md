# Research: sources/graphics/wayland-protocols/experimental/xx-session-management/xx-session-management-v1.xml

Source group: `group-022181-ea613b09ce6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/experimental/xx-session-management/README`

- **Purpose**
  - Minimal metadata for this protocol directory: names it as a session management protocol and identifies maintainer contact.
- **Important symbols/configuration**
  - No protocol symbols here; only maintainer line (`Carlos Garnacho <carlosg@gnome.org>`).
- **Dependencies**
  - Indirectly tied to Wayland protocol tree conventions (README as package metadata), but no code-level dependency in this file itself.
- **Integration role**
  - Serves as entry-point context for contributors/reviewers before reading the XML spec.
- **Risks**
  - Sparse content; does not explain status, usage, or compatibility constraints on its own.
- **Study notes**
  - Treat as pointer-only; all technical behavior is defined in the XML file.

### FILE: `sources/graphics/wayland-protocols/experimental/xx-session-management/xx-session-management-v1.xml`

- **Purpose**
  - Defines experimental Wayland protocol `xx_session_management_v1` for persisting/restoring application toplevel window-management state across app/compositor restarts.
  - Supports creating new sessions, restoring existing sessions by token, associating `xdg_toplevel` windows, and restoring per-window state before first map/commit.
- **Important symbols/configuration**
  - Interfaces:
    - `xx_session_manager_v1`: root manager; `get_session(reason, session)` and `destroy`.
    - `xx_session_v1`: per-session lifecycle; `destroy`, `remove`, `add_toplevel`, `restore_toplevel`; events `created`, `restored`, `replaced`.
    - `xx_toplevel_session_v1`: per-toplevel handle; `destroy`, `remove`; event `restored`.
  - Enums/errors:
    - Manager error: `in_use`.
    - Manager `reason`: `launch`, `recover`, `session_restore` (hints compositor restore policy).
    - Session errors: `invalid_restore`, `name_in_use`, `already_mapped`.
  - Key sequencing constraints:
    - `restore_toplevel` must be issued before first `wl_surface` commit, else `already_mapped`.
    - `xx_toplevel_session_v1.restored` is emitted before first `xdg_toplevel.configure` for restored toplevels.
    - Session takeover by another client triggers `xx_session_v1.replaced`, making objects inert.
- **Dependencies**
  - Explicit object dependency on `xdg_toplevel` (xdg-shell protocol).
  - Implicit Wayland core object/lifecycle semantics (`new_id`, destructors, inert objects after replacement/removal).
  - Compositor-side persistent storage is assumed for session/toplevel metadata.
- **Integration role**
  - Client side: app obtains session via manager, stores returned session token from `created`, binds windows by stable `name`, calls `restore_toplevel` early in surface lifecycle.
  - Compositor side: tracks session ownership, persists and reapplies window-management state, arbitrates takeover and in-use behavior.
  - Protocol is in `experimental`; intended opt-in and not ABI-stable.
- **Risks**
  - Experimental instability: backward-incompatible major changes expected.
  - Naming collisions/identity quality: `name` string quality determines correct per-window restore mapping.
  - Timing hazards: restore call after initial commit causes failure (`already_mapped`), likely easy integration bug.
  - Ownership races: same session token used by multiple clients can replace active manager, potentially surprising clients.
  - Ambiguous restore completeness: spec allows compositor discretion on which states are remembered.
- **Study notes**
  - Focus first on object lifecycle and event ordering (`created/restored/replaced` and toplevel `restored` before configure).
  - Map error paths to client state machine, especially pre-map restore timing.
  - Compare `destroy` vs `remove` semantics carefully at both session and toplevel levels (preserve vs delete persisted data).



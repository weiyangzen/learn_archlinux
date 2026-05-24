# Research: sources/desktop/gtk/gdk/wayland/protocol/server-decoration.xml

Source group: `group-010479-2e9ba61a8d20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/wayland/protocol/gtk-shell.xml`

**Purpose**
- Defines a GTK-specific Wayland extension protocol (`gtk`) with two interfaces: `gtk_shell1` (global/session-level features) and `gtk_surface1` (per-surface/window behavior).
- Extends baseline Wayland shell behavior with GTK desktop integration, window state signaling, focus/present requests, gestures, and accessibility metadata.

**Important symbols / configuration**
- Interface versions: both `gtk_shell1` and `gtk_surface1` are at version `7`; behavior is version-gated with `since`.
- `gtk_shell1.capability` enum: `global_app_menu`, `global_menu_bar`, `desktop_icons`; emitted via `capabilities` event as a bit/uint payload.
- `gtk_shell1` requests:
  - `get_gtk_surface(wl_surface -> gtk_surface1)`
  - `set_startup_id`, `notify_launch` (since 3)
  - `system_bell` (optional surface)
- `gtk_surface1` key requests/events:
  - DBus export metadata: `set_dbus_properties(...)`
  - Modality: `set_modal`, `unset_modal`
  - Activation/presentation: `present(time)`, `request_focus(startup_id)` (since 3)
  - Lifecycle: `release` destructor (since 4)
  - State/constraints events: `configure(states)`, `configure_edges(constraints)` (since 2)
  - Titlebar gesture reporting: `titlebar_gesture(serial, seat, gesture)` (since 5), with `error.invalid_gesture`
  - A11y bridge metadata: `set_a11y_properties(...)` (since 7)
- Explicit compatibility note: version 6 adds no requests/events but semantically asserts surface-offset support.

**Dependencies**
- Core Wayland types/interfaces: `wl_surface`, `wl_seat`, primitive `uint/string/array/new_id/object`.
- DBus and desktop shell ecosystem implied by DBus path/name fields and startup-id patterns.

**Integration role**
- Sits between GTK clients and compositors to negotiate desktop-environment features not in core Wayland protocols.
- Likely code-generated into client/server protocol stubs used by GDK Wayland backend and compositor-side handlers.

**Risks / edge cases**
- Version negotiation mistakes can cause using requests/events unavailable on older compositor protocol versions.
- `configure`/`configure_edges` use untyped `array` payloads; decoding must strictly follow enum contract.
- Nullable strings/objects (`allow-null="true"`) require robust null handling.
- Gesture handling can trigger protocol errors (`invalid_gesture`) if enum/value validation is weak.
- DBus path/name fields are trust boundaries; malformed or inconsistent metadata may break integration with shell/a11y tooling.

**Study notes**
- Track request/event introduction by `since` to map feature availability.
- Pay attention to semantic-only version increments (v6) when auditing capability checks.
- Compare this protocol with `xdg-shell` responsibilities to understand GTK-specific overlay vs standard shell control.

---

## `sources/desktop/gtk/gdk/wayland/protocol/server-decoration.xml`

**Purpose**
- Defines KDE/KWin server-decoration negotiation protocol (`server_decoration`) for deciding client-side vs server-side window decorations on `wl_surface` shell surfaces.

**Important symbols / configuration**
- Two interfaces, both version `1`:
  - `org_kde_kwin_server_decoration_manager`
  - `org_kde_kwin_server_decoration`
- Manager responsibilities:
  - `create(id, wl_surface)` creates per-surface decoration object.
  - `default_mode` event announces server’s default policy and may change over time.
- Per-surface object:
  - `request_mode(mode)` lets client request decoration style.
  - `mode` event communicates applied mode and can be resent when policy changes.
  - `release` destructor for cleanup.
- Shared `mode` enum values:
  - `None` (undecorated), `Client` (CSD), `Server` (SSD).

**Dependencies**
- Core Wayland dependency on `wl_surface`.
- Policy interaction with compositor shell implementation (e.g., KWin); protocol text references shell-surface concepts but not specific modern shell protocol types.

**Integration role**
- Acts as policy negotiation channel between client toolkit/backend and compositor decoration manager.
- Used to align window frame ownership and appearance behavior with compositor defaults and client preferences.

**Risks / edge cases**
- Feedback-loop risk is explicitly noted: servers must prevent oscillation from repeated mode changes.
- Client behavior when object is not created defaults to assumed CSD support semantics; incorrect assumptions can lead to decoration mismatch.
- Mode is `uint`; implementations must validate against enum domain to avoid invalid states.
- Runtime default-policy changes (`default_mode`/`mode` events can occur later) require dynamic handling, not one-time initialization logic.

**Study notes**
- Distinguish manager default policy (`default_mode`) from per-surface effective policy (`mode`).
- Lifecycle ordering matters: bind manager -> receive default -> create per-surface object -> receive initial applied mode -> optionally `request_mode`.
- Useful for understanding historical/desktop-specific decoration negotiation alongside newer cross-desktop decoration protocols.


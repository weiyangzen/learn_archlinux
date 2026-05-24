# Research: sources/graphics/wayland-protocols/unstable/xdg-shell/xdg-shell-unstable-v5.xml

Source group: `group-022238-4d32ec29133f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland-protocols/unstable/xdg-shell/README`

- **Purpose**
  - Declares this directory as the unstable `xdg-shell` protocol set and explicitly marks it as superseded by `stable/`.
- **Important symbols/configuration**
  - Maintainer metadata: Jasper St. Pierre.
  - Compatibility statement: unstable copy is retained only for backward compatibility.
- **Dependencies**
  - Conceptual dependency on the stable `xdg-shell` protocol for current behavior expectations.
- **Integration role**
  - Acts as a policy/compatibility guardrail: consumers should prefer stable protocol definitions and treat these unstable files as legacy.
- **Risks**
  - High migration risk if implementers treat unstable semantics as current; README warns of backwards-incompatible changes in stable.
- **Study notes**
  - Treat this as historical context plus migration warning, not protocol specification itself.

---

### `sources/graphics/wayland-protocols/unstable/xdg-shell/xdg-shell-unstable-v5.xml`

- **Purpose**
  - Defines unstable v5 `xdg_shell` protocol for desktop-style window management over Wayland (`xdg_shell`, `xdg_surface`, `xdg_popup`).
- **Important symbols/configuration**
  - `xdg_shell.version.current = 5`; explicit unstable version negotiation via `use_unstable_version`.
  - Error enums: role conflicts, defunct surface trees, popup stack/parent violations.
  - Core lifecycle/handshake:
    - `ping`/`pong` liveness.
    - `configure` + `ack_configure` synchronization.
    - Double-buffered state tied to `wl_surface.commit`.
  - Toplevel-like controls are on `xdg_surface` in v5 (`set_maximized`, `set_fullscreen`, `move`, `resize`, etc.).
  - Popup model: created directly from `xdg_shell.get_xdg_popup(...)` with parent/seat/serial/coords.
- **Dependencies**
  - Wayland core objects: `wl_surface`, `wl_seat`, `wl_output`.
  - Implicit compositor policy dependencies: serial validity, focus/grab behavior, configure timing.
- **Integration role**
  - Legacy client/compositor contract for pre-v6/stable ecosystems; establishes strict sequencing for mapping and state changes.
- **Risks**
  - Easy protocol errors from role misuse and popup stack violations.
  - Race/ordering pitfalls around multiple `configure` events and last-`ack_configure` semantics.
  - Behavior ambiguity across compositors (e.g., when move/resize requests are ignored).
  - Deprecated unstable interface increases long-term maintenance burden.
- **Study notes**
  - Key mental model: role assignment is strict, state is latched via `commit`, and popup ordering is enforced.
  - Compare with v6/stable to understand API refactors (especially role split and popup positioning).

---

### `sources/graphics/wayland-protocols/unstable/xdg-shell/xdg-shell-unstable-v6.xml`

- **Purpose**
  - Defines unstable v6 `xdg-shell` with namespaced interfaces (`zxdg_*_v6`) and clearer role decomposition.
- **Important symbols/configuration**
  - Interfaces:
    - `zxdg_shell_v6` (global entry, `create_positioner`, `get_xdg_surface`, `ping/pong`)
    - `zxdg_positioner_v6` (popup placement rules)
    - `zxdg_surface_v6` (base role carrier + configure handshake)
    - `zxdg_toplevel_v6` (window management)
    - `zxdg_popup_v6` (popup/grab behavior)
  - Major protocol structure changes vs v5:
    - No `use_unstable_version` request; protocol identity/versioning moved to interface naming.
    - Toplevel behavior moved off base surface into explicit `zxdg_toplevel_v6`.
    - Popup creation now uses `get_popup(parent, positioner)` and explicit `zxdg_positioner_v6` config.
  - Stronger validation surface:
    - New errors like `invalid_surface_state`, `invalid_positioner`, `unconfigured_buffer`.
    - Explicit constraints for geometry, min/max size, configure serial validity.
- **Dependencies**
  - Wayland core: `wl_surface`, `wl_seat`, `wl_output`.
  - Logical dependency between interfaces: `zxdg_surface_v6` is prerequisite for `zxdg_toplevel_v6`/`zxdg_popup_v6`.
- **Integration role**
  - Transitional design toward stable `xdg_wm_base` model: separates base surface, toplevel role, popup role, and reusable positioner rules.
- **Risks**
  - Migration traps from v5 assumptions (API names, role location, popup creation flow).
  - Strict preconditions (role construction order, first configure before buffer semantics) can trigger hard protocol errors.
  - Positioner completeness requirements (`set_size`, `set_anchor_rect`) are easy to miss.
- **Study notes**
  - Focus on configure-sequence model: role-specific configure events precede `zxdg_surface_v6.configure`, then client acks/commits.
  - Popup behavior is substantially more formalized (positioner + explicit grab rules), so test nested popup/grab teardown order carefully.


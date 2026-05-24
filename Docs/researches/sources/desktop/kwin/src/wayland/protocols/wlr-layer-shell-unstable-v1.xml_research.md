# Research: sources/desktop/kwin/src/wayland/protocols/wlr-layer-shell-unstable-v1.xml

Source group: `group-011458-25cdb4b450c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/wayland/protocols/README.md`
- **Purpose:** Declares this directory as a holding area for external Wayland protocols that are neither in released `wayland-protocols` nor Plasma-specific.
- **Important symbols/configuration:** No code symbols; this is a policy/placement note.
- **Dependencies:** Implies dependency on upstream/external protocol specs maintained outside this subtree.
- **Integration role:** Documents why XML protocol files here are vendored locally in KWin.
- **Risks:** Protocol drift from upstream sources; unclear provenance/versioning unless tracked elsewhere.
- **Study notes:** Cross-check build scripts/CMake for how these XML files are discovered and code-generated.

## `sources/desktop/kwin/src/wayland/protocols/wlr-layer-shell-unstable-v1.xml`
- **Purpose:** Defines `wlr_layer_shell_unstable_v1` (version 5), enabling desktop-layer surfaces (background/panels/overlays) with explicit anchoring, exclusive zones, and interactivity semantics.
- **Important symbols/configuration:**  
  `zwlr_layer_shell_v1.get_layer_surface`, enums `layer` and `error`; `zwlr_layer_surface_v1` requests like `set_size`, `set_anchor`, `set_exclusive_zone`, `set_margin`, `set_keyboard_interactivity`, `ack_configure`, `set_layer` (since v2), `set_exclusive_edge` (since v5); events `configure`, `closed`; anchor bitfield and protocol error enums.
- **Dependencies:** `wl_surface`, `wl_output`, `wl_seat`, `xdg_popup`; relies on Wayland serial/configure-ack flow and double-buffered `wl_surface.commit` semantics.
- **Integration role:** Core protocol for shell components (panels, notifications, wallpaper-like surfaces) that must coexist with normal app windows under compositor policy.
- **Risks:** Strict role/initial-commit rules (`already_constructed`, role conflicts), invalid anchor/layer/exclusive-edge combinations, and client ack/configure ordering mistakes can hard-fail with protocol errors.
- **Study notes:** Verify KWin-side handling for exclusive zone edge disambiguation (v5), keyboard focus behavior by layer, and remap behavior after null-buffer unmap.

## `sources/desktop/kwin/src/wayland/protocols/xx-fractional-scale-v2.xml`
- **Purpose:** Defines `xx_fractional_scale_v2` for compositor/client coordination of fractional scaling coordinate spaces.
- **Important symbols/configuration:**  
  Manager interface `xx_fractional_scale_manager_v2.get_fractional_scale`; per-surface interface `xx_fractional_scale_v2` with event `scale_factor` and request `set_scale_factor`; 8.24 fixed-point scale encoding; errors `fractional_scale_exists` and `invalid_scale`.
- **Dependencies:** `wl_surface`; protocol-level contract between compositor scaling and client buffer rendering.
- **Integration role:** Lets KWin and clients align logical-vs-pixel coordinates to reduce blur/artifacts on fractional DPI outputs.
- **Risks:** Zero scale is invalid; mismatch between compositor-advertised and client-set scales can cause blurriness/artifacts; only one fractional-scale object per surface allowed.
- **Study notes:** Confirm how KWin maps this protocol to output scale changes and whether fallback behavior exists for clients that never call `set_scale_factor`.

## `sources/desktop/kwin/src/wayland/protocols/xx-pip-v1.xml`
- **Purpose:** Defines `xx_pip_v1` picture-in-picture shell protocol (version 1) for floating mini-window behavior.
- **Important symbols/configuration:**  
  `xx_pip_shell_v1.get_pip` creates role on an `xdg_surface`; `xx_pip_v1` requests include `set_app_id`, `set_origin`, `set_origin_rect`, interactive `move`/`resize`; events `configure_bounds`, `configure_size`, `closed`; enums `resize_edge` and protocol `error` values.
- **Dependencies:** `xdg_surface`, `wl_surface`, `wl_seat`; depends on xdg configure/ack lifecycle and user-input serial validity.
- **Integration role:** Extends KWin shell capabilities with compositor-managed PiP windows, including placement/animation hints and interactive manipulation.
- **Risks:** Protocol is explicitly in testing phase (compatibility may evolve); strict role/initial-commit constraints; invalid origin (self-reference), invalid resize edges, and size bound violations trigger protocol errors.
- **Study notes:** Track compositor policy points (may deny mapping, bounds can change anytime) and check how KWin sequences `configure_bounds` + `configure_size` with `xdg_surface.configure`.


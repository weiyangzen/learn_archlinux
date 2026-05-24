# Research: sources/graphics/wayland-protocols/unstable/fullscreen-shell/fullscreen-shell-unstable-v1.xml

Source group: `group-022222-e16e1f89dcde`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/unstable/fullscreen-shell/README`

- **Purpose**
  - Minimal package note identifying this as the *fullscreen shell* Wayland protocol area and naming the maintainer.
- **Important symbols/configuration**
  - Maintainer: **Faith Ekstrand** (`faith@gfxstrand.net`, `@gfxstrand`).
  - No protocol behavior/config in this file; it is metadata only.
- **Dependencies**
  - Implicitly tied to the XML protocol definition in the same directory.
- **Integration role**
  - Serves as ownership/contact pointer for this unstable protocol subtree.
- **Risks**
  - Operational details are absent; implementers must not treat README as normative spec.
- **Study notes**
  - Use this file for provenance/maintainer lookup; use XML as the authoritative interface contract.

## FILE: `sources/graphics/wayland-protocols/unstable/fullscreen-shell/fullscreen-shell-unstable-v1.xml`

- **Purpose**
  - Defines unstable Wayland protocol `fullscreen_shell_unstable_v1` for presenting one fullscreen `wl_surface` per `wl_output`, including optional mode-switch feedback.
- **Important symbols/configuration**
  - Interface: `zwp_fullscreen_shell_v1` (v1).
  - Requests:
    - `release` (destructor).
    - `present_surface(surface?, method, output?)`.
    - `present_surface_for_mode(surface, output, framerate, feedback_id)`.
  - Enums:
    - `capability`: `arbitrary_modes`, `cursor_plane`.
    - `present_method`: `default`, `center`, `zoom`, `zoom_crop`, `stretch`.
    - `error`: `invalid_method`, `role`.
  - Event:
    - `capability(capability)` emitted on bind (one per capability).
  - Feedback interface: `zwp_fullscreen_shell_mode_feedback_v1` with destructor events `mode_successful`, `mode_failed`, `present_cancelled`.
- **Dependencies**
  - Core Wayland objects/protocol concepts: `wl_surface`, `wl_output`, `wl_display.sync`, `wl_pointer.cursor`, surface roles, `wl_output.mode`, `wl_output.scale`, `wl_surface.buffer_scale`.
- **Integration role**
  - Client-compositor contract for kiosk/game-like fullscreen presentation and optional output mode matching.
  - Extends base compositor behavior with presentation hints and asynchronous mode-switch result reporting.
- **Risks**
  - **Unstable protocol**: backward-incompatible changes are explicitly allowed.
  - Race/cancellation path in mode switches (`present_cancelled`) must be handled.
  - Role conflicts: using a surface with another role triggers protocol error.
  - Undefined behavior if presented surface size changes after mode-based presentation.
  - `output = null` may replace surfaces broadly; compositor-specific “disabled output” behavior when presenting null surface.
  - Compositor may ignore `present_method` and `framerate`; client expectations must be defensive.
- **Study notes**
  - Binding flow to remember: bind `zwp_fullscreen_shell_v1` -> issue `wl_display.sync` -> consume all `capability` events before capability-dependent logic.
  - `present_surface` vs `present_surface_for_mode` is a key design split: hint-based display vs attempt to match output mode with explicit feedback object lifecycle.
  - Scaling semantics are subtle: some methods override output scaling and effectively ignore `buffer_scale`; read closely when implementing pixel-accurate rendering paths.


# Research: sources/graphics/wayland-protocols/unstable/xwayland-keyboard-grab/xwayland-keyboard-grab-unstable-v1.xml

Source group: `group-022239-43c072705717`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/unstable/xwayland-keyboard-grab/README`

- **Purpose**: Minimal module header identifying this as the Xwayland keyboard grabbing protocol area.
- **Important symbols/configuration**: No protocol symbols; only maintainer metadata:
  - Olivier Fourdan (`ofourdan@redhat.com`, `@ofourdan`)
- **Dependencies**: None declared in this file.
- **Integration role**: Acts as ownership/contact pointer for the adjacent unstable protocol spec.
- **Risks**: Very little operational guidance here; implementers must rely on the XML spec for behavior and constraints.
- **Study notes**: Treat this as provenance/maintenance metadata, not technical documentation.

## FILE: `sources/graphics/wayland-protocols/unstable/xwayland-keyboard-grab/xwayland-keyboard-grab-unstable-v1.xml`

- **Purpose**: Defines an **unstable Wayland extension** (`xwayland_keyboard_grab_unstable_v1`) for Xwayland to request keyboard event redirection to a chosen surface, modeling X11 active keyboard grabs (`XGrabKeyboard`-style behavior) in a Wayland environment.
- **Important symbols/configuration**:
  - Protocol: `xwayland_keyboard_grab_unstable_v1`
  - Interface `zwp_xwayland_keyboard_grab_manager_v1` (v1)
    - `destroy` (destructor)
    - `grab_keyboard(id, surface: wl_surface, seat: wl_seat)` creates `zwp_xwayland_keyboard_grab_v1`
  - Interface `zwp_xwayland_keyboard_grab_v1` (v1)
    - `destroy` (destructor; compositor may ungrab on destroy)
  - Behavioral contract is explicitly weak: compositor may ignore, filter, interrupt, or partially apply grabs.
- **Dependencies**:
  - Wayland core object types: `wl_surface`, `wl_seat`
  - Xwayland/X11 semantic dependency: active keyboard grab expectations from X11 clients
- **Integration role**:
  - Bridge layer between X11 app behavior (via Xwayland) and compositor input routing.
  - Intended to be exposed only to Xwayland (access restriction is a compositor requirement).
  - Not a general-purpose client protocol.
- **Risks**:
  - **Security/UX sensitivity**: keyboard redirection can resemble focus stealing or key interception if policy is weak.
  - **Non-deterministic behavior** by design: clients cannot assume success, continuity, or completeness of key events.
  - **Unstable protocol**: backward-incompatible changes are allowed through versioned rename/reset process.
- **Study notes**:
  - Key takeaway: this is a *request* channel, not a guaranteed grab mechanism.
  - Compositor policy is central (authorization, prompting, filtering).
  - For implementation review, verify access control paths that limit this global to Xwayland only.


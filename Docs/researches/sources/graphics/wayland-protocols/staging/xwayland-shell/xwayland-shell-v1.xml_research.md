# Research: sources/graphics/wayland-protocols/staging/xwayland-shell/xwayland-shell-v1.xml

Source group: `group-022220-1cb80e0f79c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/staging/xwayland-shell/README`

**Purpose**
- Minimal metadata stub for the staging protocol.
- Declares protocol name (“Xwayland shell protocol”) and maintainer contact.

**Important Symbols / Configuration**
- No technical symbols, APIs, or config knobs here.
- Maintainer identity:
  - Joshua Ashton (`joshua@froggi.es`, `@frog`)

**Dependencies**
- Implicitly tied to Wayland protocol development process (staging extension docs), but no explicit dependency declarations in this file.

**Integration Role**
- Serves as a human-facing entry point for ownership and maintenance routing.
- Useful for escalation/review paths when protocol behavior changes.

**Risks**
- Extremely sparse; lacks usage, versioning, or implementation guidance.
- If consumed alone, gives no protocol semantics and can mislead about completeness.

**Study Notes**
- Treat this as metadata only; authoritative behavior is in the XML protocol spec file.


### FILE: `sources/graphics/wayland-protocols/staging/xwayland-shell/xwayland-shell-v1.xml`

**Purpose**
- Defines staging Wayland protocol `xwayland_shell_v1` for safe X11-window ↔ `wl_surface` association by Xwayland.
- Replaces older `WL_SURFACE_ID` atom flow that could race against Wayland object ID reuse.
- Introduces unique monotonic serial handshake (`WL_SURFACE_SERIAL` on X11 side + `set_serial` on Wayland side) to synchronize lifetimes/timelines.

**Important Symbols / Configuration**
- Protocol/global/interface names:
  - `xwayland_shell_v1` (singleton global, version `1`)
  - `xwayland_surface_v1` (surface role object, version `1`)
- `xwayland_shell_v1`:
  - Request: `get_xwayland_surface(id, surface)` assigns `xwayland_surface` role.
  - Request: `destroy` (destructor; children unaffected).
  - Error enum: `role` (wl_surface already has another role).
- `xwayland_surface_v1`:
  - Request: `set_serial(serial_lo, serial_hi)` (double-buffered; applies on `wl_surface.commit`).
  - Request: `destroy` (association already established remains unaffected).
  - Error enum:
    - `already_associated` (same `wl_surface` committed association more than once)
    - `invalid_serial` (serial rejected by compositor-side validity rules)
- Normative constraints:
  - Compositor must restrict binding to Xwayland only and should hide global from other clients.
  - Xwayland binding this interface must not set `WL_SURFACE_ID` atom.
  - Serial must be non-zero, monotonic, globally unique (as provided by Xwayland).

**Dependencies**
- Wayland core object model and role semantics (`wl_surface`, role exclusivity, commit-based state).
- X11/Xwayland client message transport:
  - `WL_SURFACE_SERIAL` atom message with low/high parts in `l[0]`/`l[1]`.
- Compositor policy layer for client identity/trust (“is this client Xwayland?”).

**Integration Role**
- Security/correctness bridge between Xwayland and compositor:
  - Moves association into Wayland protocol timeline, reducing out-of-sync races from X11-side object IDs.
- Establishes a dedicated surface role for Xwayland-managed surfaces, enabling compositor-side explicit handling.
- Acts as migration path away from legacy `WL_SURFACE_ID` association method.

**Risks**
- Access-control risk: if non-Xwayland clients can bind global, they could attempt unauthorized associations.
- Serial validation ambiguity: spec says non-zero monotonic unique, but exact compositor validity policy is implementation-defined; interoperability risk if policies diverge.
- One-shot association per `wl_surface` commit lifecycle can surface hard protocol errors (`already_associated`) if client sequencing is wrong.
- Staging status warning: API may evolve with backward-compatible bumps; major incompatible changes require new major extension.

**Study Notes**
- Key mental model: association is **double-buffered** and not effective until `wl_surface.commit`.
- Track lifecycle boundaries:
  - `xwayland_surface_v1.destroy` does not undo past association.
  - Shell/global destroy does not destroy child objects.
- For implementation review, focus on:
  - client authentication for binding,
  - role assignment correctness,
  - serial uniqueness/monotonic checks,
  - commit-time application and protocol-error paths.


# Research: sources/graphics/wayland-protocols/unstable/keyboard-shortcuts-inhibit/keyboard-shortcuts-inhibit-unstable-v1.xml

Source group: `group-022226-81fc0578f0b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/unstable/keyboard-shortcuts-inhibit/README`

**Purpose**
- Minimal module marker for the unstable *Compositor shortcuts inhibit protocol*.
- Records maintainer contact: Olivier Fourdan (Red Hat).

**Important symbols/configuration**
- No protocol symbols or runtime configuration here.
- Operational details are entirely in the XML spec file.

**Dependencies**
- Implicitly tied to the Wayland protocol definition in the sibling XML.

**Integration role**
- Documentation entry point and ownership signal for this unstable protocol directory.

**Risks**
- README is sparse; implementers must rely on XML for normative behavior.
- Maintainer metadata can become stale if not updated.

**Study notes**
- Treat this file as metadata only; do protocol analysis from `keyboard-shortcuts-inhibit-unstable-v1.xml`.

---

## FILE: `sources/graphics/wayland-protocols/unstable/keyboard-shortcuts-inhibit/keyboard-shortcuts-inhibit-unstable-v1.xml`

**Purpose**
- Defines unstable Wayland protocol `keyboard_shortcuts_inhibit_unstable_v1`.
- Lets a client request compositor shortcut suppression for a specific `wl_surface` + `wl_seat`, so key events are forwarded to the client surface.

**Important symbols/configuration**
- Interface `zwp_keyboard_shortcuts_inhibit_manager_v1` (v1):
- `destroy` request (destructor).
- `inhibit_shortcuts(id, surface: wl_surface, seat: wl_seat)` creates inhibitor object.
- Error enum `already_inhibited` (value `0`) if same seat+surface already inhibited.
- Interface `zwp_keyboard_shortcuts_inhibitor_v1` (v1):
- `destroy` request removes inhibition for associated surface.
- `active` event: compositor currently inhibiting its shortcuts for this surface/seat.
- `inactive` event: compositor restored normal shortcut handling.

**Dependencies**
- Core Wayland objects: `wl_surface`, `wl_seat`.
- Compositor policy/implementation determines which shortcuts remain reserved and how user can toggle inhibitor state.

**Integration role**
- Sits as an unstable extension protocol in `wayland-protocols/unstable`.
- Used by clients that need near-exclusive keyboard access (e.g., remote desktop, VMs, full-screen apps) while still allowing compositor/user override paths.

**Risks**
- Unstable protocol: backward-incompatible changes possible until stabilized.
- Not a hard guarantee of total shortcut capture; compositor may keep escape/emergency combos.
- State is focus/mapping dependent; inhibitor relevance ends when surface is destroyed, unmapped, or loses focus, and this path does not emit `inactive`.
- Client cannot force reactivation once user/compositor deactivates inhibitor.

**Study notes**
- Model inhibitor state as event-driven (`active`/`inactive`) plus implicit deactivation on focus/map lifecycle.
- Handle `already_inhibited` as a real protocol error path in client bindings.
- Keep versioning expectations explicit: `z`-prefixed unstable naming and version reset rules are documented in the protocol description.


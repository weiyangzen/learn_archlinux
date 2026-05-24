# Research: sources/graphics/wayland-protocols/staging/ext-transient-seat/ext-transient-seat-v1.xml

Source group: `group-022204-3eb767fa8581`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/ext-transient-seat/README`

### Purpose
Minimal metadata file identifying the protocol topic (“Transient Seat”) and maintainer contact.

### Important symbols/configuration
- No protocol symbols or config.
- Maintainer identity:
  - Andri Yngvason (`andri@yngvason.is`, `@andri`)

### Dependencies
- None expressed directly; this is informational.

### Integration role
- Acts as ownership/point-of-contact metadata for the staging protocol directory.
- Useful for review routing and upstream discussion, not runtime behavior.

### Risks
- Sparse content: no usage, security model, or implementation guidance here.
- Relying on this file alone can lead to misunderstanding protocol semantics.

### Study notes
- Treat as provenance only; pair with the XML for actual wire/API behavior.


## FILE: `sources/graphics/wayland-protocols/staging/ext-transient-seat/ext-transient-seat-v1.xml`

### Purpose
Defines `ext_transient_seat_v1`, a Wayland staging protocol enabling privileged clients to create short-lived compositor seats that are tied to client-side object lifetime.

### Important symbols/configuration
- **Protocol**: `ext_transient_seat_v1`
- **Manager interface**: `ext_transient_seat_manager_v1` (v1)
  - `create(seat: new_id ext_transient_seat_v1)`: request transient seat creation.
  - `destroy` (destructor): destroys manager only; created objects remain until individually destroyed.
- **Seat handle interface**: `ext_transient_seat_v1` (v1)
  - `ready(global_name: uint)`: emitted once on success; gives `wl_registry` global name of created `wl_seat`.
  - `denied`: emitted once on refusal; client should destroy handle.
  - `destroy` (destructor): destroys handle and associated compositor seat.
- **Behavioral contract**
  - Success/failure signaled by exactly one of `ready` or `denied`.
  - Seat may be removed earlier by compositor; handle then becomes inert.

### Dependencies
- Core Wayland globals/protocol flow: `wl_registry`, `wl_seat`.
- Intended companion protocols for capabilities injection:
  - `virtual_keyboard_unstable_v1`
  - `wlr_virtual_pointer_unstable_v1`
- Implicit compositor policy/privilege checks (creation can be denied).

### Integration role
- Provides lifecycle-managed seat creation primitive for multi-user virtual-input scenarios (e.g., remote desktop per-connection seats).
- Decouples seat existence from generic input generation: created `wl_seat` has no capabilities/events unless other extensions attach them.
- Bridges privileged control plane (seat creation) with data/input plane (virtual input protocols bound to returned seat global).

### Risks
- **Privilege boundary**: incorrect compositor authorization could allow untrusted clients to create seats.
- **Lifecycle races**: seat may disappear before/after clients bind `wl_seat`; clients must handle inert/destroyed state.
- **Event handling assumptions**: client logic must enforce single terminal event path (`ready` vs `denied`).
- **Staging status**: protocol may evolve; compatibility risk for production integrations.

### Study notes
- Model it as a two-phase workflow: `create` -> wait for terminal event -> bind `wl_seat` if `ready`.
- Pay attention to cleanup semantics: destroying transient handle is authoritative teardown trigger.
- For robust clients, design for denial and early compositor teardown as first-class paths.


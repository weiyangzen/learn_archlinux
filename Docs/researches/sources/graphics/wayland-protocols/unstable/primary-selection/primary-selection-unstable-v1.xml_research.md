# Research: sources/graphics/wayland-protocols/unstable/primary-selection/primary-selection-unstable-v1.xml

Source group: `group-022231-dcc52452d5be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/unstable/primary-selection/README`

**Purpose**
- Minimal module README identifying this as the Wayland *Primary selection protocol* and its maintainer.

**Important symbols/configuration**
- Maintainer metadata: `Simon Ser <contact@emersion.fr> (@emersion)`.
- No behavioral/config details in this file.

**Dependencies**
- Implicitly tied to the adjacent XML protocol spec; README alone has no technical dependencies.

**Integration role**
- Serves as ownership/discovery metadata for the unstable protocol directory.

**Risks**
- Sparse content: implementers cannot rely on README for protocol semantics.
- Maintainer info can become stale if not kept in sync upstream.

**Study notes**
- Treat as index/ownership only; use `primary-selection-unstable-v1.xml` as authoritative behavior source.

---

## FILE: `sources/graphics/wayland-protocols/unstable/primary-selection/primary-selection-unstable-v1.xml`

**Purpose**
- Defines unstable Wayland protocol `wp_primary_selection_unstable_v1` to emulate X11-style primary selection (select-to-copy, typically middle-click paste) with explicit source/offer/device objects.

**Important symbols/configuration**
- Protocol namespace/versioning:
  - Protocol: `wp_primary_selection_unstable_v1`
  - Interfaces version: all declared at `version="1"`.
  - Unstable naming via `z..._v1` interfaces indicates non-final API contract.
- Core interfaces:
  - `zwp_primary_selection_device_manager_v1`: singleton global; `create_source`, `get_device(wl_seat)`, `destroy`.
  - `zwp_primary_selection_device_v1`: per-seat endpoint; `set_selection(source, serial)`, events `data_offer`, `selection`, `destroy`.
  - `zwp_primary_selection_offer_v1`: receiver side; `receive(mime_type, fd)`, `offer` event per MIME, `destroy`.
  - `zwp_primary_selection_source_v1`: owner side; `offer(mime_type)`, events `send(mime_type, fd)`, `cancelled`, `destroy`.
- Behavioral constraints encoded in descriptions:
  - `set_selection` should use a valid triggering input `serial`.
  - Selection unset via `source = NULL`.
  - Offer lifecycle: `data_offer` then one/more `offer` MIME events, then `selection`.
  - Only keyboard-focused client receives non-NULL selection offers.
  - Data transfer via FD; source must write requested MIME data and close FD promptly.

**Dependencies**
- Wayland core protocol concepts/types: `wl_seat`, object IDs, events/requests/destructors, serial validation.
- POSIX-style FD transfer semantics (pipe/read/write/EOF behavior).
- MIME type negotiation between source and receiver.

**Integration role**
- Clipboard/selection layer between compositor and clients for primary-selection UX.
- Complements regular clipboard (`wl_data_device`-style flows) with focus/serial-gated selection transfer.
- Enables toolkit/compositor interoperability for select-and-middle-paste workflows.

**Risks**
- Unstable protocol status: ABI/API may change; generated bindings can break across protocol revisions.
- Serial/focus correctness: invalid or stale serials can reject reads; focus transitions emit NULL selections and can invalidate in-flight assumptions.
- Resource lifecycle hazards:
  - Leaked offers/sources if `destroy`/`cancelled` handling is missed.
  - FD leaks or hangs if either side fails to close after transfer.
- Robustness concerns:
  - Owner disappearance mid-transfer requires consumer to handle NULL selection and terminate reads safely.
  - Write-side errors must cancel transfer cleanly to avoid blocked consumers.
- Security/usability boundary:
  - Compositor controls serial validity and focus-based access; misimplementation could overexpose selection data.

**Study notes**
- Event ordering and object lifetime are critical: model and test state machine explicitly.
- Compare semantics against `wl_data_offer`/clipboard paths to avoid mixing primary vs regular clipboard logic.
- For implementation review, prioritize:
  - serial provenance,
  - focus-change handling,
  - FD close/error paths,
  - destruction on replacement (`cancelled`) and NULL selection transitions.


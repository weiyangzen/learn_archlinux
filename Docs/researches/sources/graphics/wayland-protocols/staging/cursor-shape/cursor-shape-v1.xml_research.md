# Research: sources/graphics/wayland-protocols/staging/cursor-shape/cursor-shape-v1.xml

Source group: `group-022195-b4d1df7f3ddd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/wayland-protocols/staging/cursor-shape/README`

**Purpose**
- Minimal metadata stub for the staging `cursor-shape` Wayland protocol.
- Declares maintainer/contact only, signaling ownership and review point.

**Important Symbols / Configuration**
- Maintainer: `Simon Ser <contact@emersion.fr> (@emersion)`.
- No protocol semantics or build config here; acts as package-level attribution.

**Dependencies**
- Indirectly tied to the XML protocol spec in the same directory (`cursor-shape-v1.xml`), which contains actual interface definitions.

**Integration Role**
- Repository indexing/documentation anchor for the protocol directory.
- Useful for maintainership routing when syncing/upstreaming staging protocols.

**Risks**
- Very sparse; consumers must not rely on README for behavior.
- If maintainer info drifts from upstream, contact/escalation paths can become stale.

**Study Notes**
- Treat this as provenance metadata, not technical spec.
- For implementation details, jump directly to the XML interface definitions.

---

### FILE: `sources/graphics/wayland-protocols/staging/cursor-shape/cursor-shape-v1.xml`

**Purpose**
- Defines staged Wayland extension `cursor_shape_v1`: an alternative cursor-setting mechanism using enumerated shapes instead of client-provided cursor surfaces.
- Designed as optional complement to `wl_pointer.set_cursor` / `zwp_tablet_tool_v2.set_cursor`.

**Important Symbols / Configuration**
- Protocol name: `cursor_shape_v1`.
- Interfaces:
  - `wp_cursor_shape_manager_v1` (version `2`): global factory.
    - Requests: `destroy`, `get_pointer`, `get_tablet_tool_v2`.
  - `wp_cursor_shape_device_v1` (version `2`): per-input-device cursor control.
    - Requests: `destroy`, `set_shape(serial, shape)`.
- Enums:
  - `shape`: values `1..36` (CSS-derived names plus non-CSS additions).
    - Version-gated additions (`since="2"`): `dnd_ask` (35), `all_resize` (36).
  - `error`: `invalid_shape` = `1`.
- Behavioral constraints in spec text:
  - `set_shape` effective only when input focus is on requesting client surface.
  - `serial` must match latest `wl_pointer.enter` or `zwp_tablet_tool_v2.proximity_in`; otherwise ignored.
  - Invalid `shape` triggers protocol error.

**Dependencies**
- Core Wayland objects: `wl_pointer`, `wl_seat` lifecycle semantics.
- Tablet protocol object: `zwp_tablet_tool_v2`.
- CSS cursor taxonomy reference (informative mapping for shape naming consistency).

**Integration Role**
- Enables compositor-side cursor theme/image selection from semantic cursor intents.
- Reduces client burden of shipping cursor bitmaps/hotspots for common cursor states.
- Can be mixed with legacy surface-based cursor APIs, so clients/compositors must handle precedence/replacement rules.

**Risks**
- Protocol is in `staging` and explicitly marked testing-phase: compatible additions expected via version bumps; long-term stability not guaranteed.
- Version negotiation risk: clients using v2-only shapes (`dnd_ask`, `all_resize`) must gate on advertised interface version.
- Serial/focus rules can cause “no-op” cursor updates if event ordering/state tracking is wrong.
- Device inertness after capability/tool removal requires robust lifecycle handling to avoid stale-object misuse.

**Study Notes**
- Implementation checklist:
  - Bind manager with negotiated version.
  - Create per-device `wp_cursor_shape_device_v1` from pointer/tablet tool objects.
  - Track latest enter/proximity serial per device; pass that to `set_shape`.
  - Validate shape enum against negotiated version.
- For compatibility testing, cover:
  - Mixed `set_cursor` and `set_shape` sequences.
  - Focus transitions and ignored serial paths.
  - Capability removal / object inert behavior.


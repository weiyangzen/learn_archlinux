# Research: sources/graphics/wayland-protocols/staging/xdg-toplevel-drag/xdg-toplevel-drag-v1.xml

Source group: `group-022217-bd7244b66ab9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/xdg-toplevel-drag/README`

### Purpose
- Minimal metadata file introducing the `xdg toplevel drag` staging protocol and listing maintainers.

### Important Symbols / Configuration
- Maintainers:
  - David Redondo (`kde@david-redondo.de`, `@davidre`)
  - Nick Yamane (`nickdiego@igalia.com`, `@nickdiego`)
- No protocol semantics or versioning details are defined here.

### Dependencies
- Indirectly tied to the protocol XML in the same directory; README itself has no technical dependencies.

### Integration Role
- Serves as ownership/contact metadata for review, discussion, and upstream coordination of this staging protocol.

### Risks
- Sparse content: no usage guidance, compatibility notes, or implementation caveats in this file.
- Consumers must rely on the XML and upstream Wayland process docs for actual behavior contracts.

### Study Notes
- Treat as maintainer registry, not specification.
- For implementation details, use `xdg-toplevel-drag-v1.xml` as the authoritative source.

---

## FILE: `sources/graphics/wayland-protocols/staging/xdg-toplevel-drag/xdg-toplevel-drag-v1.xml`

### Purpose
- Defines a Wayland **staging** extension (`xdg_toplevel_drag_v1`) that couples drag-and-drop with compositor-driven `xdg_toplevel` movement.
- Primary use case: detachable/dockable UI parts that become independent toplevel windows during drag.

### Important Symbols / Configuration
- Protocol name: `xdg_toplevel_drag_v1`.
- Interfaces (both version `1`):
  - `xdg_toplevel_drag_manager_v1` (factory/manager)
  - `xdg_toplevel_drag_v1` (per-drag object)
- Manager requests:
  - `destroy` (destructor)
  - `get_xdg_toplevel_drag(id, data_source)`
- Manager error enum:
  - `invalid_source` (data source already used/invalid usage pattern)
- Drag object requests:
  - `destroy` (allowed only after drag end events)
  - `attach(toplevel, x_offset, y_offset)`
- Drag object error enum:
  - `toplevel_attached` (attempt to attach while active-role toplevel already attached)
  - `ongoing_drag` (destroy before drag lifecycle completes)
- Lifecycle constraints explicitly reference `wl_data_source` drag completion events (`dnd_drop_performed` or `cancelled`).

### Dependencies
- Core Wayland DnD objects/protocol:
  - `wl_data_source`
  - `wl_data_device.start_drag`
  - `wl_data_device.set_selection`
- XDG shell:
  - `xdg_toplevel`
  - `xdg_surface.set_window_geometry`
  - Behavior analogous to `xdg_toplevel.move`
- Compositor behavior is central (window motion during drag is compositor-driven, not client-side pointer tracking).

### Integration Role
- Sits between client DnD flow and xdg-shell window management.
- Enables a single drag operation to carry:
  - Data-transfer targeting (existing DnD path), and
  - Temporary or persistent movement of a toplevel window.
- Supports both:
  - Creating a new detached toplevel mid-drag, and
  - Dragging an already existing toplevel.
- Dock/undock logic remains client policy; protocol provides movement mechanism and lifecycle hooks.

### Risks
- Marked as **testing/staging**: backward-compatible additions may occur with version bumps; incompatible changes require new major extension.
- Undefined behavior called out: destroying `wl_data_source` while a toplevel is attached.
- Strict ordering requirements:
  - `get_xdg_toplevel_drag` must happen before `start_drag`.
  - Improper source reuse (e.g., selection use) can raise `invalid_source`.
  - Premature `destroy` raises `ongoing_drag`.
- Attach semantics around mapped/unmapped states can be easy to mishandle:
  - Unmapping auto-detaches; remap requires explicit re-attach.
- Error-prone state restoration when drag is cancelled (client must revert window/docking state correctly).

### Study Notes
- Model implementation as a state machine with explicit phases:
  - source creation → `get_xdg_toplevel_drag` → `start_drag` → optional `attach` transitions → drag end → safe destroy.
- Validate edge cases first:
  - cancel path rollback,
  - multiple `attach` calls,
  - unmapped auto-detach and remap re-attach,
  - invalid source reuse.
- Because attached toplevel “does not participate in drag target selection,” treat data-target negotiation and toplevel motion as related but separate concerns in client architecture.


# Research: sources/graphics/wayland-protocols/experimental/xx-cutouts/xx-cutouts-v1.xml

Source group: `group-022177-f4e5b3e1ff12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/experimental/xx-cutouts/README`

### Purpose
Minimal protocol stub identifying this as the **xx cutouts protocol** and naming a maintainer.

### Important Symbols / Configuration
- Maintainer contact: `Guido Günther <agx@sigxcpu.org>`.
- No technical schema, versioning, or behavior details here; those are in the XML.

### Dependencies
- Indirectly depends on the XML protocol definition in the same directory for all actual API semantics.

### Integration Role
- Acts as lightweight metadata for maintainership/discovery in the `wayland-protocols` tree.

### Risks
- Extremely sparse; does not explain lifecycle, stability, or usage constraints by itself.
- Consumers relying on README alone could miss experimental-status and compatibility caveats.

### Study Notes
- Treat this file as ownership metadata only; use `xx-cutouts-v1.xml` for implementation decisions.

---

## FILE: `sources/graphics/wayland-protocols/experimental/xx-cutouts/xx-cutouts-v1.xml`

### Purpose
Defines an **experimental Wayland unstable protocol** (`xx_cutouts_unstable_v1`) for compositor-to-client delivery of display cutout geometry (notches, waterfall edges, rounded corners), primarily so clients can avoid placing UI in unusable regions.

### Important Symbols / Configuration
- Protocol name/version:
  - `xx_cutouts_unstable_v1`
  - Interfaces at `version="1"`:
    - `xx_cutouts_manager_v1`
    - `xx_cutouts_v1`
- Stability warning:
  - Explicitly marked experimental with possible backward-incompatible major revisions.
  - Advises opt-in exposure.
- Manager interface:
  - Requests:
    - `destroy` (destructor)
    - `get_cutouts(id, surface)` -> `xx_cutouts_v1`
  - Errors:
    - `invalid_role` (surface must be correct role, currently `xdg_toplevel`)
    - `defunct_cutouts_object`
- Cutouts interface:
  - Requests:
    - `destroy`
    - `set_unhandled(unhandled: array)` (double-buffered, applied on next `ack_configure`)
  - Events:
    - `cutout_box(x, y, width, height, type, id)`
    - `cutout_corner(position, radius, id)`
    - `configure` (sequence terminator/synchronization point)
  - Enums:
    - `type`: `cutout`, `notch`, `waterfall`
    - `corner_position`: `top_left`, `top_right`, `bottom_right`, `bottom_left`
  - Error:
    - `invalid_element_id` (bad ID in `set_unhandled`)

### Dependencies
- Wayland core objects: `wl_surface`.
- XDG shell semantics:
  - Role requirement currently tied to `xdg_toplevel`.
  - Configure/ack flow depends on `xdg_surface.configure` + `xdg_surface.ack_configure`.
- Wayland protocol codegen/tooling implied for XML-defined interfaces/events.

### Integration Role
- Compositor side:
  - Advertises manager global.
  - Emits zero or more cutout geometry events, then `configure`.
  - May react to client `set_unhandled` hints in future configure sequences.
- Client side:
  - Creates per-surface cutouts object.
  - Consumes batched geometry updates per configure cycle.
  - Optionally reports unhandled element IDs before `ack_configure`.
- Intended evolution:
  - Currently focused on `xdg_toplevel`; text indicates planned extension to other surface roles (e.g., layer surfaces).

### Risks
- Protocol churn risk due to unstable/experimental status.
- Lifecycle hazard:
  - `xx_cutouts_v1` must be destroyed before associated `xdg_toplevel`/`wl_surface` or `defunct_cutouts_object` error.
- ID semantics are transient:
  - Element `id` validity is per configure sequence only; cannot assume stable cross-sequence identity.
- Ordering/atomicity sensitivity:
  - `set_unhandled` must be sent before acking the sequence; incorrect timing can desync expected compositor behavior.
- Geometry interpretation risk:
  - Physical cutout may be approximated by multiple rectangles/corners; clients must aggregate by `id` within sequence.

### Study Notes
- Model parsing around **configure-sequence boundaries**; treat prior geometry as replaced each cycle.
- Implement robust “last configure wins” behavior if multiple configure events arrive before response.
- Track per-sequence element grouping by `id`, but reset assumptions across sequences.
- Build strict object-lifetime handling to avoid protocol errors.


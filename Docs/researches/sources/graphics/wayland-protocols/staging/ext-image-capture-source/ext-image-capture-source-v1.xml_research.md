# Research: sources/graphics/wayland-protocols/staging/ext-image-capture-source/ext-image-capture-source-v1.xml

Source group: `group-022201-953ce2d557a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/ext-image-capture-source/README`

### Purpose
Defines the protocol scope at a high level: “Image Capture Source Protocol,” with maintainer ownership/contact.

### Important symbols/configuration
- No technical symbols or runtime config in this file.
- Key metadata:
  - Andri Yngvason
  - Simon Ser

### Dependencies
- None declared here (metadata-only document).

### Integration role
- Entry-point documentation for the staging protocol directory; tells contributors who maintains this extension.

### Risks
- Minimal technical content, so implementers cannot rely on README alone for behavior/lifecycle details.

### Study notes
- Use this file only for ownership/context; all semantics are in the XML spec.

---

## FILE: `sources/graphics/wayland-protocols/staging/ext-image-capture-source/ext-image-capture-source-v1.xml`

### Purpose
Defines a Wayland staging protocol (`ext_image_capture_source_v1`) that provides **opaque capture-source objects** used as an intermediary between capture protocols and concrete capturable resources (currently outputs and foreign toplevels).

### Important symbols/configuration
- Protocol: `ext_image_capture_source_v1`
- Core interface: `ext_image_capture_source_v1` (version `1`, `frozen="true"`)
  - Request: `destroy` (destructor)
- Factory/manager interfaces:
  - `ext_output_image_capture_source_manager_v1` (version `1`)
    - `create_source(source:new_id ext_image_capture_source_v1, output:wl_output)`
    - `destroy` (manager destructor)
  - `ext_foreign_toplevel_image_capture_source_manager_v1` (version `1`)
    - `create_source(source:new_id ext_image_capture_source_v1, toplevel_handle:ext_foreign_toplevel_handle_v1)`
    - `destroy` (manager destructor)
- Versioning notes in spec:
  - Protocol is in testing/staging phase.
  - Backward-compatible additions allowed via interface version bumps.
  - Breaking changes require new major extension.
  - Core source interface frozen at v1 because it is created by multiple independent factories.

### Dependencies
- Wayland core type: `wl_output`
- External protocol type: `ext_foreign_toplevel_handle_v1` (from foreign-toplevel protocol)
- Intended consumers: capture protocols that accept `ext_image_capture_source_v1` objects.

### Integration role
- Serves as a decoupling layer:
  - Capture protocol implementations can accept one opaque source type.
  - New source kinds can be added via additional managers/factories without redesigning each capture protocol.
- Explicit lifetime model:
  - Source objects remain valid after manager destruction (manager is just a factory).

### Risks
- Staging status implies evolution risk for adopters.
- Opaque abstraction can hide source-specific constraints; clients must follow producer/consumer protocol contracts carefully.
- Potential capture-policy/security variance (e.g., omitted cursors/overlays) means captured output may differ from on-screen composition.
- Cross-protocol dependency (`ext_foreign_toplevel_handle_v1`) introduces compatibility coupling.

### Study notes
- Focus on lifecycle invariants:
  - Factory lifetime vs source lifetime independence.
  - Safe timing of `destroy` for managers and sources.
- Map where `ext_image_capture_source_v1` is consumed elsewhere to understand end-to-end capture flow and permission checks.
- Track future manager additions as the likely extension mechanism for new capturable entities.


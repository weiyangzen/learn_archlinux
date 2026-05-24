# Research: sources/graphics/wayland-protocols/staging/content-type/content-type-v1.xml

Source group: `group-022194-b9b1866d9b5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/content-type/README`

### Purpose
Minimal metadata file naming the protocol (“Content type hint protocol”) and current maintainers.

### Important Symbols / Configuration
- No protocol symbols or config are defined here.
- Maintainer contacts:
  - Emmanuel Gil Peyrot (`@linkmauve`)
  - Xaver Hugl (`@Zamundaaa`)

### Dependencies
- Implicitly tied to the adjacent Wayland protocol XML definition in this directory.
- No runtime/API dependency declared in this README itself.

### Integration Role
- Serves as ownership/context pointer for the staging protocol.
- Useful for governance, review routing, and provenance in protocol evolution.

### Risks
- Very sparse; does not explain versioning or usage constraints by itself.
- Consumers relying only on README may miss critical semantics in XML.

### Study Notes
- Treat as a directory index, not a specification.
- Primary technical source is `content-type-v1.xml`.

---

## FILE: `sources/graphics/wayland-protocols/staging/content-type/content-type-v1.xml`

### Purpose
Defines a **staging Wayland protocol extension** (`content_type_v1`) that lets clients provide a **content-type hint** per `wl_surface` so compositors can optimize presentation behavior/hardware settings.

### Important Symbols / Configuration
- **Protocol name**: `content_type_v1`
- **Interfaces**:
  - `wp_content_type_manager_v1` (v1)
    - `destroy` (destructor)
    - `get_surface_content_type(id, surface)` creates `wp_content_type_v1` bound to a `wl_surface`
    - Error enum: `already_constructed` when surface already has one content-type object
  - `wp_content_type_v1` (v1)
    - `destroy` resets to unspecified (`none`-equivalent semantics, double-buffered behavior preserved)
    - `set_content_type(content_type)` with enum `type`
- **Content type enum (`type`)**:
  - `none=0`, `photo=1`, `video=2`, `game=3`
- **State semantics**:
  - `set_content_type` is **double-buffered state** (applies through `wl_surface.commit` rules)

### Dependencies
- Wayland core object model, especially:
  - `wl_surface`
  - `wl_surface.commit` double-buffering semantics
- Compositor-side policy/hardware integration (e.g., DRM “content type” property) is optional and implementation-defined.
- XML intended for Wayland protocol code generation/tooling in typical protocol build pipelines.

### Integration Role
- Client -> compositor hint channel for presentation tuning:
  - Video: timing/scaling choices to reduce stutter
  - Game: lower-latency presentation preferences
  - Photo: minimal processing paths
- One content-type object per surface ensures unambiguous ownership of the hint state.
- Non-authoritative hint: compositor may ignore or reinterpret based on platform policy/capability.

### Risks
- **Staging warning in spec**: protocol is in testing phase; compatible additions may arrive with interface version bumps, and incompatible changes require new major extension.
- Hint misuse/misclassification by clients can degrade quality/latency rather than improve it.
- Assuming compositor enforcement is unsafe; behavior is explicitly discretionary.
- Lifecycle hazard: object becomes inert when surface is destroyed; client should destroy it to avoid stale object handling.

### Study Notes
- Key behavioral details to remember:
  - Not a hard contract; it is a hint.
  - One `wp_content_type_v1` per `wl_surface` (enforced via `already_constructed`).
  - `destroy` on content object == revert to unspecified content type.
  - Commit-time semantics matter because state is double-buffered.
- For implementation review, verify:
  - Correct object lifecycle with surface teardown
  - Proper commit ordering when switching content type frequently
  - Graceful fallback when compositor ignores the hint.


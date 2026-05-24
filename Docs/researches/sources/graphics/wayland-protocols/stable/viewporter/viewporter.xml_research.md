# Research: sources/graphics/wayland-protocols/stable/viewporter/viewporter.xml

Source group: `group-022188-60b56d0cccfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/stable/viewporter/README`

**Purpose**
- Very brief module descriptor: Viewporter is the Wayland stable extension for surface content cropping/scaling, formerly named `wl_scaler`.

**Important symbols/configuration**
- Naming/history signal: `Viewporter` / `wl_scaler` rename indicates API evolution and compatibility context.
- Maintainer metadata: Pekka Paalanen (Collabora).

**Dependencies**
- Implicit dependency on Wayland protocol ecosystem; this README itself defines no API.

**Integration role**
- Acts as an index/entry hint pointing developers to the protocol definition (`viewporter.xml`) for actual semantics.

**Risks**
- Minimal technical detail here; relying on README alone can cause misunderstanding of error rules and state timing.

**Study notes**
- Treat this file as metadata only; do protocol behavior study in `viewporter.xml`.


## FILE: `sources/graphics/wayland-protocols/stable/viewporter/viewporter.xml`

**Purpose**
- Defines stable Wayland protocol `viewporter` (version 1) for decoupling buffer size from surface size via crop (`source rectangle`) and scale (`destination size`).

**Important symbols/configuration**
- Interface `wp_viewporter`:
  - `get_viewport(id, surface)` creates one `wp_viewport` per `wl_surface`.
  - Error enum: `viewport_exists` if surface already has a viewport.
  - `destroy` unbinds global object only.
- Interface `wp_viewport`:
  - Requests: `set_source(x,y,width,height)`, `set_destination(width,height)`, `destroy`.
  - Error enum:
    - `bad_value`: negative/zero invalid values (except sentinel unsets).
    - `bad_size`: non-integer source size when destination unset and state applied.
    - `out_of_buffer`: source rect outside non-NULL buffer content.
    - `no_surface`: surface already destroyed.
- Unset sentinels:
  - `set_source(-1.0, -1.0, -1.0, -1.0)` unsets source crop.
  - `set_destination(-1, -1)` unsets destination size.
- Ordering of transforms before viewport crop/scale:
  1. `wl_surface.set_buffer_transform`
  2. `wl_surface.set_buffer_scale`
  3. `wp_viewport` crop/scale
- State model: crop/scale is double-buffered and takes effect on `wl_surface.commit`.

**Dependencies**
- Direct protocol dependency on core Wayland objects/methods: `wl_surface`, `wl_surface.attach`, `wl_surface.commit`, buffer transform/scale APIs, `wl_buffer` presence/nullability.
- Uses Wayland fixed-point (`fixed`) and integer (`int`) argument types.

**Integration role**
- Extends per-surface rendering semantics for compositors/clients needing:
  - Cropping without reallocating/reuploading buffers.
  - Scaling to explicit surface-local size independent of raw buffer dimensions.
- Central for toolkit/compositor interoperability where buffer transforms and fractional crop coordinates interact.

**Risks**
- Applying invalid geometry may defer failures until commit-time (double-buffered), making bugs harder to trace.
- Coordinate-space confusion is likely: `set_source` coordinates are after buffer transform/scale, not raw pixel space.
- Fractional source sizes are only valid when destination is set; otherwise `bad_size`.
- Lifecycle hazards: operations after surface destruction trigger `no_surface`; one viewport per surface enforced.

**Study notes**
- Track three independent axes when reasoning: buffer existence, source-set/unset, destination-set/unset.
- Verify commit-time validation paths in client/compositor code, not only request-time argument checks.
- For debugging, map geometry through transform/scale first, then apply viewport math.


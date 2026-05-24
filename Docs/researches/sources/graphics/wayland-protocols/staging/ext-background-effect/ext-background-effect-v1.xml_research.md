# Research: sources/graphics/wayland-protocols/staging/ext-background-effect/ext-background-effect-v1.xml

Source group: `group-022197-7925996ccc79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/staging/ext-background-effect/README`

### Purpose
Tiny metadata stub for the staging protocol, currently labeled as `ext_blur protocol` and listing maintainers.

### Important symbols/configuration
`Maintainers`:
- David Edmundson
- Vlad Zahorodnii
- Xaver Hugl

### Dependencies
No technical dependencies in this file; it is human-facing ownership/context metadata.

### Integration role
Acts as ownership/contact anchor for the corresponding XML protocol definition in the same directory.

### Risks
Name mismatch risk in docs/tooling: README says `ext_blur protocol` while XML protocol is `ext_background_effect_v1`.

### Study notes
Treat this file as provenance/maintainer info, not normative behavior; behavior is defined in XML.


## FILE: `sources/graphics/wayland-protocols/staging/ext-background-effect/ext-background-effect-v1.xml`

### Purpose
Defines a Wayland staging extension (`ext_background_effect_v1`) for compositor-managed background effects (currently blur) behind translucent client surfaces.

### Important symbols/configuration
`ext_background_effect_manager_v1` (v1):
- `capability` bitfield enum: `blur = 1`
- `capabilities(flags)` event: sent on bind and whenever capabilities change
- `get_background_effect(id, surface)`: creates per-surface effect object
- `error.background_effect_exists`: one effect object per `wl_surface`
- `destroy` destructor

`ext_background_effect_surface_v1` (v1):
- `set_blur_region(region | NULL)`: sets/removes blur region
- Region semantics: surface-local coordinates, compositor clips to surface size
- Copy semantics for `wl_region`; region object may be destroyed immediately
- Double-buffered; applied on next `wl_surface.commit`
- `error.surface_destroyed` for use after associated surface destruction
- `destroy` destructor; removal takes effect on next commit

### Dependencies
- Wayland core objects/protocol concepts: `wl_surface`, `wl_region`, `wl_surface.commit`
- Compositor capability/policy implementation (algorithm is compositor-defined)

### Integration role
Client-side protocol hook for visual enhancement of transparent/translucent UI surfaces, while preserving compositor control over support and rendering policy.

### Risks
- Staging warning: protocol is in testing phase; compatibility may evolve via version bumps.
- Runtime capability churn: effects can stop applying if capability disappears.
- Lifecycle pitfalls: requests after surface destruction raise errors; effect changes are commit-gated, not immediate.
- Non-deterministic visual output across compositors due to policy-defined blur algorithm.

### Study notes
Model it as two-level API:
1. Bind manager and track `capabilities` over time.
2. Create one surface-effect object per `wl_surface`, set pending blur region, then commit the surface to apply.


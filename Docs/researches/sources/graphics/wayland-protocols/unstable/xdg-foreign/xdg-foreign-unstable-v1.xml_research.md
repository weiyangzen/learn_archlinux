# Research: sources/graphics/wayland-protocols/unstable/xdg-foreign/xdg-foreign-unstable-v1.xml

Source group: `group-022236-334c30780d3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland-protocols/unstable/xdg-foreign/README`
- **Purpose**: Minimal metadata for the `xdg-foreign` unstable protocol directory.
- **Important symbols/configuration**: Maintainer identity only (`Jonas Ådahl`), no protocol/runtime config.
- **Dependencies**: None directly; acts as human-maintenance pointer.
- **Integration role**: Repository bookkeeping entry for ownership/contact of this protocol family.
- **Risks**: Sparse content; no usage/version guidance here, so implementers must rely on XML specs.
- **Study notes**: Treat this file as provenance, not technical reference.

### `sources/graphics/wayland-protocols/unstable/xdg-foreign/xdg-foreign-unstable-v1.xml`
- **Purpose**: Defines unstable Wayland protocol `xdg_foreign_unstable_v1` for cross-client surface referencing (export/import handles) and parent-child stacking relationships.
- **Important symbols/configuration**:
  - Globals: `zxdg_exporter_v1`, `zxdg_importer_v1`.
  - Export path: `zxdg_exporter_v1.export(surface)` → `zxdg_exported_v1.handle(handle_string)`.
  - Import path: `zxdg_importer_v1.import(handle)` → `zxdg_imported_v1`.
  - Relationship op: `zxdg_imported_v1.set_parent_of(surface)`.
  - Lifecycle signals: `destroy` destructors on all objects; `zxdg_imported_v1.destroyed` async invalidation event.
  - Constraint (doc-level): only `xdg_surface` surfaces should be exported / parented.
- **Dependencies**:
  - Core Wayland object model (`wl_surface`, globals, requests/events/destructors).
  - XDG shell semantics (`xdg_surface.set_parent`) are referenced for behavior.
  - Out-of-band IPC channel required to share handle strings (example: D-Bus).
- **Integration role**:
  - Enables multi-process UI composition (e.g., sandboxed app + external dialog process) while preserving compositor-managed stacking semantics.
  - Acts as protocol contract used by generated client/server bindings from XML.
- **Risks**:
  - Marked unstable/experimental; backward-incompatible revs expected.
  - Security/UX risk around handle sharing: whoever receives handle can import relationship-capable reference.
  - Racy lifetime: imported refs may invalidate asynchronously (`destroyed` event) if exporter side disappears/invalid.
  - v1 lacks explicit protocol error enums for invalid surface types; behavior is more implicit.
- **Study notes**:
  - Model as a capability flow: `export` creates capability token, `import` consumes it.
  - Pay attention to object lifetimes and idempotent cleanup in client code.
  - Compare with v2 for tightened type/error semantics.

### `sources/graphics/wayland-protocols/unstable/xdg-foreign/xdg-foreign-unstable-v2.xml`
- **Purpose**: Successor unstable protocol `xdg_foreign_unstable_v2`, refining v1 with explicit *toplevel-only* semantics and formalized protocol errors.
- **Important symbols/configuration**:
  - Globals: `zxdg_exporter_v2`, `zxdg_importer_v2`.
  - Renamed requests: `export_toplevel`, `import_toplevel` (explicit scope).
  - Error enums:
    - `zxdg_exporter_v2.error.invalid_surface`
    - `zxdg_imported_v2.error.invalid_surface`
  - Objects/events remain analogous: `zxdg_exported_v2.handle`, `zxdg_imported_v2.set_parent_of`, `zxdg_imported_v2.destroyed`.
  - Constraint is explicit/protocol-enforced: surfaces must be `xdg_toplevel`-equivalent.
- **Dependencies**:
  - Same baseline as v1 (`wl_surface`, Wayland object lifecycle).
  - Stronger binding to xdg-toplevel behavior (`xdg_toplevel.set_parent` semantics).
  - Same requirement for external handle transport between clients.
- **Integration role**:
  - More robust compositor/client interop by making invalid-surface cases machine-detectable via protocol errors.
  - Preferred unstable variant when implementing strict validation and clearer failure modes.
- **Risks**:
  - Still unstable; API/name/version may change before stable promotion.
  - Version mismatch risk if one side expects v1 naming and the other v2.
  - Protocol errors can terminate misbehaving clients; callers must validate surface roles before requests.
- **Study notes**:
  - Core delta vs v1: explicit toplevel terminology + formal error surface.
  - Migration checklist: rename request calls, enforce toplevel checks, handle protocol errors, keep `destroyed` handling for async invalidation.


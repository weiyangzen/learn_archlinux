# Research: sources/graphics/wayland-protocols/unstable/linux-explicit-synchronization/linux-explicit-synchronization-unstable-v1.xml

Source group: `group-022228-3abb56b66ccb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wayland-protocols/unstable/linux-explicit-synchronization/README`

**Purpose**
- Minimal protocol stub naming the feature: Linux explicit synchronization via `dma-fence`.
- Declares current maintainers/contact points for protocol ownership.

**Important Symbols / Configuration**
- Feature scope: “Linux explicit synchronization (dma-fence) protocol”.
- Maintainers: Daniel Stone, Alexandros Frantzis.

**Dependencies**
- Human/process dependency on maintainers for spec evolution and review.
- No technical schema content here; actual API contract is in the XML file.

**Integration Role**
- Entry-point metadata for the unstable protocol directory.
- Helps consumers identify who owns protocol behavior/questions.

**Risks**
- README is intentionally sparse; relying on it alone can cause misunderstanding of lifecycle/version/error semantics.

**Study Notes**
- Treat as index metadata only; pair with the XML for all implementation details.


## FILE: `sources/graphics/wayland-protocols/unstable/linux-explicit-synchronization/linux-explicit-synchronization-unstable-v1.xml`

**Purpose**
- Defines unstable Wayland protocol `zwp_linux_explicit_synchronization_unstable_v1` for per-surface explicit sync using Linux `dma_fence` FDs.
- Enables clients to provide acquire fences and receive commit-scoped release notifications/fences.

**Important Symbols / Configuration**
- Global factory: `zwp_linux_explicit_synchronization_v1` (version `2`).
- Per-surface extension: `zwp_linux_surface_synchronization_v1` (version `2`).
- Per-commit release object: `zwp_linux_buffer_release_v1` (version `1`).
- Key requests:
  - Factory: `get_synchronization(surface)`, `destroy`.
  - Surface sync: `set_acquire_fence(fd)`, `get_release(new_id)`, `destroy`.
- Key events on release object (exactly one, both destructor events):
  - `fenced_release(fence fd)`
  - `immediate_release`
- Error enums:
  - Factory: `synchronization_exists`.
  - Surface sync: `invalid_fence`, `duplicate_fence`, `duplicate_release`, `no_surface`, `unsupported_buffer`, `no_buffer`.
- Protocol note: explicitly marked experimental/unstable and **superseded by `linux-drm-syncobj`**.

**Dependencies**
- Wayland core objects: `wl_surface`, `wl_surface.attach`, `wl_surface.commit`, `wl_buffer.release`.
- Linux kernel fence FD semantics (`dma_fence` import/export).
- Buffer ecosystem:
  - Guaranteed for `wp_linux_dmabuf` buffers (v1 behavior).
  - v2 additionally guarantees support for opaque EGL buffers (`EGL_WL_bind_wayland_display`).

**Integration Role**
- Bridges GPU async rendering and compositor consumption with explicit fence handoff.
- Adds double-buffered per-commit sync state to surface commits.
- Coexists with implicit sync and does **not** replace required `wl_buffer.release` events.

**Risks**
- Unstable protocol: backward-incompatible changes possible across protocol/interface renames.
- Strict per-commit constraints: duplicate fence/release requests trigger protocol errors.
- Commit-time validation hazards: `unsupported_buffer` and `no_buffer` can fail late.
- API layering conflict: direct use may collide with EGL/Vulkan integrations that already manage this extension internally (`synchronization_exists`).
- Lifetime hazards: `no_surface` if associated `wl_surface` is destroyed mid-flow.
- Migration risk: new implementations should prefer `linux-drm-syncobj` where available.

**Study Notes**
- Model it as commit-scoped state machine:
  - set optional acquire fence + optional release object -> `wl_surface.commit` -> exactly one release event.
- Remember object ownership/lifetime:
  - Destroying factory/surface-sync does not retroactively cancel already-committed behavior.
  - Release object auto-destroys after event.
- For robust clients, validate FD provenance and enforce one fence + one release request per commit cycle.


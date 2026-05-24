# Research: sources/graphics/wayland-protocols/staging/linux-drm-syncobj/linux-drm-syncobj-v1.xml

Source group: `group-022208-ce3c431f51f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/wayland-protocols/staging/linux-drm-syncobj/README`

### Purpose
Declares this directory as the Wayland **Linux DRM syncobj** staging protocol area and names the maintainer.

### Important symbols/configuration
- Protocol name: `Linux DRM syncobj protocol`
- Maintainer contact:
  - `Simon Ser <contact@emersion.fr>`
  - handle: `@emersion`

### Dependencies
- Implies dependency on the accompanying XML protocol spec (`linux-drm-syncobj-v1.xml`) for actual interface details.

### Integration role
- Serves as minimal ownership/entry metadata for protocol consumers and contributors.

### Risks
- No behavioral spec here; relying on README alone is insufficient for implementation decisions.

### Study notes
- Treat this file as provenance/ownership only; all technical semantics are in the XML.

---

## `sources/graphics/wayland-protocols/staging/linux-drm-syncobj/linux-drm-syncobj-v1.xml`

### Purpose
Defines Wayland protocol `linux_drm_syncobj_v1` for **explicit GPU buffer synchronization** using Linux DRM syncobj timelines, replacing implicit sync assumptions with explicit acquire/release points.

### Important symbols/configuration
- Global/factory interface: `wp_linux_drm_syncobj_manager_v1` (v1)
  - `get_surface(id, wl_surface)` creates per-surface sync extension.
  - `import_timeline(id, fd)` imports DRM syncobj timeline FD.
  - Errors: `surface_exists`, `invalid_timeline`.
- Timeline object: `wp_linux_drm_syncobj_timeline_v1`
  - Represents imported sync timeline.
  - `destroy` does not unset already-submitted points.
- Per-surface extension: `wp_linux_drm_syncobj_surface_v1`
  - Requests: `set_acquire_point`, `set_release_point`, `destroy`.
  - Point format: 64-bit value split as `point_hi` + `point_lo`.
  - Double-buffered semantics: points apply on next `wl_surface.commit`.
  - Errors: `no_surface`, `unsupported_buffer`, `no_buffer`, `no_acquire_point`, `no_release_point`, `conflicting_points`.
- Protocol status warning:
  - In `staging/testing`; backward-compatible changes possible with version bumps, incompatible changes require new major extension.

### Dependencies
- Wayland core objects/protocol flow:
  - `wl_surface.attach` + `wl_surface.commit`
  - `wl_buffer.release` semantics become undefined while syncobj surface object lives.
- Linux DRM syncobj kernel/userspace model and importable `drm_syncobj` FD.
- Guaranteed support for buffers from `linux-dmabuf` protocol (any version); other buffer types compositor-defined.

### Integration role
- Client side:
  - Import timelines, then per-commit set both acquire+release points when attaching non-null buffers.
- Compositor side:
  - Wait on acquire point before sampling.
  - Signal release point when done with buffer use for that commit.
- API stack interaction:
  - EGL/Vulkan integrations may own this internally; direct app use on same `wl_surface` can conflict (`surface_exists`).

### Risks
- Correctness hazards:
  - Missing buffer/points on commit triggers protocol errors (`no_buffer`, `no_*_point`).
  - Same timeline for acquire and release requires strict `acquire < release`.
- Ordering hazard:
  - Release points may signal out of commit order; reusing one release timeline across multiple buffers can cause premature safe-to-reuse assumptions.
- Behavioral ambiguity:
  - With object alive, implicit sync may be ignored and `wl_buffer.release` timing/meaning is undefined.
- Lifecycle hazard:
  - Surface destruction while using extension triggers `no_surface`.

### Study notes
- Key mental model: explicit sync state is **commit-scoped double-buffered metadata** attached to the currently pending buffer.
- Implementation checklist:
  - Ensure per-commit pairing discipline (non-null buffer iff both points set).
  - Prefer distinct release timelines per buffer (as spec strongly recommends).
  - Handle protocol errors as fatal protocol misuse cases, not recoverable runtime warnings.
- Because this is staging v1, track upstream protocol revisions before hardening ABI assumptions.


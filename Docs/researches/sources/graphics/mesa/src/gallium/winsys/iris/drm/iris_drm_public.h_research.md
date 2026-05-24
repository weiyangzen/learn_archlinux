# Research: sources/graphics/mesa/src/gallium/winsys/iris/drm/iris_drm_public.h

Source group: `group-021358-88feccdd86cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/winsys/iris/drm/iris_drm_public.h`

**Purpose**
- Public winsys-facing header for Iris DRM integration points in Gallium.
- Declares minimal API for screen creation and virtio native-context probing.

**Important symbols / configuration**
- `iris_drm_screen_create(int drm_fd, const struct pipe_screen_config *config)`
- `iris_drm_probe_nctx(int fd, const struct virgl_renderer_capset_drm *caps)`
- Forward declarations keep compile coupling low: `pipe_screen`, `pipe_screen_config`, `virgl_renderer_capset_drm`.

**Dependencies**
- Only `stdbool.h` directly.
- Type contracts depend on Gallium (`pipe_screen*`) and virgl/virtio DRM capset structures.

**Integration role**
- Serves as the boundary between Iris DRM winsys implementation and external callers (likely loader/winsys selection paths).

**Risks**
- Very thin API surface means behavior is defined entirely in `.c`; callers must obey FD lifetime/validity expectations not documented here.
- No explicit ABI/versioning hints in this header.

**Study notes**
- Track all callsites of `iris_drm_probe_nctx` to understand driver-selection flow under virtio.
- Cross-read with `iris_screen_create` definition for actual screen init semantics.

---

## FILE: `sources/graphics/mesa/src/gallium/winsys/iris/drm/iris_drm_winsys.c`

**Purpose**
- Implements Iris DRM public entrypoints.
- Provides virtio native-context capability filter for Intel/Iris support.

**Important symbols / configuration**
- `extern struct pipe_screen *iris_screen_create(...)`: delegated backend constructor.
- `iris_drm_screen_create(...)`: direct wrapper returning `iris_screen_create(...)`.
- `iris_drm_probe_nctx(...)`: decision logic:
  - Compile-time gate: `#ifdef HAVE_INTEL_VIRTIO`.
  - Requires `caps->context_type == VIRTGPU_DRM_CONTEXT_I915`.
  - Runtime disable knob: `INTEL_VIRTIO_DISABLE` via `debug_get_bool_option`.
  - Validates PCI ID with `intel_get_device_info_from_pci_id`.
  - Rejects `devinfo.ver < 8` and `INTEL_PLATFORM_CHV`; otherwise accepts.

**Dependencies**
- Intel device info helpers: `intel/dev/intel_device_info.h`.
- Mesa util option parsing: `util/os_file.h` (for debug option access used here).
- Virtio GPU DRM context constants: `virtio/virtio-gpu/drm_hw.h`.
- Public API header: `iris_drm_public.h`.

**Integration role**
- Bridges virtio-exposed DRM capsets to Iris eligibility checks.
- Ensures only supported Intel generations/platforms route into Iris in virtio native-context mode.

**Risks**
- Hard-coded policy (`ver >= 8`, non-CHV) can become stale as support matrix evolves.
- Behavior fully disabled when `HAVE_INTEL_VIRTIO` is off, which may surprise integrators if build options differ.
- Relies on capset correctness; malformed/unknown PCI IDs fail closed.

**Study notes**
- Verify where `HAVE_INTEL_VIRTIO` is set in build configuration to understand feature availability.
- Check how `virgl_renderer_capset_drm` is populated upstream to assess trust/validation boundaries.

---

## FILE: `sources/graphics/mesa/src/gallium/winsys/iris/drm/meson.build`

**Purpose**
- Defines static library target for Iris DRM winsys implementation.

**Important symbols / configuration**
- Target: `libiriswinsys = static_library('iriswinsys', files('iris_drm_winsys.c'), ...)`.
- Visibility: `gnu_symbol_visibility : 'hidden'`.
- Includes: `inc_src`, `inc_include`, `inc_gallium`, `inc_gallium_aux`, `inc_gallium_drivers`.
- Dependencies: `idep_intel_dev`, `idep_mesautil`.
- Link-time internal dependency: `link_with : [libintel_dev]`.

**Dependencies**
- Build-time ties to Intel device-info library and Mesa util components.
- Static link composition suggests this winsys is consumed internally by larger Gallium/Mesa targets.

**Integration role**
- Build-system hook that packages the DRM winsys probe/screen glue into Mesa’s internal linkage graph.

**Risks**
- Hidden symbol visibility can break unintended external symbol use (good for hygiene, risky for out-of-tree consumers relying on internals).
- Dependency/link order changes in Meson could affect symbol resolution for Intel helpers.

**Study notes**
- Inspect parent Meson files to see where `libiriswinsys` is linked into final drivers.
- Confirm whether `HAVE_INTEL_VIRTIO` toggling is coordinated with this target’s inclusion to avoid dead-path builds.


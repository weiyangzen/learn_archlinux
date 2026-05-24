# Research: sources/graphics/mesa/src/gallium/winsys/crocus/drm/crocus_drm_public.h

Source group: `group-021352-bfc20c919f7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/winsys/crocus/drm/crocus_drm_public.h`

- **Purpose**: Public winsys-facing header for Crocus DRM entry points. Declares creation/probe APIs used by other Gallium/VirtIO integration code.
- **Important symbols / configuration**:
- `crocus_drm_screen_create(int drm_fd, const struct pipe_screen_config *config)`: constructs a `pipe_screen` from a DRM fd and Gallium screen config.
- `crocus_drm_probe_nctx(int fd, const struct virgl_renderer_capset_drm *caps)`: capability/probe gate for native context support.
- Forward declarations keep compile coupling low: `pipe_screen`, `pipe_screen_config`, `virgl_renderer_capset_drm`.
- **Dependencies**: only `<stdbool.h>` directly; relies on external type definitions from Gallium/Virgl headers at include sites.
- **Integration role**: narrow ABI boundary between Crocus DRM winsys implementation and callers (likely loader/virtgpu paths).
- **Risks**:
- API is minimal and pointer-heavy; misuse/null invalid lifetime errors are possible at call sites.
- Probe API takes `fd` but implementation may not use it for all checks, so callers should not assume fd validation occurs.
- **Study notes**:
- Track all call sites of both functions to understand full screen init and probe flow.
- Verify whether this header is consumed outside Crocus to assess ABI stability expectations.

## FILE: `sources/graphics/mesa/src/gallium/winsys/crocus/drm/crocus_drm_winsys.c`

- **Purpose**: Implements Crocus DRM winsys creation and virtio native-context compatibility probing.
- **Important symbols / configuration**:
- `crocus_drm_screen_create`: duplicates incoming fd via `os_dupfd_cloexec` and passes duplicated fd to `crocus_screen_create`; returns `NULL` on dup failure.
- `crocus_drm_probe_nctx` (under `HAVE_INTEL_VIRTIO`):
- Requires `caps->context_type == VIRTGPU_DRM_CONTEXT_I915`.
- Honors env/debug switch `INTEL_VIRTIO_DISABLE` (hard-off).
- Resolves device info from PCI ID (`caps->u.intel.pci_device_id`) via `intel_get_device_info_from_pci_id`.
- Rejects hardware with `devinfo.ver > 8`.
- For Gen8 (`ver == 8`), allows only CHV unless env `CROCUS_GEN8` is set.
- Without `HAVE_INTEL_VIRTIO`, always returns `false`.
- **Dependencies**:
- Intel device metadata: `intel/dev/intel_device_info.h`.
- Mesa util fd helper: `util/os_file.h`.
- Virtio DRM context constants/capset layout: `virtio/virtio-gpu/drm_hw.h`.
- Crocus screen constructor: `crocus/crocus_screen.h`.
- Debug/env utilities (`debug_get_bool_option`, `getenv`) from broader Mesa/runtime libc.
- **Integration role**:
- `screen_create` is fd ownership/lifetime handoff boundary into Crocus.
- `probe_nctx` is the feature gate deciding whether Crocus can back a virtgpu native context for given caps/device.
- **Risks**:
- Probe logic is policy-heavy and hardware-version constrained; may silently disable support for newer/unsupported IDs.
- Gen8 override via `CROCUS_GEN8` can force-enable paths that may be unstable on non-CHV platforms.
- Capability struct assumptions (`caps->u.intel...`) rely on correct context type and valid capset data.
- **Study notes**:
- Compare this policy to Iris/i915 winsys probe logic for divergence.
- Check who sets `INTEL_VIRTIO_DISABLE` / `CROCUS_GEN8` in deployment and test infra.
- Confirm resource ownership expectations of duplicated fd in `crocus_screen_create` teardown paths.

## FILE: `sources/graphics/mesa/src/gallium/winsys/crocus/drm/meson.build`

- **Purpose**: Build definition for Crocus DRM winsys static library.
- **Important symbols / configuration**:
- Defines static library `libcrocuswinsys` from `crocus_drm_winsys.c`.
- Includes Gallium/Mesa source include dirs (`inc_src`, `inc_include`, `inc_gallium`, `inc_gallium_aux`, `inc_gallium_drivers`).
- Uses `gnu_symbol_visibility : 'hidden'` to limit exported symbols.
- Declares dependencies: `dep_valgrind`, `idep_intel_dev`, `idep_mesautil`.
- Links with `libintel_dev`.
- **Dependencies**: build-time dependency graph ties this unit to Intel device lib and Mesa util infrastructure.
- **Integration role**: packages the DRM winsys implementation as a reusable internal static component for Crocus driver assembly.
- **Risks**:
- Hidden visibility can break expected linkage if external consumers rely on non-explicit exports.
- Build toggles elsewhere (for `HAVE_INTEL_VIRTIO`) can materially change runtime behavior without changes in this file.
- **Study notes**:
- Trace where `libcrocuswinsys` is linked into final driver targets to understand symbol resolution and feature composition.
- Check Meson options controlling `HAVE_INTEL_VIRTIO` and Intel dev dependency availability.


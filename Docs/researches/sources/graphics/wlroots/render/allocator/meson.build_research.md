# Research: sources/graphics/wlroots/render/allocator/meson.build

Source group: `group-022302-586ac462f972`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/render/allocator/allocator.c`
- Purpose: Defines allocator base lifecycle and allocator auto-selection policy across backend/renderer capabilities.
- Important symbols/configuration: `wlr_allocator_init`, `wlr_allocator_destroy`, `wlr_allocator_create_buffer`, `wlr_allocator_autocreate`, `reopen_drm_node`; compile-time gates `WLR_HAS_GBM_ALLOCATOR` and `WLR_HAS_UDMABUF_ALLOCATOR`; caps like `WLR_BUFFER_CAP_DMABUF`, `WLR_BUFFER_CAP_SHM`, `WLR_BUFFER_CAP_DATA_PTR`.
- Dependencies: wlroots backend/renderer interfaces, DRM (`drmIsMaster`, lease/auth APIs, node-name helpers), allocator backends (`gbm`, `shm`, `drm_dumb`, `udmabuf`).
- Integration role: Central decision point for picking one allocator in order: GBM -> SHM -> DRM dumb -> UDMABUF, based on runtime caps and available DRM FD.
- Risks: `reopen_drm_node` failure returns `NULL` early in GBM/DRM-dumb branches (can skip later fallbacks); cap checks use non-zero overlap (`caps & mask`) rather than strict mask containment; correctness relies on buffer impl assertions matching advertised caps.
- Study notes: Reopen/auth path exists to avoid GEM handle refcount issues and to ensure access when reopening primary nodes under DRM master.

### `sources/graphics/wlroots/render/allocator/drm_dumb.c`
- Purpose: Implements allocator backed by DRM dumb buffers with both CPU pointer access and DMABUF export.
- Important symbols/configuration: `wlr_drm_dumb_allocator_create`, `create_buffer`, `drm_dumb_buffer_begin_data_ptr_access`, `buffer_get_dmabuf`; accepts only `DRM_FORMAT_MOD_INVALID`/`DRM_FORMAT_MOD_LINEAR`; allocator caps are `DATA_PTR | DMABUF`.
- Dependencies: libdrm dumb-buffer APIs (`drmModeCreateDumbBuffer`, `drmModeMapDumbBuffer`, `drmModeDestroyDumbBuffer`, `drmPrimeHandleToFD`), pixel-format helpers.
- Integration role: Runtime fallback when DMABUF+DATA_PTR are needed and compositor has DRM master on a primary node.
- Risks: No support for block-compressed formats; lifetime coupling is subtle (allocator destroy detaches buffers and closes allocator FD, so late buffer destruction cannot call dumb-buffer destroy on that FD); modifier support intentionally narrow.
- Study notes: Cleanup path uses `wlr_buffer_drop` to funnel errors through normal buffer destruction logic.

### `sources/graphics/wlroots/render/allocator/gbm.c`
- Purpose: Implements GBM allocator producing DMABUF-exportable buffers, including multi-plane export.
- Important symbols/configuration: `wlr_gbm_allocator_create`, `create_buffer`, `export_gbm_bo`; tries `gbm_bo_create_with_modifiers` first, then fallback `gbm_bo_create`; allocator cap is `DMABUF`.
- Dependencies: GBM (`gbm_device`, `gbm_bo_*`), libdrm PRIME capability check (`DRM_CAP_PRIME` with `DRM_PRIME_CAP_EXPORT`), wlroots format set utilities.
- Integration role: Preferred path in `autocreate` when backend/renderer both support DMABUF and DRM FD exists.
- Risks: Modifier fallback behavior is nuanced (implicit modifier path forces `INVALID`/`LINEAR` compatibility values); creation can fail if only explicit modifiers are acceptable and driver path lacks support.
- Study notes: Destructor order is deliberate: BOs are cleared before `gbm_device_destroy` to avoid dangling GBM object ownership.

### `sources/graphics/wlroots/render/allocator/meson.build`
- Purpose: Build-time feature selection for allocator implementations.
- Important symbols/configuration: option `allocators`; `auto` behavior tied to `auto_features`; optional `gbm` dependency `>=21.1`; udmabuf capability probes for `memfd_create`, `F_ADD_SEALS`, and `<linux/udmabuf.h>`.
- Dependencies: Meson feature options, compiler capability checks (`cc.has_function`, `cc.has_define`, `cc.has_header`), system GBM/libc/kernel headers.
- Integration role: Controls inclusion of `gbm.c` and `udmabuf.c`, and feature flags (`gbm-allocator`, `udmabuf-allocator`) that map to compile-time macros used in `allocator.c`.
- Risks: `auto` behavior changes meaning based on global `auto_features`; explicit `udmabuf` request hard-fails build if kernel/userspace prerequisites are missing.
- Study notes: `allocator.c`, `shm.c`, and `drm_dumb.c` are always built; GBM/UDMABUF are additive.

### `sources/graphics/wlroots/render/allocator/shm.c`
- Purpose: Minimal shared-memory allocator for CPU-accessible buffers.
- Important symbols/configuration: `wlr_shm_allocator_create`, `allocator_create_buffer`, `buffer_get_shm`, `shm_buffer_begin_data_ptr_access`; allocator caps are `DATA_PTR | SHM`.
- Dependencies: pixel-format metadata (`drm_get_pixel_format_info`, `pixel_format_info_min_stride`), shm file helper `allocate_shm_file`, `mmap`.
- Integration role: Generic fallback in `autocreate` when backend/renderer both expose SHM/data-pointer support.
- Risks: TODOs note missing explicit alignment strategy; uses simple `stride * height` sizing with no visible overflow guard in this unit; ignores DRM modifier set details.
- Study notes: Buffer model is straightforward: one fd per buffer, mapped writable memory, no DMABUF export.

### `sources/graphics/wlroots/render/allocator/udmabuf.c`
- Purpose: Linux-specific allocator that backs memory with `memfd` and exports it as DMABUF via `/dev/udmabuf`, while also exposing SHM attributes.
- Important symbols/configuration: `wlr_udmabuf_allocator_create`, `allocator_create_buffer`, `UDMABUF_CREATE` ioctl path; allocator caps are `SHM | DMABUF`; `_GNU_SOURCE` enabled for `memfd_create` and seals.
- Dependencies: kernel udmabuf API (`linux/udmabuf.h`, `/dev/udmabuf`), `memfd_create`, `ftruncate`, `fcntl(F_ADD_SEALS)`, `ioctl`.
- Integration role: Fallback path in `autocreate` when SHM+DMABUF caps are available but no DRM FD is available.
- Risks: Linux- and kernel-feature-specific; no direct `DATA_PTR` access hooks; forces linear single-plane DMABUF metadata regardless of broader modifier possibilities.
- Study notes: Explicit page-size rounding is required before `UDMABUF_CREATE`, and seals prevent shrink/reseal races on the backing memfd.


# Research: sources/graphics/mesa/src/intel/vulkan/anv_internal_kernels.c

Source group: `group-021555-11399bfb3f2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/vulkan/anv_image.c`

**Purpose**
- Core ANV Vulkan image lifecycle: image creation/init, memory binding layout, aux/compression policy, sparse/image requirements, bind/unbind paths, subresource layout queries, and fast-clear/aux-state policy decisions.

**Important symbols/configuration**
- Memory layout helpers: `image_binding_grow`, `memory_range_merge`, `add_surface`, `add_primary_surface`.
- Aux/compression selection: `anv_image_choose_isl_surf_usage`, `add_aux_surface_if_supported`, `anv_formats_ccs_e_compatible`.
- DRM modifier paths: `add_all_surfaces_explicit_layout`, `add_all_surfaces_implicit_layout`, `check_drm_format_mod`, `choose_drm_format_mod`.
- Public API entrypoints: `anv_CreateImage`, `anv_DestroyImage`, `anv_BindImageMemory2`, `anv_GetImageMemoryRequirements2`, `anv_GetDeviceImageMemoryRequirements`, sparse variants, subresource layout variants.
- Layout policy engines: `anv_layout_to_aux_state`, `anv_layout_to_aux_usage`, `anv_layout_to_fast_clear_type`, `anv_can_fast_clear_color`, `anv_can_hiz_clear_image`.
- Platform/workaround controls are heavily generation-gated (`devinfo->ver`, `verx10`) and driconf-driven flags (e.g., FCV disable, modifier behavior).

**Dependencies**
- ISL surface/tiling/aux infrastructure, DRM modifier metadata (`isl_drm_modifier_*`), aux-map (`intel_aux_map`), Vulkan util helpers (`vk_*`), WSI/Android import paths, AV1 tables for video metadata buffers.

**Integration role**
- Sits between Vulkan image semantics and Intel hardware memory/tile/compression constraints.
- Produces consistent binding/alignment info consumed by memory allocation, bind, surface-state setup, and command-buffer barrier/resolve logic.
- Central contract point for external memory, modifiers, sparse, host-transfer, and video image extras.

**Risks**
- Very high complexity and branch density; easy regression in one platform path while fixing another.
- Subtle correctness hazards around aux enable/disable transitions, explicit modifier plane offsets, and per-generation fast-clear rules.
- Binding/private BO lifetime + swapchain/native buffer import paths are fragile ownership areas.

**Study notes**
- Trace creation flow first: `anv_image_init` → surface adders → aux adders → checks.
- Then trace runtime policy use: layout-to-aux/fast-clear functions and bind-time CCS fallback logic.
- Keep a quick matrix by generation (<=11, 12/12.5, >=20) for aux/FCV/flat-CCS behavior.

---

## `sources/graphics/mesa/src/intel/vulkan/anv_image_host_copy.c`

**Purpose**
- Implements `VK_EXT_host_image_copy` operations for ANV: host↔image and image↔image copies, including tiled-linear conversions and format-emulation fallbacks.

**Important symbols/configuration**
- Coordinate/block conversions: `vk_offset3d_to_el`, `vk_extent3d_to_el`, reverse helpers.
- Core copier: `anv_copy_image_memory` (linear and tiled paths, flush/invalidate on non-coherent host mappings).
- Pitch calculations: `calc_mem_row_pitch_B`, `calc_mem_height_pitch_B`.
- Format workaround path: `needs_temp_copy`, `copy_intermediate`, callbacks:
  - `rgb_rgba_conversion_callback` (RGB↔RGBA)
  - `astc_decompression_callback` (ASTC emulation path)
- API entrypoints: `anv_CopyMemoryToImage`, `anv_CopyImageToMemory`, `anv_CopyImageToImage`, `anv_TransitionImageLayout` (no-op).

**Dependencies**
- ISL tiled memcpy helpers, format layout metadata, ASTC unpack utility, host map state from image bindings.

**Integration role**
- Uses image/binding state produced by `anv_image.c` (host_map, offsets, plane formats).
- Provides CPU fallback/host path without command-buffer GPU copy submission.

**Risks**
- Temporary buffer sizing is fixed (`TMP_BUFFER_SIZE=4096`), so correctness depends on tiling chunk logic staying within tile-sized copies.
- Complex branch interaction between memcpy mode, tiled mode, RGB conversion, and ASTC emulation.
- Host cache coherency correctness depends on BO flags and flush path conditions.

**Study notes**
- Verify data-path matrix: {memcpy vs tiled} × {normal vs temp RGB vs ASTC emu}.
- Focus on per-region offset/extent conversions and layer/z iteration correctness.

---

## `sources/graphics/mesa/src/intel/vulkan/anv_image_view.c`

**Purpose**
- Builds and destroys ANV image views and their hardware surface states for sampling/storage use cases.

**Important symbols/configuration**
- Swizzle remap: `remap_swizzle`.
- Surface state population: `anv_image_fill_surface_state`:
  - picks plane (including hidden emulation plane),
  - resolves aux/clear-color addresses,
  - fills ISL state (`isl_surf_fill_state`),
  - handles compressed→uncompressed view remap.
- View init/finish: `anv_image_view_init`, `anv_image_view_finish`.
- Vulkan entrypoints: `anv_CreateImageView`, `anv_DestroyImageView`.

**Dependencies**
- Image metadata from `anv_image.c` (planes, aux usage, clear-color policy).
- ISL view/surface state encoding and ANV surface-state allocation pools/streams.

**Integration role**
- Bridges API-level VkImageView info to GPU-ready surface state blobs for descriptor and render paths.
- Encodes layout-dependent aux usage for general vs optimal sampler/storage states.

**Risks**
- Emulated-format redirection to hidden plane is subtle; mismatched bpp/format assumptions can break storage or sampled views.
- Aux/clear address bit packing relies on hardware-specific state-field behavior.

**Study notes**
- Read alongside layout policy functions in `anv_image.c` to understand `general_aux_usage` vs `optimal_aux_usage`.
- Track where `surface_state_stream` ownership changes free behavior.

---

## `sources/graphics/mesa/src/intel/vulkan/anv_instance.c`

**Purpose**
- Vulkan instance-level initialization for ANV: extension exposure, driconf/debug option parsing, and instance create/destroy/procaddr plumbing.

**Important symbols/configuration**
- DRI option table: `anv_dri_options` (large set of perf/debug/quality knobs).
- Debug flag parsing: `debug_control`, global `anv_debug`, `process_anv_debug_variable_once`.
- Instance extension table: `instance_extensions` (platform-conditional WSI/surface extensions).
- Key functions: `anv_init_dri_options`, `anv_CreateInstance`, `anv_DestroyInstance`, `anv_GetInstanceProcAddr`, `vk_icdGetInstanceProcAddr`.

**Dependencies**
- Mesa driconf framework, Vulkan common instance helpers, WSI entrypoints, Intel debug processing.

**Integration role**
- Central place where runtime behavior toggles (driconf + ANV_DEBUG) are latched into `anv_instance` fields used across device/image/pipeline paths.
- Controls exposed instance extension surface area and startup wiring.

**Risks**
- Option default/validation drift can silently change behavior across apps/platforms.
- Engine-specific special case (`DXVK` detection) can be fragile if app metadata conventions change.

**Study notes**
- Build a map from driconf keys to downstream fields/usages (e.g., image compression/FCV toggles).
- Keep platform-ifdef extension matrix handy when debugging loader/platform issues.

---

## `sources/graphics/mesa/src/intel/vulkan/anv_internal_kernels.c`

**Purpose**
- JIT-compiles, caches, and retrieves ANV internal shaders/kernels used for driver-internal operations (query copy, memcpy, DGC paths, etc.).

**Important symbols/configuration**
- NIR transform/helper passes: `lower_base_workgroup_id`, preprocessing and optimization pipeline in `compile_shader`.
- Send/spill validation: `check_sends` + per-kernel expected send counts.
- Internal kernel catalog in `anv_device_get_internal_shader` with per-kernel stage/local size/send expectations.
- Cache integration: search existing kernel first, compile/upload on miss.
- Device hooks: `anv_device_init_internal_kernels`, `anv_device_finish_internal_kernels`.

**Dependencies**
- Intel compiler stack (NIR, BRW compiler), internal shader call table (`anv_genX(...call_internal_shader)`), ANV kernel upload/cache infra.

**Integration role**
- Provides on-demand internal executable code blobs to command paths needing built-in shaders.
- Acts as a quality gate by asserting spill/send expectations for simpler kernels.

**Risks**
- Compiler/pipeline pass changes can break send-count assumptions, causing assert failures in debug/development configurations.
- Error path typo (`"Unable to compiler internal kernel"`) is minor but indicates low-polish edge.

**Study notes**
- Useful debug entry: compare catalog `send_count` expectations with stats on new hardware generations.
- Track which kernels are marked “too complex” (`send_count=0`) since they intentionally skip strict send assertions.


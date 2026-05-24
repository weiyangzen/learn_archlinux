# Research: sources/graphics/mesa/src/broadcom/vulkan/v3dv_meta_common.h

Source group: `group-020828-d65abc2ca3c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/broadcom/vulkan/v3dv_image.c`

- **Purpose**
  - Core Vulkan image/image-view/buffer-view lifecycle for Broadcom V3D (`vkCreateImage`, layout computation, subresource layout queries, destroy paths).
  - Encodes V3D-specific tiling and mip/slice memory layout (RASTER, LT, UBLINEAR, UIF with/without XOR).

- **Important symbols / configuration**
  - `v3d_get_ub_pad`, `v3d_get_dimension_mpad`: hardware padding math for UIF and mip POT alignment.
  - `v3d_setup_plane_slices` / `v3d_setup_slices`: per-plane/per-mip offsets, strides, tiling mode, alignment, total size.
  - `v3dv_update_image_layout`: applies DRM modifier (`LINEAR` vs `BROADCOM_UIF`) and optional explicit plane layouts.
  - `v3dv_layer_offset`: unified address calculation for 2D array/cube vs 3D slices.
  - `create_image_view`: plane selection, depth/stencil reinterpretation handling, swizzle composition, prepacked texture state.
  - Uses constants from limits (`V3D_UIFCFG_PAGE_SIZE`, page-cache row macros) and hardware format table (`v3dv_format_table.h`).

- **Dependencies**
  - Vulkan common helpers (`vk_image_*`, `vk_find_struct_const`, Android helpers).
  - DRM format modifiers (`drm_fourcc`), Mesa util math/format helpers.
  - Device-version dispatch (`v3d_X(...)`) for format/internal-type packing and descriptor state generation.
  - WSI path (`wsi_common_*`) and optional simulator-specific stride alignment.

- **Integration role**
  - Sits between Vulkan API objects and hardware memory layout programming.
  - Feeds metadata used later by command buffer/image ops (clear/copy/sampling/render attachments).
  - Ensures external memory/import paths (DRM modifier explicit layouts, Android AHB/ANB) map into driver-internal slice model.

- **Risks / sharp edges**
  - High complexity in tiling transitions and alignment rules across mips; easy regression in UB/UIF thresholds.
  - Strict explicit-plane-layout validation (`offset/rowPitch/arrayPitch/depthPitch`) can fail image creation on subtle mismatch.
  - 32-bit max resource size guard (`offset > 0xffffffff`) can reject large images even if host memory exists (spec-allowed).
  - Shadow-image recursive destruction path must remain cycle-safe and consistent with disjoint bindings.

- **Study notes**
  - Read this together with `v3dv_limits.h` UIF constants and `common/v3d_tiling.h`.
  - Trace one concrete image case (2D MSAA, multi-mip, UIF) through `v3d_setup_plane_slices` to understand mode switches.
  - Compare `GetImageSubresourceLayout2KHR` calculations against Vulkan spec language for disjoint planes.

---

### `sources/graphics/mesa/src/broadcom/vulkan/v3dv_image.h`

- **Purpose**
  - Public/internal definitions for V3DV image, image view, buffer, and buffer view objects plus helper APIs.

- **Important symbols / configuration**
  - `v3dv_plane_from_aspect`, `v3dv_image_aspect_to_plane`: aspect-to-plane mapping helpers.
  - `struct v3d_resource_slice`: per-mip layout (offset/stride/size/tiling/UB pad).
  - `struct v3dv_image`: per-plane memory binding, size/alignment, format, shadow image support, WSI flag.
  - `struct v3dv_image_view`: per-plane swizzle/internal format info and prepacked texture shader state.
  - Handle-cast macros (`VK_DEFINE_NONDISP_HANDLE_CASTS`) define object plumbing.

- **Dependencies**
  - Depends on Vulkan common image abstractions (`vk_image.h`) and V3D limits/tiling definitions.
  - Function declarations tie into format helpers, TFU compatibility logic, and layout update path in `v3dv_image.c`.

- **Integration role**
  - Contract layer shared by image creation, descriptor packing, sampling, meta operations, and memory binding code.
  - Centralizes data structures that command buffer and meta paths read during rendering/copies/clears.

- **Risks / sharp edges**
  - Aspect mapping assumes single-plane aspect usage in many call paths; misuse can hit `UNREACHABLE`.
  - `uint32_t` fields for some offsets/sizes coexist with `uint64_t` totals; boundary auditing is important.
  - Comments indicate subtle semantics for disjoint/non-disjoint memory; easy to break with refactors.

- **Study notes**
  - Keep a field map of `v3dv_image.planes[]` members and where each is written/read.
  - Verify how `shadow` image/view are created and consumed in linear-texture sampling paths.

---

### `sources/graphics/mesa/src/broadcom/vulkan/v3dv_limits.h`

- **Purpose**
  - Driver-wide hard limits and hardware-derived constants (descriptor counts, queue limits, UIF/page-cache geometry, packet sizes).

- **Important symbols / configuration**
  - API limits: `MAX_*` resources, push constants, descriptor/buffer/image caps.
  - Plane and allocation limits: `V3DV_MAX_PLANE_COUNT`, `MAX_MEMORY_ALLOCATION_SIZE`.
  - UIF constants: `V3D_UIFCFG_*`, `V3D_PAGE_CACHE_SIZE`, `PAGE_UB_ROWS*`, used in image slice layout logic.
  - Prepacked state lengths: `V3DV_TEXTURE_SHADER_STATE_LENGTH`, sampler/blend/stencil packet sizes.

- **Dependencies**
  - Pulls from DRM uapi (`v3d_drm.h`) and OS detection (`DETECT_OS_ANDROID` queue count switch).

- **Integration role**
  - Feeds compile-time sizing and runtime layout math across image, descriptor, and meta subsystems.

- **Risks / sharp edges**
  - Any constant drift vs hardware/uapi causes systemic corruption (layout, packet overflow, invalid limits reporting).
  - Android/non-Android queue split (`V3DV_MAX_QUEUES`) affects scheduling assumptions.

- **Study notes**
  - Cross-reference UIF-related macros with `v3d_get_ub_pad` / UIF XOR selection in `v3dv_image.c`.
  - Check static assertions elsewhere that validate packet-size constants.

---

### `sources/graphics/mesa/src/broadcom/vulkan/v3dv_meta_clear.c`

- **Purpose**
  - Implements clear operations:
    - `CmdClearColorImage` / `CmdClearDepthStencilImage` via TLB/meta job path.
    - `CmdClearAttachments` via draw-based meta pipelines in current render pass.

- **Important symbols / configuration**
  - `clear_image_tlb`: creates GPU CL jobs to clear image subresources level-by-level/layer-by-layer.
  - NIR shader builders: `get_clear_rect_vs`, `get_clear_rect_gs`, `get_color_clear_rect_fs`, `get_depth_clear_rect_fs`.
  - Pipeline creation/caching: `get_color_clear_pipeline`, `get_depth_clear_pipeline` with hash-key builders.
  - Pipeline layouts:
    - Color clear layout push constants: fragment 16 bytes + geometry 4 bytes.
    - Depth clear layout push constants: fragment 4 bytes + geometry 4 bytes.
  - Meta cache lifecycle: `v3dv_meta_clear_init/finish`.

- **Dependencies**
  - Command buffer/job infrastructure, render-pass/subpass metadata, format conversion helpers, NIR and Vulkan shader module conversion.
  - `v3dv_meta_common.h` framebuffer helper and device-version dispatch functions.

- **Integration role**
  - Bridge between Vulkan clear commands and either hardware TLB fast clear path or fallback draw-based meta clear.
  - Interacts with dynamic state save/restore and occlusion query pause/resume around meta draws.

- **Risks / sharp edges**
  - **Potential bug to verify:** color clear push constants are sent with `meta.depth_clear.p_layout` instead of color layout, despite 16-byte color payload.
  - **Potential bug to verify:** `create_pipeline` sets `.dynamicStateCount = 6` but provides 8 states; last two may be ignored unexpectedly.
  - Geometry-shader layered clear emits one draw per layer; can be expensive for many layers.
  - Pipeline cache safety differs for app-owned render passes (intentionally uncached), which may increase CPU overhead.

- **Study notes**
  - Validate push-constant layout usage against bound pipeline layouts in the command recording path.
  - Profile layered clear workloads; evaluate whether GS range-based emission could reduce draw count.
  - Review cache key fields to ensure no missing dimensions (format/samples/aspects/layering/multiview are covered).

---

### `sources/graphics/mesa/src/broadcom/vulkan/v3dv_meta_common.h`

- **Purpose**
  - Shared helper struct for meta copy/clear paths that use TLB without a full Vulkan framebuffer object.

- **Important symbols / configuration**
  - `struct v3dv_meta_framebuffer`:
    - `internal_type`
    - supertile bounds (`min/max x/y`)
    - `vk_format`, `format`
    - `internal_depth_type`

- **Dependencies**
  - Consumed by meta modules (`v3dv_meta_clear.c` and peers) plus device-specific emission helpers.

- **Integration role**
  - Minimal metadata carrier so TLB programming can be derived from image/job tiling state.

- **Risks / sharp edges**
  - Small struct but high impact: wrong `internal_type`/format metadata can produce incorrect clears/copies.
  - Implicit contract with version-dispatch emitters is not type-safe beyond field names.

- **Study notes**
  - Track every writer/reader of `v3dv_meta_framebuffer` to understand required invariants before emit paths run.


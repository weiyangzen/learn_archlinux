# Research: sources/graphics/mesa/src/broadcom/vulkan/v3dv_meta_copy.c

Source group: `group-020829-7e58c7a8096e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/broadcom/vulkan/v3dv_meta_copy.c`

**Purpose**
Implements Broadcom Vulkan “meta” transfer operations: image/buffer copy, blit, resolve, fill, and update using multiple backend paths (TFU, TLB, shader blit, texel-buffer shader), with fallback selection per region/format/layout constraints.

**Important symbols and configuration**
- Path selectors:
  - `v3dv_CmdCopyImage2`, `v3dv_CmdCopyImageToBuffer2`, `v3dv_CmdCopyBufferToImage2`, `v3dv_CmdBlitImage2`, `v3dv_CmdResolveImage2`.
  - Ordered fallback policy favors fast hardware (`copy_*_tfu`, `copy_*_tlb`) then shader paths (`copy_*_blit`, `copy_*_texel_buffer`).
- Capability/format helpers:
  - `v3dv_meta_can_use_tlb`, `get_compatible_tlb_format`, `v3dv_get_compatible_tfu_format`.
  - Explicit special-case handling for `VK_FORMAT_B10G11R11_UFLOAT_PACK32` to preserve raw bits via `R32_UINT`.
- Pipeline/cache infra:
  - `v3dv_meta_blit_init/finish`, `v3dv_meta_texel_buffer_copy_init/finish`.
  - Hash-key builders for cached pipelines: `get_blit_pipeline_cache_key`, `get_texel_buffer_copy_pipeline_cache_key`.
- Shader generation (NIR):
  - `get_blit_vs`, `get_color_blit_fs`, `get_texel_buffer_copy_vs/fs/gs`, multisample fetch/resolve logic.
- Descriptor pool growth:
  - Dynamic pool expansion up to 1024 descriptors for blit and texel-buffer copies.

**Dependencies**
- Core driver objects: `v3dv_device`, `v3dv_cmd_buffer`, `v3dv_image`, `v3dv_buffer`, jobs/RCL emitters.
- Mesa/NIR and util helpers: `nir_builder`, `vk_format`, hash tables, format conversion helpers.
- Hardware-specific dispatch through `v3d_X(...)` hooks (format tables, TFU/TLB emitters, framebuffer init).

**Integration role**
- Central transfer engine used by Vulkan copy/blit/resolve/update entrypoints.
- Coordinates command-buffer meta state push/pop, transient internal objects, and cached pipeline reuse.
- Bridges Vulkan semantics to V3D hardware limitations (tiling, compressed formats, depth/stencil packing, MSAA resolve).

**Risks and edge cases**
- Heavy reliance on asserts/spec assumptions; unexpected paths often `UNREACHABLE`.
- Many “handled=true even on OOM” paths follow “supported vs succeeded” pattern; error propagation is subtle.
- Complex compressed/uncompressed aliasing and block-dimension math is error-prone.
- Depth/stencil emulation via color formats and swizzles can regress if format assumptions drift.
- Several `FIXME` notes indicate known limitations (linear/compressed handling breadth, GS layering strategy, batching tradeoffs).

**Study notes**
- Read in this order: command entrypoints → path selectors → one backend path family (TFU/TLB/shader) end-to-end.
- Track per-path preconditions: tiling, offsets, full-slice/full-layer requirements, sample counts, aspect restrictions.
- Focus on cache key composition and when pipeline lifetime is device-cache vs cmd-buffer-private.
- Validate understanding of push constant layouts (blit/texel-buffer offsets are tightly encoded).

---

## FILE: `sources/graphics/mesa/src/broadcom/vulkan/v3dv_pass.c`

**Purpose**
Builds and manages render pass metadata for both classic render passes and dynamic rendering, including attachment/subpass wiring, subpass usage ranges, granularity computation, and resolve/clear policy flags.

**Important symbols and configuration**
- Render pass lifecycle:
  - `v3dv_CreateRenderPass2`, `v3dv_DestroyRenderPass`.
- Subpass/attachment analysis:
  - `pass_find_subpass_range_for_attachments` computes first/last subpass usage, including per-view tracking for multiview.
  - `set_try_tlb_resolve` marks resolve candidates by format capability.
- Hardware workaround:
  - `check_do_depth_stencil_clear_with_draw` enables draw-based clear workaround for V3D 4.2 bug (GFXH-1461) on D24S8 mixed load/clear.
- Tile granularity:
  - `get_granularity`, `subpass_get_granularity`, `v3dv_GetRenderAreaGranularity`, `v3dv_GetRenderingAreaGranularityKHR`.
- Tile-alignment optimization gate:
  - `v3dv_subpass_area_is_tile_aligned` determines whether tile loads can be skipped safely.
- Dynamic rendering support:
  - `v3dv_setup_dynamic_render_pass`, `v3dv_setup_dynamic_render_pass_inheritance`, `setup_dynamic_attachment`.

**Dependencies**
- Uses format table queries (`v3d_X get_format`, internal bpp/type, TLB-resolve support).
- Consumes Vulkan structs for render pass v2 and dynamic rendering KHR.
- Integrates with framebuffer metadata (`has_edge_padding`) for safe tile-store/load decisions.

**Integration role**
- Provides render-pass/subpass model consumed by command buffer recording/execution, especially load/store/clear behavior and resolve path choice.
- Supplies granularity/alignment decisions that meta copy/blit paths also rely on for tile-load skipping.

**Risks and edge cases**
- Subpass dependencies are explicitly unimplemented (`FIXME`), so correctness depends on external synchronization handling.
- Dynamic rendering setup reconstructs pseudo-render-pass state; any mismatch with real render-pass semantics can cause subtle behavior divergence.
- Multiview per-view first/last tracking is complex; off-by-one bugs would affect load/store decisions.
- Inheritance path assumes conservative load/store defaults due to missing runtime attachment ops.

**Study notes**
- Map where `try_tlb_resolve`, `do_depth_clear_with_draw`, and tile-alignment outputs are consumed downstream.
- Verify granularity logic against format mixes and MSAA assumptions (dynamic rendering granularity is conservative without MSAA info).
- Pay attention to dynamic render-pass construction constraints when debugging secondary command buffers.

---

## FILE: `sources/graphics/mesa/src/broadcom/vulkan/v3dv_pass.h`

**Purpose**
Declares core render-pass/framebuffer/subpass data structures and helper APIs used across command recording and tile-based render execution.

**Important symbols and configuration**
- Structs:
  - `v3dv_subpass_attachment`, `v3dv_subpass` (color/input/resolve/DS + clear workaround flags + `view_mask`).
  - `v3dv_render_pass_attachment` (Vk attachment desc, first/last subpass, per-view ranges, `try_tlb_resolve`).
  - `v3dv_render_pass` (attachments/subpasses arrays and packed `subpass_attachments`).
  - `v3dv_framebuffer` (`has_edge_padding` is critical for tile-alignment/store safety).
  - `v3dv_frame_tiling` (tile/supertile layout parameters).
- Helpers:
  - `v3dv_subpass_area_is_tile_aligned(...)`.
  - Inline `v3dv_do_double_initial_tile_clear(...)` for double-buffer tile-clear behavior.
- Handle casts:
  - `VK_DEFINE_NONDISP_HANDLE_CASTS` for framebuffer/render-pass objects.

**Dependencies**
- Shared Vulkan/common headers plus driver limits (`MAX_MULTIVIEW_VIEW_COUNT`, tiling limits).
- Consumed by render pass setup (`v3dv_pass.c`) and command/meta execution code.

**Integration role**
- Defines the canonical in-driver representation of render pass topology and per-attachment policy decisions.
- Exposes invariants used by tile-load/store optimizations and render-pass emulation for dynamic rendering.

**Risks and edge cases**
- `has_edge_padding` correctness is safety-critical; wrong value can corrupt neighboring image data via edge tile stores.
- Per-view tracking arrays rely on limits constants; multiview assumptions must match hardware/API limits.
- Header comment year (`2026`) differs from neighboring files and may indicate recent touch or metadata drift.

**Study notes**
- Treat `v3dv_render_pass_attachment` flags (`first/last`, per-view, `try_tlb_resolve`) as key decision inputs for runtime behavior.
- Cross-reference `v3dv_frame_tiling` fields with tile-size selection logic and load/store paths in command execution code.


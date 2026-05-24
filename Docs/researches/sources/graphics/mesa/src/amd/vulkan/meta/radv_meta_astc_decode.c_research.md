# Research: sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_astc_decode.c

Source group: `group-020781-2e4a1601f25e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta.c)
- Purpose: Core meta-operation state manager for RADV command buffers; initializes meta device/cache; provides descriptor-buffer binding helper; maps BO/command flags to address-copy flags.
- Important symbols/config: `radv_meta_begin/save/end`, `radv_suspend_queries`/`radv_resume_queries`, `RADV_META_SAVE_*` handling, `radv_device_init_meta`/`finish_meta`, `radv_meta_bind_descriptors`, `radv_get_copy_flags_from_*`.
- Dependencies: command-buffer state internals, Vulkan dynamic/state entrypoints (`radv_Cmd*`), `vk_meta_*`, `vk_pipeline_cache`, texcompress helpers (`vk_texcompress_etc2/astc_*`), shader object APIs.
- Integration role: Shared foundation used by all meta passes (clear/copy/blit/decode) to preserve user state and safely emit internal pipelines/descriptors.
- Risks: state-restore correctness is fragile (flags-driven partial saves), query suspend/resume mismatches can corrupt counters, descriptor helper assumes set-0 layout shape and caller-provided descriptor ordering.

## FILE: [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta.h)
- Purpose: Public interface for RADV meta subsystem.
- Important symbols/config: `enum radv_meta_save_flags`, extensive `enum radv_meta_object_key_type` (pipeline-cache keys), inline helpers (`radv_meta_bind_*`, viewport/scissor/sample/stencil setters, push constants), blit surface/buffer structs, many operation prototypes.
- Dependencies: broad RADV core headers (`cmd_buffer`, `image`, `pipeline`, `device`, etc.) and Vulkan types/extensions.
- Integration role: Contract layer used across all `meta/*.c` units; key space unifies shader/pipeline caching across operations.
- Risks: helper inlines implicitly require `radv_meta_begin` context; misuse can save/restore wrong state or omit required save flags.

## FILE: [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_astc_decode.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_astc_decode.c)
- Purpose: ASTC decode meta pass via compute shaders from `vk_texcompress_astc`.
- Important symbols/config: `decode_astc`, `radv_meta_decode_astc`, internal `image_view_init`, block-size-driven dispatch (`blk_w/blk_h`), push constants with 3D flag.
- Dependencies: `vk_texcompress_astc_*`, image-view init/finalize, descriptor-buffer binding helper, compute pipeline retrieval from ASTC state/cache.
- Integration role: Used when hardware ASTC decode is emulated; translates compressed source planes into decoded destination plane via internal views/descriptors.
- Risks: format/view-plane coupling is strict; wrong subresource/layer math or layout assumptions can silently decode wrong slices.

## FILE: [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_blit.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_blit.c)
- Purpose: Implements `vkCmdBlitImage2` using graphics meta pipelines (color/depth/stencil).
- Important symbols/config: `get_pipeline_layout`, `get_pipeline` keyed by `radv_blit_key`, `meta_emit_blit`, coordinate normalization/flip logic, per-layer draw under dynamic rendering.
- Dependencies: NIR builders (`radv_meta_nir_build_blit_*`), `vk_meta_*` pipeline cache/create, sampler helper (`radv_sampler_*`), dynamic rendering commands.
- Integration role: High-level blit path for non-MSAA image blits, wrapped in `radv_meta_begin/end` with conditional-rendering suspend/resume.
- Risks: z-flip/center-offset math is subtle; per-layer temporary image views and draw calls can be expensive; relies on strict sample-count asserts.

## FILE: [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_blit2d.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_blit2d.c)
- Purpose: 2D graphics blit/copy engine for image↔image and buffer→image style operations with multiple aspect-specialized pipelines.
- Important symbols/config: `blit2d_src_type`, `get_color/depth/stencil/depth_stencil_pipeline`, `create_layout`, `radv_gfx_copy_image`, `radv_gfx_copy_memory_to_image`, push-constant packing.
- Dependencies: NIR blit2d shader builders, `vk_meta_*` graphics pipeline creation/caching, image-view creation with usage constraints, descriptor-buffer extension path.
- Integration role: Reusable primitive called by higher-level copy/clear codepaths when graphics execution is preferred/required.
- Risks: many format/aspect conversion branches (color<->DS, planes, 3D) are easy to regress; descriptor count/layout must match shader expectations exactly.

## FILE: [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_buffer.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_buffer.c)
- Purpose: Meta implementations for fill/copy/update memory and buffer entrypoints, choosing SDMA/CP-DMA/compute paths.
- Important symbols/config: pipeline keys (`radv_fill_memory_key`, `radv_copy_memory_key`), alignment helper, backend selection (`radv_prefer_compute_or_cp_dma`, `radv_is_compute_required`), public entrypoints (`CmdFillBuffer`, `CmdCopyBuffer2`, `CmdUpdateBuffer`, KHR address variants).
- Dependencies: CP DMA (`radv_cp_dma_*`), SDMA (`radv_sdma_*`), compute NIR shaders, command-pool flags (protected), BO copy flags.
- Integration role: Central buffer/memory transfer layer for both classic buffer objects and device-address commands.
- Risks: strict 4-byte alignment/size assumptions, backend selection heuristics are hardware-sensitive, missing flush/sync integration would cause hard-to-debug data hazards.

## FILE: [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_bufimage.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_bufimage.c)
- Purpose: Compute-based image↔buffer, image↔image, and compute clear operations.
- Important symbols/config: pipeline layout/pipeline builders (`get_itob/btoi/itoi/cleari*`), `create_iview`, `fixup_gfx9_cs_copy` workaround for BC mip addressing, 96-bit format handling (`texel_scale`, channel-format remap).
- Dependencies: NIR compute builders, descriptor buffer bindings for sampled/storage image and texel-buffer descriptors, surface/address helpers (`ac_surface_addr_from_coord`), copy path reuse (`radv_copy_memory`).
- Integration role: Primary compute fallback/implementation for transfers and clears not handled by graphics or requiring CS behavior.
- Risks: workaround path is architecture-conditional and loop-heavy; aspect/format reinterpretation complexity (DS, 96-bit, multi-plane) has high regression potential.

## FILE: [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_clear.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_clear.c)
- Purpose: Full clear subsystem for render-pass/dynamic-rendering attachments and image clears, including fast-clear metadata paths (CMASK/DCC/HTILE/HiZ) and fallback draw/compute clears.
- Important symbols/config: `emit_clear`, `emit_color_clear`, `emit_depthstencil_clear`, fast-clear gates (`radv_can_fast_clear_*`), metadata clear helpers (`radv_clear_cmask/fmask/dcc/htile`), DCC clear-value logic (`gfx8_*`, `gfx11_*`), entrypoints (`CmdClear*`).
- Dependencies: NIR clear shaders, `vk_meta_*` pipeline creation/caching, format packing/conversion utilities, RADV metadata update hooks (`radv_update_*_metadata`), flush computation helpers.
- Integration role: Critical correctness/perf layer bridging Vulkan clear semantics and AMD compression metadata management.
- Risks: highly branchy per-GFX/per-format rules; incorrect fast-clear eligibility or metadata updates can cause persistent rendering corruption or required decompressions being skipped.

## FILE: [/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_clear_hiz.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_clear_hiz.c)
- Purpose: Compute pipeline to clear HiZ metadata planes.
- Important symbols/config: `get_clear_hiz_pipeline_layout`, `get_clear_hiz_pipeline` keyed by sample count, `radv_clear_hiz` looping mip levels/layers and dispatching per subresource.
- Dependencies: NIR HiZ clear shader builder, `radv_hiz_image_view_init`, compute descriptor binding/push constants, src-access flush helper.
- Integration role: Specialized metadata maintenance path used alongside depth clear/decompress flows.
- Risks: tile-dimension math and per-level dispatch sizing must match surface metadata layout; wrong sizing writes invalid HiZ state.


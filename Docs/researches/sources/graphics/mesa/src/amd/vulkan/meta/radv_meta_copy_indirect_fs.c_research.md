# Research: sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_copy_indirect_fs.c

Source group: `group-020782-40e21394143d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_copy.c`
- **Purpose:** Core copy orchestration for RADV meta paths: buffer↔image, memory↔image, image↔image, plus indirect entrypoints wiring.
- **Important symbols/config:** `vk_format_for_size`, `radv_blit_surf_for_image_level_layer`, `transfer_copy_memory_image`, `transfer_copy_image`, `gfx_or_compute_copy_*`, `compute_copy_image_to_memory`, `radv_fixup_copy_dst_htile_metadata`, queue checks (`RADV_QUEUE_TRANSFER/COMPUTE/GENERAL`).
- **Dependencies:** SDMA helpers (`radv_sdma_*`), gang submission sync (`radv_gang_*`), meta blit/compute/gfx helpers, DCC/HTILE metadata ops (`radv_decompress_dcc`, `radv_clear_htile`), ETC/ASTC decode helpers.
- **Integration role:** Main Vulkan command handlers (`radv_CmdCopy*`) choose transfer engine (SDMA vs gfx/compute), apply format/layout/metadata fixups, and enforce flush/barrier behavior.
- **Risks:** Metadata correctness on partial copies, compression compatibility transitions, aspect/plane mapping for disjoint images, and mixed flush flag paths (`VK_ACCESS_2_*` vs older access enums).
- **Study notes:** Trace by queue family first, then by format-compression branch; this file is the top-level policy layer for copy behavior.

## `sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_copy_indirect_cs.c`
- **Purpose:** Compute implementations for indirect copy commands: memory→memory and memory→image.
- **Important symbols/config:** Pipeline getters with cached meta keys (`*_PREPROCESS_CS`, `*_CS`), preprocess passes generating `VkDispatchIndirectCommand` data, main dispatch loop using `radv_compute_dispatch` with `.indirect_va`.
- **Dependencies:** NIR builders (`radv_meta_nir_build_*indirect*`), upload allocator (`radv_cmd_buffer_upload_alloc_aligned`), push constants, descriptor-based storage image binding.
- **Integration role:** Called from copy entrypoints when compute path is selected; converts copy command streams into GPU-driven dispatches.
- **Risks:** Per-copy/per-slice CPU command overhead despite indirect execution, strict assumptions around depth/stencil on compute queues (asserted exception path), and 96-bit `texel_scale` handling complexity.
- **Study notes:** Understand two-phase flow: preprocess (write dispatch sizes) then execute (one indirect dispatch per copy record).

## `sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_copy_indirect_fs.c`
- **Purpose:** Graphics (VS/FS) path for indirect memory→image copies.
- **Important symbols/config:** `get_gfx_copy_memory_to_image_indirect_pipeline*`, per-aspect pipeline keys, dynamic rendering setup for color/depth/stencil targets, stage-separated push constants (vertex+fragment).
- **Dependencies:** NIR VS/FS generators, `vk_meta_create_graphics_pipeline`, image view creation with usage-specific flags, DCC compatibility/decompression logic shared with copy paths.
- **Integration role:** Non-compute execution route for indirect image writes on renderable destinations/graphics queues.
- **Risks:** High command overhead (render begin/end per slice), subtle format selection for DS aspects, and dependence on correct compression-disable flags in image views.
- **Study notes:** Compare with CS version to see queue-dependent tradeoffs and DS handling differences.

## `sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_copy_vrs_htile.c`
- **Purpose:** Compute copy from VRS image input into HTILE metadata region.
- **Important symbols/config:** `get_pipeline` keyed by `RADV_META_OBJECT_KEY_COPY_VRS_HTILE`, push constants include HTILE VA, rect offsets, meta pitch/slice size, and `read_htile_value`.
- **Dependencies:** NIR shader builder using GPU address config/surface data, sampled-image descriptor binding, compute dispatch sizing (`DIV_ROUND_UP(..., 8)`).
- **Integration role:** Specialized metadata operation for VRS/HTILE interaction.
- **Risks:** HTILE VA/pitch mismatch would corrupt metadata; synchronization is essential (explicit pre/post shader flush bits are set).
- **Study notes:** This is a narrowly-scoped metadata utility, not general image copy logic.

## `sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_dcc_retile.c`
- **Purpose:** Retiles DCC metadata into display-DCC layout via compute.
- **Important symbols/config:** Swizzle-keyed pipeline (`radv_dcc_retile_key.swizzle`), two storage texel buffer descriptors (source meta, destination display DCC), push constants for pitches/heights.
- **Dependencies:** Surface metadata fields (`meta_offset`, `display_dcc_offset`, block dims), NIR retile shader, command stream buffer tracking.
- **Integration role:** Maintenance/transform path for DCC metadata layout compatibility.
- **Risks:** Strong assumptions (2D, single layer, single mip) and format/block math correctness are critical.
- **Study notes:** Read assertions first; they define the valid operating envelope.

## `sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_decompress.c`
- **Purpose:** Depth/stencil decompression/HTILE expansion, with both graphics and compute backends.
- **Important symbols/config:** `get_pipeline_gfx` (`HTILE_EXPAND_GFX`), `get_pipeline_cs` (`HTILE_EXPAND_CS`), `radv_expand_depth_stencil`, `radv_process_depth_stencil`, `radv_expand_depth_stencil_compute`.
- **Dependencies:** NIR shaders, dynamic rendering for gfx path, storage-image descriptors for compute path, sample-locations extension handling, HTILE clear/init helpers.
- **Integration role:** Transition-time metadata resolve for depth/stencil resources when compressed layouts must become writable/readable.
- **Risks:** Sample locations compatibility requirements, queue-family-specific behavior, and HTILE re-init conditions when image stores cannot maintain compressed metadata.
- **Study notes:** Distinguish “expand pixels” vs “initialize metadata” phases; both are needed for correctness.

## `sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_etc_decode.c`
- **Purpose:** Handles ETC emulation decode after copy operations (direct and indirect variants).
- **Important symbols/config:** `radv_get_etc_decode_pipeline`, `decode_etc`, `radv_meta_decode_etc`, `radv_meta_decode_etc_indirect`; load/store formats from `vk_texcompress_etc2_*`.
- **Dependencies:** Late init of `vk_texcompress_etc2`, sampled+storage image descriptors, indirect dispatch using command memory (`imageExtent` field address).
- **Integration role:** Post-copy decode stage for emulated ETC formats so destination content becomes usable in expected layout/plane.
- **Risks:** Extra per-copy view setup overhead; correctness depends on proper plane/aspect usage (`COLOR` load vs `PLANE_1` store).
- **Study notes:** This module is a “fixup decoder” layered on top of copy pipelines, not a standalone copy mechanism.

## `sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_fast_clear.c`
- **Purpose:** Implements fast-clear eliminate, FMASK decompress, and DCC decompress flows (gfx + compute).
- **Important symbols/config:** `enum radv_color_op`, op-keyed graphics pipelines with custom blend modes, compute DCC pipeline (`RADV_META_OBJECT_KEY_DCC_DECOMPRESS_CS`), predication via `fce_pred_offset`/`dcc_pred_offset`.
- **Dependencies:** No-op VS/FS meta draws, image-view compression flags, explicit cache/event workarounds (notably GFX6-8 FMASK metadata flush behavior), metadata update helpers (`radv_update_*`).
- **Integration role:** Core compression metadata lifecycle management for color images during transitions/copies/usage changes.
- **Risks:** Predication scope (mips/layers) is subtle; wrong flush ordering can cause stale metadata or corruption; architecture-specific workaround paths must remain intact.
- **Study notes:** Follow per-op semantics carefully; DCC/FMASK paths share structure but differ in metadata side effects.

## `sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_fmask_copy.c`
- **Purpose:** Specialized FMASK-aware image copy path with metadata replication.
- **Important symbols/config:** `radv_can_use_fmask_copy` gate checks, compute pipeline keyed by sample count, `radv_fixup_copy_dst_metadata` (copies FMASK+CMASK memory ranges).
- **Dependencies:** Sampled→storage image compute shader, raw memory copy helper (`radv_copy_memory`), surface layout fields (`fmask_offset`, `cmask_size`, swizzle modes).
- **Integration role:** Fast path used by image copy orchestration when strict compatibility conditions are met.
- **Risks:** Narrow applicability (GFX10+, full-image, single-layer, matching swizzle/tc-compat); violating preconditions risks incorrect metadata state.
- **Study notes:** This is an optimization path; fallback paths in `radv_meta_copy.c` cover general cases.

## `sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_fmask_expand.c`
- **Purpose:** Compute expansion of FMASK color images and metadata re-initialization.
- **Important symbols/config:** `RADV_META_OBJECT_KEY_FMASK_EXPAND`, sample-count-keyed pipeline, combined sampled+storage image view, post-pass `radv_init_fmask`.
- **Dependencies:** NIR compute shader, descriptor push path, shader read/write flush helpers.
- **Integration role:** Used during layout transitions or operations that require fully expanded FMASK state.
- **Risks:** Requires correct layer/subresource scoping and synchronization; dispatch dimensions assume full image extent semantics.
- **Study notes:** Similar structural pattern to other compute metadata passes: bind view, dispatch, flush, re-init metadata.

## `sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_resolve.c`
- **Purpose:** High-level resolve orchestration for `CmdResolveImage2` and dynamic rendering attachment resolves.
- **Important symbols/config:** Resolve method selection (`RESOLVE_FRAGMENT` vs `RESOLVE_COMPUTE`), `radv_decompress_resolve_src`, `radv_resolve_image`, `radv_cmd_buffer_resolve_rendering`.
- **Dependencies:** Compute/graphics resolve backends, pipeline barriers (`CmdPipelineBarrier2`), sample-locations extension chain handling, renderpass-like attachment metadata.
- **Integration role:** Policy layer that picks resolve backend, handles pre-resolve decompression, and applies resolve-mode rules (color, depth, stencil, transfer-function skip flags).
- **Risks:** Barrier/layout sequencing is complex; depth/stencil and color resolve semantics diverge; compute-resolve usage requires explicit post-sync.
- **Study notes:** Start with `radv_cmd_buffer_resolve_rendering` for dynamic rendering flow, then map to backend calls.

## `sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_resolve_cs.c`
- **Purpose:** Compute implementation of image resolve operations.
- **Important symbols/config:** Resolve type classifier (`integer/norm/srgb/float`), pipeline key (`resolve_type`, `aspects`, `samples`, `resolve_mode`), metadata fixups (`radv_fixup_resolve_dst_metadata`) before/after dispatch.
- **Dependencies:** NIR resolve CS generator, sampled src + storage dst image descriptors, DCC/HTILE maintenance helpers, sanitize helpers for offsets/extents.
- **Integration role:** Backend for multi-layer/non-RT resolve cases and other compute-selected paths.
- **Risks:** Partial resolve metadata behavior is subtle (decompress-before vs init-after), and 3D/layer base mapping must stay consistent.
- **Study notes:** The metadata fixup helper is as important as the resolve shader itself for correctness.

## `sources/graphics/mesa/src/amd/vulkan/meta/radv_meta_resolve_fs.c`
- **Purpose:** Graphics (fragment) resolve backend for single-layer resolves.
- **Important symbols/config:** GFX resolve pipeline key includes format/samples/aspect/resolve_mode; dynamic rendering setup varies by color/depth/stencil; fragment push constants carry source-destination offset delta.
- **Dependencies:** NIR VS/FS resolve shaders, sampled-image descriptor at graphics bind point, per-aspect attachment usage/image view creation.
- **Integration role:** Preferred resolve path when render-target constraints permit (better compression-friendly default in orchestrator).
- **Risks:** Explicitly single-layer only (asserted); caller must route multi-layer cases elsewhere; correctness depends on precise resolve area and offset math.
- **Study notes:** This is the low-overhead path for common single-layer resolves; compare with CS backend for feature coverage differences.


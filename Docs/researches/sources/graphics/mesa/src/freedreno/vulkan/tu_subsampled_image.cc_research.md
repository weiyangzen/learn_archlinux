# Research: sources/graphics/mesa/src/freedreno/vulkan/tu_subsampled_image.cc

Source group: `group-020962-71c5e3f3d36b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_shader.cc`
- Purpose: Central Freedreno Vulkan shader pipeline module; handles SPIR-V→NIR translation, NIR lowering/optimization, IR3 variant creation, per-stage register programming, shader upload/suballocation, cache serialize/deserialize, and fallback “empty” shader creation.
- Important symbols/configuration: `tu_spirv_options`, `tu_spirv_to_nir()`, soft-float init/lowering (`tu_init_softfloat32/64`, `tu_nir_lower_softfloat*`), descriptor/push-const lowering (`lower_vulkan_resource_index`, `lower_inline_ubo`, `lower_load_push_constant`), texture lowering (`lower_tex_*`, including YCbCr/subsampled), FDM/layer/view lowering (`tu_nir_lower_fdm`, `tu_nir_lower_layered_fdm`, `tu_nir_lower_view_to_zero`), shader creation/compilation (`tu_shader_create`, `tu_compile_shaders`), and HW packet emission (`tu6_emit_xs*`, `tu6_emit_vs/hs/ds/gs/fs`).
- Dependencies: NIR and Vulkan helper layers (`vk_pipeline_shader_stage_to_nir`, `nir_*` passes), IR3 compiler/backend (`ir3_*`), descriptor/pipeline layout metadata, LRZ logic, subsampled-image helpers, command-stream builders, pipeline cache objects, BO/suballoc infrastructure.
- Integration role: This is the bridge between Vulkan pipeline state and Adreno command streams; it consumes per-stage keys/layouts and outputs uploaded shader binaries plus stage draw/dispatch states ready for command buffer use.
- Risks: Pass-order sensitivity (many comments indicate required ordering), dynamic descriptor offset handling when set layouts are unknown at compile time, multiple chip-gen conditionals (`A6XX/A7XX/A8XX`) with divergent register behavior, and complex state emission paths (main/binning/safe-const variants) that are easy to regress.
- Study notes: Follow control flow `tu_compile_shaders()` → `tu_lower_nir()`/`tu_link_shaders()` → `tu_shader_create()` → `tu_upload_shader()`; separately map each lowering helper to specific Vulkan feature paths (multiview, robust access, inline uniform blocks, FDM, subsampled images).

## `sources/graphics/mesa/src/freedreno/vulkan/tu_shader.h`
- Purpose: Public interface and data model for Vulkan shader handling in Freedreno.
- Important symbols/configuration: `tu_shader` (compiled variants + uploaded draw states + const state + stage-specific metadata), `tu_const_state`, `tu_push_constant_range`, `tu_inline_ubo`, `tu_shader_key` (multiview/FDM/robustness/wavesize/etc.), `tu_shader_info` (lowering-produced metadata), and API entry points for compile/create/destroy/lowering.
- Dependencies: `tu_cs`, descriptor layout types, BO suballoc interfaces, IR3 enums/types, Vulkan pipeline cache object API.
- Integration role: Contract layer between pipeline compilation code and runtime emission/upload code; keys and metadata here define shader variant identity and lowering behavior.
- Risks: Dense configuration surface in `tu_shader_key` can drift from callers if feature plumbing changes; several fields rely on cross-stage assumptions (e.g., multiview, push const mode).
- Study notes: Use this header as the schema while reading `tu_shader.cc`; it clarifies which state survives cache serialization and which is recomputed.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_suballoc.cc`
- Purpose: BO suballocator that packs many small allocations into larger BOs, reducing per-submit BO validation and memory overhead.
- Important symbols/configuration: `tu_bo_suballocator_init/finish`, `tu_suballoc_bo_alloc`, `tu_suballoc_bo_free`, one active BO (`suballoc->bo`) plus one recyclable cached BO (`suballoc->cached_bo`), linear `next_offset` allocation.
- Dependencies: `tu_bo_*` allocation/map/refcount helpers, Vulkan result codes, atomics for refcount checks.
- Integration role: Used by shader upload and other internal allocations where frequent small BOs would be costly.
- Risks: Externally synchronized only (callers must lock); fragmentation/reallocation behavior depends on `default_size`; reuse path assumes callers don’t double-free `tu_suballoc_bo` handles after cached handoff.
- Study notes: Compare with call sites that hold `pipeline_mutex` to understand required synchronization discipline.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_suballoc.h`
- Purpose: Type and API declarations for the suballocator.
- Important symbols/configuration: `tu_suballocator` fields (`default_size`, `flags`, active/cached BOs, `next_offset`), `tu_suballoc_bo` handle (`bo`, `iova`, `size`), alloc/free/map APIs.
- Dependencies: `tu_common.h`, kernel/BO types from `tu_knl.h`.
- Integration role: Shared allocator interface for modules needing cheap internal BO slices.
- Risks: Header explicitly documents external synchronization; misuse can race BO lifecycle.
- Study notes: Keep mental model simple: linear allocator + optional single recycled BO, not a general free-list allocator.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_subsampled_image.cc`
- Purpose: Implements subsampled image metadata generation, shader-space coordinate remapping, and apron blit region computation for tile boundaries.
- Important symbols/configuration: `tu_emit_subsampled_metadata`, `tu_get_subsampled_coordinates` (NIR UBO-driven coordinate transform), apron helpers (`calc_shared_*`, `handle_*_corners`), `tu_calc_subsampled_aprons`.
- Dependencies: Tile config/tiling/VSC/framebuffer state, command buffer/cache flush flags, NIR builder intrinsics, subsampled metadata structs/constants.
- Integration role: Connects render-pass tile layout decisions to sampling correctness for subsampled images, including cross-tile continuity via aprons.
- Risks: High coordinate/math complexity (float/int conversions, edge clamping, layer/bin indexing), metadata size assumptions (`TU_SUBSAMPLED_MAX_*`), and correctness dependence on tile merge/visibility state.
- Study notes: Read with `tu_tile_config.cc`; metadata generation and apron generation only make sense alongside tile positioning and subsample enable/disable decisions.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_subsampled_image.h`
- Purpose: Defines subsampled metadata format and exported helpers.
- Important symbols/configuration: `TU_SUBSAMPLED_MAX_BINS`, `TU_SUBSAMPLED_MAX_LAYERS`, `APRON_SIZE`, structs `tu_subsampled_bin/header/metadata`, and API for metadata emission/apron calc/NIR coordinate transform.
- Dependencies: Vulkan/common types and NIR `nir_def`/builder users.
- Integration role: Shared contract between command emission (metadata writers) and shader lowering/runtime sampling (metadata readers).
- Risks: Hard limits directly influence feature behavior (subsampling disabled beyond bin/layer bounds).
- Study notes: Verify binary layout assumptions when changing constants; shader-side UBO indexing depends on exact struct packing.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_tile_config.cc`
- Purpose: Computes per-tile visibility, fragment-density-derived scaling, tile merging, and subsampled tile placement for GMEM/VSC tiling.
- Important symbols/configuration: `tu_calc_frag_area`, `tu_calc_bin_visibility`, `try_merge_tiles`/`tu_merge_tiles`, subsampled placement pipeline (`get_default_tile_pos`, `aprons_intersect`, `tu_calc_subsampled`), top-level `tu_calc_tile_config`.
- Dependencies: Command buffer render-pass state, FDM sampling helpers, VSC tiling config, worklist utility (`u_worklist`), subsampled-image constants/rules.
- Integration role: Produces tile graph/state consumed by binning, resolve/store logic, and subsampled metadata/apron generation.
- Risks: Many interacting constraints (visibility, merged extents, per-view frag areas, viewport sharing, offset alignment); worklist conflict resolution is iterative and sensitive to edge cases.
- Study notes: Trace one bin through lifecycle: initial visibility → frag area quantization → merge eligibility → subsampled shift/disable decisions; this clarifies why later metadata paths are structured as they are.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_tile_config.h`
- Purpose: Declares `tu_tile_config` structure and tile-config APIs/helpers.
- Important symbols/configuration: Fields for bin position/pipe/mask/visibility, merge pointer, sysmem/gmem extents, per-view `frag_areas`, per-view `subsampled_pos`, and helpers `tu_get_merged_tile*`.
- Dependencies: Vulkan/common types and render command structures.
- Integration role: Shared in-memory representation used across tiling, subsampling, and resolve codepaths.
- Risks: Many fields have conditional semantics (`subsampled`, `subsampled_views`, `merged_tile`), so callers must normalize with `tu_get_merged_tile*` before using.
- Study notes: Treat merged-tile chains as canonicalization step; direct indexing without canonicalization can cause subtle logic errors.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_tracepoints.py`
- Purpose: Codegen script defining TU GPU tracepoints and generating u_trace/Perfetto support artifacts.
- Important symbols/configuration: helper builders `begin_end_tp()` and `singular_tp()`, `tu_default_tps` toggle list, large catalog of tracepoints (cmd buffer, render pass, draw/compute, clear/blit/copy/resolve, LRZ/FDM warnings, annotations), generator calls `utrace_generate*`.
- Dependencies: Python `argparse`, local `u_trace` generator module, declared C headers/forward declarations for generated code.
- Integration role: Central trace schema controlling runtime observability and Perfetto UI fields.
- Risks: Boilerplate-heavy; easy to desync toggle names, field schemas, or debug docs; generated outputs depend on consistent argument/header contracts.
- Study notes: When adding instrumentation, mirror existing `begin_end_tp` patterns and verify toggle grouping/default behavior.

## `sources/graphics/mesa/src/freedreno/vulkan/tu_util.cc`
- Purpose: Utility hub for debug environment management, startup/error logging, tiling configuration computation, and GMEM load/store debug stats.
- Important symbols/configuration: `tu_debug_options`, `tu_runtime_debug_flags`, `tu_env_init_once` + file notifier (`TU_DEBUG_FILE`), logging helpers (`__tu_finishme`, `__vk_startup_errorf`), tiling config pipeline (`tu_tiling_config_update_*`, `tu_framebuffer_*_tiling_config`), `tu_dbg_log_gmem_load_store_skips`.
- Dependencies: Mesa OS/util helpers, Vulkan enum string conversion, device/render-pass/framebuffer structures, atomics/once primitives.
- Integration role: Supplies runtime-configurable debug behavior and foundational tiling decisions used broadly by command buffer/render paths.
- Risks: Runtime debug toggling constrained by allowed flag subset; tiling heuristics encode multiple policy tradeoffs (FDM penalty, binning feasibility, divisor fallback); stats logging computes percentages and assumes non-zero totals in interval.
- Study notes: For performance investigations, correlate tiling decisions here with tile config generation (`tu_tile_config.cc`) and tracepoints (`tu_tracepoints.py`) to build end-to-end behavior traces.


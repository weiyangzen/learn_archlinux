# Research: sources/graphics/mesa/src/amd/vulkan/radv_rra_gfx10_3.c

Source group: `group-020775-710554a979d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_rra.c`
- **Purpose**: Implements RADV-side export of ray tracing data into Radeon Raytracing Analyzer (RRA) file format: acceleration structure dumps, ray history token conversion, and optional BVH stats CSV emission.
- **Important symbols/config**
  - RRA container structs and chunk metadata: `rra_file_header`, `rra_file_chunk_description`, `rra_accel_struct_chunk_header`.
  - Trace lifecycle: `radv_rra_trace_init`, `radv_rra_trace_finish`, `radv_rra_dump_trace`, `radv_dump_bvh_stats`.
  - AS conversion path: `rra_dump_acceleration_structure` + per-arch helpers (`rra_*_gfx10_3`, `rra_*_gfx12`).
  - Env/debug knobs: `RADV_RRA_TRACE_VALIDATE`, `RADV_RRA_TRACE_COPY_AFTER_BUILD`, `RADV_RRA_TRACE_HISTORY_SIZE`, `RADV_RRA_TRACE_RESOLUTION_SCALE`.
- **Dependencies**
  - Vulkan object/memory APIs (`radv_CreateBuffer`, `radv_MapMemory2`, queue submit/wait, etc.).
  - Mesa containers (`_mesa_hash_table`, `_mesa_set`, `util_dynarray`), threading (`simple_mtx`), and BVH internals from `bvh/bvh.h`.
  - GPU-family decisions via `radv_use_bvh8()` and `rt_ip_version`.
- **Integration role**
  - Sits between runtime AS/ray-history capture and offline analysis tools (RRA/stat CSV).
  - Reads tracked AS objects from `device->rra_trace`, validates/transcodes to RRA-compatible layout, writes ordered chunks and backpatches file header.
- **Risks**
  - Heavy synchronization (`DeviceWaitIdle`, `QueueWaitIdle`) can be expensive and intrusive in debug/profiling runs.
  - Most `fwrite` calls do not check write failures; output corruption may go undetected.
  - Format coupling is strict (many static sizes/offset assumptions); spec drift can break compatibility.
  - Some error paths use generic codes (e.g., `fopen` failure mapped to `VK_ERROR_OUT_OF_HOST_MEMORY`).
- **Study notes**
  - Read alongside `radv_rt*` build/AS tracking paths to see when `build_event`, `can_be_tlas`, and buffers are populated.
  - Compare GFX10.3 vs GFX12 transcoding assumptions before modifying exported node layout.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_rra.h`
- **Purpose**: Shared ABI/contract header for RRA tracing, AS metadata, packed ray-history tokens, validation/transcoding interfaces, and BVH stats interfaces.
- **Important symbols/config**
  - Runtime state structs: `radv_rra_trace_data`, `radv_rra_accel_struct_data`, `radv_rra_accel_struct_buffer`.
  - On-disk/interop structs with strict size assertions: `rra_accel_struct_header`, `rra_accel_struct_metadata`, `rra_geometry_info`, `radv_rra_ray_history_metadata`.
  - Helper constants/APIs: `RRA_ROOT_NODE_OFFSET`, `radv_node_to_addr`, `rra_validation_fail`.
- **Dependencies**
  - Mesa utility containers/mutex/dynarray.
  - Vulkan types and BVH internals (`bvh/vk_bvh.h`).
- **Integration role**
  - Defines cross-file interface used by `radv_rra.c`, `radv_rra_gfx10_3.c`, and `radv_rra_gfx12.c`.
- **Risks**
  - Bitfield layout and packing are compiler/ABI-sensitive; static asserts protect size but not all bit ordering portability pitfalls.
  - `radv_radv_rra_accel_struct_buffer_ref` naming looks typo-prone and easy to misuse.
- **Study notes**
  - Treat this file as the canonical map of RRA-exported binary layout and validate any changes with actual RRA tooling.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_rra_gfx10_3.c`
- **Purpose**: GFX10.3/GFX11-specific BVH validation, node counting, transcoding into RRA node formats, and SAH statistics gathering.
- **Important symbols/config**
  - RRA node representations: `rra_box32_node`, `rra_box16_node`, `rra_instance_node`, `rra_triangle_node`, `rra_aabb_node`.
  - Core flows: `rra_validate_node_gfx10_3`, `rra_gather_bvh_info_gfx10_3`, `rra_transcode_node_gfx10_3`, `radv_gather_bvh_stats_gfx10_3`.
  - Parent mapping: `rra_parent_table_index_from_offset`.
- **Dependencies**
  - Hardware BVH node structs from `bvh/bvh.h`.
  - `radv_rra.h` contracts and Mesa math helpers (`_mesa_half_to_float`).
- **Integration role**
  - Backend implementation for the arch-conditional hooks called by `radv_rra.c`.
- **Risks**
  - Recursive traversal depth bounded at 1024; malformed trees still risk expensive validation/traversal.
  - Geometry indexing assumes valid `geometry_infos` sizing from caller.
  - Adds BLAS addresses to `used_blas` via heap allocations (`ralloc`), so allocator/context lifetime is important.
- **Study notes**
  - Verify node-ID encoding assumptions (`type bits + offset<<3`) against hardware docs when touching traversal/transcoding logic.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_rra_gfx12.c`
- **Purpose**: GFX12-specific BVH validation/transcoding/stats for new node encoding (box8-like layout, bit-packed primitive metadata, sideband instance data).
- **Important symbols/config**
  - `rra_instance_sideband_data` and `get_geometry_id` bit extraction logic.
  - Core flows: `rra_validate_node_gfx12`, `rra_gather_bvh_info_gfx12`, `rra_transcode_node_gfx12`, `radv_gather_bvh_stats_gfx12`.
  - Child enumeration from `child_count_exponents`, `internal_base_id`, `primitive_base_id`.
- **Dependencies**
  - GFX12 BVH structs from `bvh/bvh.h`, `util/bitset.h`, `util/compiler.h`.
- **Integration role**
  - GFX12 backend selected by `radv_use_bvh8()` paths in `radv_rra.c`.
- **Risks**
  - Heavy bitfield/bit-offset decoding is fragile; small format misunderstanding can silently corrupt geometry IDs/stats.
  - Selectively handles supported child types; unsupported/invalid patterns rely on guards/`UNREACHABLE`.
- **Study notes**
  - Cross-check this file with GFX12 BVH spec revisions first when changing any token/geometry extraction behavior.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_sampler.c`
- **Purpose**: Builds hardware sampler descriptors from Vulkan sampler state and manages custom border color registration lifecycle.
- **Important symbols/config**
  - Mapping helpers: `radv_tex_wrap`, `radv_tex_compare`, `radv_tex_filter`, `radv_tex_mipfilter`, `radv_tex_bordercolor`, `radv_tex_filter_mode`.
  - Descriptor construction: `radv_make_sampler_descriptor`.
  - Border color registry: `radv_register_border_color`, `radv_unregister_border_color`.
  - Vulkan entrypoints: `radv_CreateSampler`, `radv_DestroySampler`, custom border color EXT APIs.
- **Dependencies**
  - `ac_descriptors` packing (`ac_build_sampler_descriptor`), Vulkan common sampler helpers (`vk_sampler_state_init`, `vk_border_color_is_custom`), device compiler keys.
- **Integration role**
  - Converts high-level Vulkan sampler creation to RADV hardware descriptor words (`state[4]`) and tracks border color slots shared at device scope.
- **Risks**
  - Border color table exhaustion returns `VK_ERROR_UNKNOWN` (not very diagnostic).
  - Correctness depends on mutexed shared state and handling of user-provided opaque capture indices.
  - Descriptor behavior is impacted by compiler debug keys (`force_aniso`, trunc/aniso toggles), which can surprise debugging.
- **Study notes**
  - Follow border color allocation users across descriptor-set update/bind paths to validate slot lifetime assumptions.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_sampler.h`
- **Purpose**: Declares RADV sampler object layout and public sampler utility APIs.
- **Important symbols/config**
  - `struct radv_sampler` with embedded `vk_sampler`, descriptor words, border color tracking fields.
  - APIs: `radv_sampler_init`, `radv_sampler_finish`, `radv_make_sampler_descriptor`.
- **Dependencies**
  - `vk_sampler.h`, RADV device/compiler structs.
- **Integration role**
  - Interface boundary between Vulkan object management and sampler descriptor generation code.
- **Risks**
  - Minimal; primary risk is consistency with `.c` implementation and ABI expectations for handle casts.
- **Study notes**
  - Use this as entry point when tracing sampler creation/destruction ownership rules.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_sdma.c`
- **Purpose**: Implements SDMA-assisted memory/image copy and fill paths, including tiled/linear conversions and fallback chunked scanline strategies for alignment/hardware limitations.
- **Important symbols/config**
  - Surface construction: `radv_sdma_get_buf_surf`, `radv_sdma_get_surf`, `radv_sdma_get_bpe`.
  - Core ops: `radv_sdma_copy_memory`, `radv_sdma_fill_memory`, `radv_sdma_copy_buffer_image`, `radv_sdma_copy_image`.
  - Fallback decisions: `radv_sdma_use_unaligned_buffer_image_copy`, `radv_sdma_use_t2t_scanline_copy`.
  - Chunked fallback implementations: `radv_sdma_copy_buffer_image_unaligned`, `radv_sdma_copy_image_t2t_scanline`.
- **Dependencies**
  - `ac_cmdbuf_sdma` emitters, RADV image/layout helpers, format utilities, command stream space management.
- **Integration role**
  - Backend for transfer/copy command paths where SDMA is chosen over graphics/compute engines.
  - Encodes per-IP-version constraints (SDMA 4/5/6/7 behavior, compression limitations, tiling constraints).
- **Risks**
  - Complex version/format/alignment matrix; subtle regressions are easy when adding formats or new ASIC rules.
  - Uses repeated NOP-based waits in chunked paths, which can hurt throughput but preserve ordering.
  - Compression flags/layout interpretation can diverge across gfx levels (notably GFX12 DCC handling).
- **Study notes**
  - Pair with command-buffer callsites deciding when SDMA vs graphics copy is selected.
  - Good candidate for targeted tests around misaligned pitches, compressed images, and color<->stencil copies.

## FILE: `sources/graphics/mesa/src/amd/vulkan/radv_sdma.h`
- **Purpose**: Declares SDMA utility API used by command buffer code and provides small inline helpers for texel scaling/copy extent adjustment.
- **Important symbols/config**
  - Inline helpers: `radv_sdma_get_texel_scale` (96-bit formats => width scaling), `radv_sdma_get_copy_extent`.
  - Public SDMA operation declarations mirroring `.c` implementations.
- **Dependencies**
  - `ac_cmdbuf_sdma.h`, `radv_formats.h`, `radv_image.h`.
- **Integration role**
  - Header contract for SDMA copy engine support throughout RADV transfer code.
- **Risks**
  - Callers must consistently apply helper scaling rules; mismatch can cause width/stride bugs for 96-bit formats.
- **Study notes**
  - Confirm every buffer-image/image-buffer caller uses `radv_sdma_get_copy_extent` path when 96-bit formats are involved.


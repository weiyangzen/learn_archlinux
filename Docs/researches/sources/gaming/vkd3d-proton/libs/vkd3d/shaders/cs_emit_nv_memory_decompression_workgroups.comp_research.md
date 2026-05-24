# Research: sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_emit_nv_memory_decompression_workgroups.comp

Source group: `group-018337-932fe823c5df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_clear_uav_buffer_float.comp`
- Purpose: Clear a float UAV buffer region with a `vec4` value.
- Important symbols/configuration: `local_size_x=128`, `imageBuffer dst` at `binding=0`, push constants `clear_value`, `dst_offset.x`, `dst_extent.x`.
- Dependencies: GLSL 450 image store path (`imageStore`), dispatch sized for linear buffer elements.
- Integration role / risks / study notes: Basic D3D UAV clear primitive; only X extent is checked, so host must dispatch enough threads and provide valid offsets.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_clear_uav_buffer_raw.comp`
- Purpose: Clear a raw UAV buffer (`uint[]`) with a scalar value.
- Important symbols/configuration: `writeonly buffer dst_buf`, push constant `uvec4 clear_value` but only `.x` used.
- Dependencies: GLSL SSBO writes, 128-thread linear workgroup.
- Integration role / risks / study notes: Matches “raw” (typeless/u32) clears; callers must ensure dword indexing semantics (`dst_offset.x` in uint elements).

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_clear_uav_buffer_uint.comp`
- Purpose: Clear typed unsigned buffer UAV (`uimageBuffer`) with `uvec4`.
- Important symbols/configuration: `uimageBuffer dst`, `imageStore` of full `uvec4`.
- Dependencies: Typed image buffer format compatibility.
- Integration role / risks / study notes: Used for uint typed UAV clears; format mismatch between bound image and clear type would be invalid upstream.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_clear_uav_image_1d_array_float.comp`
- Purpose: Clear 1D array float image slice-by-slice.
- Important symbols/configuration: `local_size_x=64`; writes `image1DArray` with coords `(x+offset, layer=thread_id.y)`.
- Dependencies: Dispatch `y` dimension maps array layers.
- Integration role / risks / study notes: Shader checks only X bounds; layer bounds must be constrained by dispatch and image view.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_clear_uav_image_1d_array_uint.comp`
- Purpose: Unsigned variant of 1D-array UAV clear.
- Important symbols/configuration: `uimage1DArray`, `uvec4 clear_value`.
- Dependencies: Typed unsigned image format and 64-wide X groups.
- Integration role / risks / study notes: Same behavior/risk profile as float variant; only X clipped in-shader.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_clear_uav_image_1d_float.comp`
- Purpose: Clear 1D float image.
- Important symbols/configuration: `image1D dst`, `dst_offset.x`, `dst_extent.x`.
- Dependencies: Single-dimension imageStore pipeline.
- Integration role / risks / study notes: Minimal path for 1D typed UAV clear; offset/extent must be element-accurate.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_clear_uav_image_1d_uint.comp`
- Purpose: Clear 1D unsigned image.
- Important symbols/configuration: `uimage1D`, unsigned clear push constants.
- Dependencies: Unsigned typed format.
- Integration role / risks / study notes: Equivalent to float path with unsigned data domain.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_clear_uav_image_2d_array_float.comp`
- Purpose: Clear 2D array float UAV region.
- Important symbols/configuration: `local_size_x=y=8`, bounds check on `thread_id.xy < dst_extent.xy`, layer=`thread_id.z`.
- Dependencies: 3D dispatch where Z maps array layer.
- Integration role / risks / study notes: Common tiled clear kernel; no explicit Z/layer check in shader.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_clear_uav_image_2d_array_uint.comp`
- Purpose: Unsigned 2D array clear.
- Important symbols/configuration: `uimage2DArray`, same 8x8 tiling and XY clipping.
- Dependencies: Unsigned image format.
- Integration role / risks / study notes: Same dispatch contract as float variant.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_clear_uav_image_2d_float.comp`
- Purpose: Clear 2D float image sub-rect.
- Important symbols/configuration: `image2D`, push constants for XY offset/extent, 8x8 workgroup.
- Dependencies: imageStore write-only path.
- Integration role / risks / study notes: Straightforward replacement for draw-based clears in compute path.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_clear_uav_image_2d_uint.comp`
- Purpose: Clear 2D unsigned image sub-rect.
- Important symbols/configuration: `uimage2D`, same coordinate math as float.
- Dependencies: unsigned typed view.
- Integration role / risks / study notes: Same integration contract as float version.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_clear_uav_image_3d_float.comp`
- Purpose: Clear 3D float UAV volume.
- Important symbols/configuration: `local_size=8x8x8`; XY bounds check uses `dst_extent` (ivec2), Z from dispatch.
- Dependencies: 3D image writes.
- Integration role / risks / study notes: Z extent is not push-constant-checked; caller must constrain `gl_GlobalInvocationID.z`.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_clear_uav_image_3d_uint.comp`
- Purpose: Unsigned 3D volume clear.
- Important symbols/configuration: `uimage3D`, same XY-only bounds check.
- Dependencies: unsigned 3D image format support.
- Integration role / risks / study notes: Same host-side Z safety requirement as float path.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_emit_nv_memory_decompression_regions.comp`
- Purpose: Build `memory_region_t` entries (src/dst/size/method) per GDeflate tile for `vkCmdDecompressMemoryIndirectCountNV`.
- Important symbols/configuration: buffer-reference structs (`control_buffer_t`, `tile_stream_t`, `memory_regions_t`), atomic `region_count.x`, `GDEFLATE_TILE_SIZE`, decompression method flag.
- Dependencies: `GL_EXT_buffer_reference`, scalar layout, explicit arithmetic types, scratch buffer format contract.
- Integration role / risks / study notes: Converts DirectStorage-like tile metadata into Vulkan indirect decompression regions; correctness depends on exact metadata packing and scratch layout.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_emit_nv_memory_decompression_workgroups.comp`
- Purpose: Emit per-stream indirect dispatch sizes for region emission and reset region counter.
- Important symbols/configuration: `MAX_TILE_COUNT_PER_STREAM`, `EMIT_MEMORY_REGIONS_WORKGROUP_SIZE=32`, writes `dispatches[stream_index]`.
- Dependencies: Same buffer-reference metadata as region shader; hardcoded scratch offset `16 + 40*MAX_TILE_COUNT_PER_STREAM`.
- Integration role / risks / study notes: Prepass that drives follow-up indirect dispatch; hardcoded scratch packing must stay synchronized with host allocator.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_execute_indirect_multi_dispatch.comp`
- Purpose: Normalize/patch an array of indirect dispatch commands to fixed packed output, zero-filling beyond runtime count.
- Important symbols/configuration: `stride_words`, `max_commands`, `IndirectCount count.value`, writes 3 words per command.
- Dependencies: Buffer references with std430/4-byte alignment.
- Integration role / risks / study notes: Enables robust `ExecuteIndirect` behavior when command count is smaller than max; assumes source stride is at least 3 words.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_execute_indirect_patch.comp`
- Purpose: Apply per-draw patch commands by copying selected dwords from source to destination command streams.
- Important symbols/configuration: `layout(local_size_x_id=0)` specialization, `Command{type,src_offset,dst_offset}`, optional indirect count clamp via `uvec2 indirect_count_va`.
- Dependencies: Buffer-reference + `GL_EXT_buffer_reference_uvec2`.
- Integration role / risks / study notes: Core execute-indirect argument patcher; requires local size to match command array indexing by `gl_LocalInvocationIndex`.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_execute_indirect_patch_debug_ring.comp`
- Purpose: Same patch operation with optional debug ring instrumentation.
- Important symbols/configuration: Includes `shader-debug/debug_channel.h`, push constants `debug_tag`, `implicit_instance`, debug macros around key values.
- Dependencies: `GL_GOOGLE_include_directive` + debug include availability.
- Integration role / risks / study notes: Diagnostic variant for field debugging; extra debug traffic can perturb timing and should be gated by `debug_tag`.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_gdeflate.comp`
- Purpose: Full compute GDeflate tile decoder (modified Khronos/NVIDIA shader) consuming stream metadata directly.
- Important symbols/configuration: Vulkan memory model, extensive subgroup extensions, fallback paths for subgroup sizes, Huffman decode pipeline, bit-reader/symbol-table/decoder machinery, push constants for buffers and stream index.
- Dependencies: GLSL 460 + many required extensions (`buffer_reference2`, 8-bit storage, explicit arithmetic types, subgroup ops).
- Integration role / risks / study notes: Central software decompressor path for tiled compressed assets; high complexity means subgroup-size edge cases, synchronization correctness, and metadata validity are primary review/test hotspots.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_gdeflate_prepare.comp`
- Purpose: Compute per-stream tile counts and write indirect dispatch args for GDeflate decode.
- Important symbols/configuration: writes `scratch_buffer.dispatch_args[stream_index] = (tile_count,1,1)`.
- Dependencies: buffer-reference metadata structures, scalar layout.
- Integration role / risks / study notes: Lightweight setup kernel before decode; trusts `tile_stream.dword0` bit packing for tile count.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_predicate_command.comp`
- Purpose: Predicate command arguments: emit original args or zeroed args based on predicate value.
- Important symbols/configuration: specialization constants `c_arg_count`, `c_arg_indirect`; loop writes `dst_args`.
- Dependencies: Buffer references for predicate and optional source args.
- Integration role / risks / study notes: Used to nullify indirect execution when predicate fails; compile-time arg count controls loop bounds.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_resolve_binary_queries.comp`
- Purpose: Convert raw 64-bit query pairs into binary pass/fail (`uvec2(1,0)` or `uvec2(0)`).
- Important symbols/configuration: `local_size_x=64`, `any(notEqual(src,0))` check per query.
- Dependencies: 8-byte aligned buffer references.
- Integration role / risks / study notes: Implements D3D binary query semantics; simple, bandwidth-bound pass.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_resolve_color_float.comp`
- Purpose: Compute resolve for MSAA float color image with min/max/average modes and optional sRGB encode.
- Important symbols/configuration: specialization `c_mode`, `c_srgb`; `texture2DMSArray` + writeonly `image2DArray`; `encodeSrgb`.
- Dependencies: `GL_EXT_samplerless_texture_functions`, sample count query via `textureSamples`.
- Integration role / risks / study notes: Compute alternative to fixed-function resolve; sRGB encode is explicit and mode-dependent.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_resolve_color_sint.comp`
- Purpose: Resolve integer signed MSAA color with min/max reduction.
- Important symbols/configuration: `itexture2DMSArray` to `iimage2DArray`, `c_mode` (MIN/MAX only).
- Dependencies: samplerless fetch extension.
- Integration role / risks / study notes: No average mode for integer formats, matching expected integer resolve behavior.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_resolve_color_uint.comp`
- Purpose: Resolve unsigned integer MSAA color with min/max.
- Important symbols/configuration: `utexture2DMSArray` to `uimage2DArray`.
- Dependencies: same as sint variant.
- Integration role / risks / study notes: Mirrors signed path with unsigned comparisons.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_resolve_predicate.comp`
- Purpose: Convert 64-bit predicate payload into 32-bit predicate flag, with optional invert.
- Important symbols/configuration: `src_predicate_t {uvec2}`, `dst_predicate_t {uint}`, boolean `invert`.
- Dependencies: buffer reference extension.
- Integration role / risks / study notes: Small bridge kernel between query result format and execution predicate buffer.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_resolve_query.comp`
- Purpose: Resolve/merge query data using linked-list mapping and 64-bit (uvec2) addition.
- Important symbols/configuration: specialization `c_field_count`; `query_map_entry_t{dst_index,src_index,next}`; helper `uadd64`.
- Dependencies: buffer references, map integrity.
- Integration role / risks / study notes: Supports remapping and accumulation of query pools; malformed `next` chains could loop forever (assumed validated by host).

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_sampler_feedback_decode_buffer_min_mip.comp`
- Purpose: Decode min-mip sampler feedback into an R8UI buffer.
- Important symbols/configuration: includes `sampler_feedback_decode.h`; writes linearized pixel index into `uimageBuffer`.
- Dependencies: include path, decode helper push constants/samplers defined in header.
- Integration role / risks / study notes: Compute decode path for buffer output format; relies on shared header’s bit-interpretation invariants.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_sampler_feedback_encode_buffer_min_mip.comp`
- Purpose: Encode min-mip values from an input texture buffer into feedback surface.
- Important symbols/configuration: includes `sampler_feedback_encode.h`; reads `utextureBuffer InputBuffer`; calls `sampler_feedback_encode_min_mip`.
- Dependencies: encode header’s Output image binding and push constants.
- Integration role / risks / study notes: Buffer-source variant; assumes one uint texel per destination pixel.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_sampler_feedback_encode_image_min_mip.comp`
- Purpose: Encode min-mip feedback from `utexture2DArray` source.
- Important symbols/configuration: `texelFetch(InputBuffer, coord+src_offset, src_mip)`, layer from `gl_WorkGroupID.z`.
- Dependencies: samplerless fetch + encode header.
- Integration role / risks / study notes: Image-source path for feedback generation; dispatch Z must align with array layers.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_sampler_feedback_encode_image_mip_used.comp`
- Purpose: Encode “mip used” bitmask feedback from image source.
- Important symbols/configuration: calls `sampler_feedback_encode_mip_used(coord, layer, value!=0)`.
- Dependencies: encode header neighbor-bit update logic.
- Integration role / risks / study notes: Writes and rewrites neighboring texels; ordering/barrier strategy across passes is important for correctness.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_workgraph_complete_compaction.comp`
- Purpose: Final compaction tuning for broadcast workgraph nodes by adjusting `expander_total_groups` and amplification.
- Important symbols/configuration: reads `NodeMeta.packed_control` bit 24 flag; mutates `IndirectCommands.secondary_execute.z`.
- Dependencies: `cs_workgraph_data_structures.h`, buffer references.
- Integration role / risks / study notes: Late optimization pass; arithmetic heuristic (`average_amplification`) can affect scheduling/perf.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_workgraph_data_structures.h`
- Purpose: Shared struct definition for workgraph indirect command layout.
- Important symbols/configuration: `IndirectCommands` (48 bytes) with primary/secondary dispatch, offsets, counters, atomics.
- Dependencies: Included by multiple workgraph shaders.
- Integration role / risks / study notes: ABI-critical header; any field/order change must be synchronized across all producers/consumers and host code.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_workgraph_distribute_payload_offsets.comp`
- Purpose: Expand packed payload-offset/count records into unrolled offsets and per-node work tracking.
- Important symbols/configuration: heavy subgroup ballot/waterfall logic; `NodeMeta` bitfields; optional compact-broadcast path; writes `unrolled_offsets`, updates indirect atomics/counters.
- Dependencies: subgroup extensions, 16-bit storage extension, workgraph header structs, strict buffer layouts.
- Integration role / risks / study notes: Core expansion kernel with complex control flow and aliasing tricks; subgroup-size assumptions and atomics ordering are key risk points.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_workgraph_distribute_workgroups.comp`
- Purpose: Convert node payload counts into primary/secondary indirect dispatch commands and fused expander dispatch.
- Important symbols/configuration: specialization constants `FUSED_DIVIDER`, `COMPACT_BROADCAST_NODES`, `REQUIRE_WG_DIVIDER`; computes amplification/coalescing; handles shared-input nodes.
- Dependencies: Vulkan memory model + subgroup extensions + shared `IndirectCommands`.
- Integration role / risks / study notes: Scheduler setup stage for workgraph execution; correctness depends on divider/amplification conventions and matching host expectations.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/cs_workgraph_setup_gpu_input.comp`
- Purpose: Build indirect commands from `D3D12_NODE_GPU_INPUT`-style entry point/count input.
- Important symbols/configuration: maps entry points, applies coalesce/amplification divider, fills primary/secondary dispatch+offset packs.
- Dependencies: buffer references and specialization `REQUIRE_WG_DIVIDER`.
- Integration role / risks / study notes: Initializes workgraph execution from GPU-provided input; shared-entry-point filtering is central behavior.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_copy_image_float.frag`
- Purpose: Fragment copy path for float/depth-like channel from 1D/2D/MS array textures.
- Important symbols/configuration: `c_mode` specialization selects source type; writes both `o_color` and `gl_FragDepth`.
- Dependencies: samplerless fetch extension.
- Integration role / risks / study notes: Dual depth/color write is intentional for depth copy scenarios; wrong mode constant would sample wrong binding type.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_copy_image_stencil.frag`
- Purpose: Copy stencil values by exporting stencil reference.
- Important symbols/configuration: `GL_ARB_shader_stencil_export`, `gl_FragStencilRefARB = int(value)`.
- Dependencies: stencil export extension availability.
- Integration role / risks / study notes: Preferred stencil copy path when extension is present.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_copy_image_stencil_no_export.frag`
- Purpose: Stencil-copy fallback without stencil export; uses discard with bitmask.
- Important symbols/configuration: push constant `bit_mask`; discards fragments when masked bit unset.
- Dependencies: fixed-function stencil ops must be configured externally to realize final write.
- Integration role / risks / study notes: Emulates stencil transfer behavior via coverage/discard; pipeline state coupling is critical.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_copy_image_uint.frag`
- Purpose: Copy unsigned scalar channel from 1D/2D/MS array source.
- Important symbols/configuration: typed `utexture*` inputs, `uint o_color`.
- Dependencies: samplerless fetch extension.
- Integration role / risks / study notes: Integer color copy path with mode-selected source dimensionality.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_empty.frag`
- Purpose: No-op fragment shader.
- Important symbols/configuration: empty `main`.
- Dependencies: none beyond GLSL 450.
- Integration role / risks / study notes: Utility shader for passes where fragment stage must exist but do nothing.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_resolve_color_float.frag`
- Purpose: Fragment-based MSAA resolve for float color with min/max/average.
- Important symbols/configuration: `c_mode`, loops across `textureSamples`.
- Dependencies: samplerless texture fetch.
- Integration role / risks / study notes: Raster resolve alternative to compute resolve; behavior mirrors compute version minus sRGB toggle.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_resolve_color_sint.frag`
- Purpose: Fragment MSAA resolve for signed integer color (min/max).
- Important symbols/configuration: `itexture2DMSArray`, `ivec4 o_color`.
- Dependencies: integer texture fetch support.
- Integration role / risks / study notes: Integer resolve semantics avoid averaging.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_resolve_color_uint.frag`
- Purpose: Fragment MSAA resolve for unsigned integer color (min/max).
- Important symbols/configuration: `utexture2DMSArray`, `uvec4 o_color`.
- Dependencies: same as sint variant.
- Integration role / risks / study notes: Unsigned counterpart of integer resolve path.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_resolve_depth.frag`
- Purpose: Resolve depth from MSAA texture with min/max/average policy.
- Important symbols/configuration: writes `gl_FragDepth`; `c_mode` controls reduction.
- Dependencies: samplerless fetch.
- Integration role / risks / study notes: Depth resolve policy is explicit and configurable per pipeline variant.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_resolve_stencil.frag`
- Purpose: Resolve stencil from MSAA texture with min/max, then export stencil ref.
- Important symbols/configuration: requires `GL_ARB_shader_stencil_export`.
- Dependencies: stencil export extension.
- Integration role / risks / study notes: Direct stencil resolve path when extension exists.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_resolve_stencil_no_export.frag`
- Purpose: Stencil resolve fallback without stencil export, using `discard`+`bit_mask`.
- Important symbols/configuration: computes resolved stencil then conditionally discards.
- Dependencies: external stencil state for effective write behavior.
- Integration role / risks / study notes: Compatibility path; can be sensitive to pipeline/state interactions.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_sampler_feedback_decode_image_min_mip.frag`
- Purpose: Fragment decode of min-mip sampler feedback for array layers.
- Important symbols/configuration: defines `ARRAY`, includes decode header, compensates viewport offset via `dst_offset`.
- Dependencies: `sampler_feedback_decode.h` shared logic.
- Integration role / risks / study notes: Fragment variant of decode pipeline; coordinate offset handling is important for correctness.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_sampler_feedback_decode_image_mip_used.frag`
- Purpose: Fragment decode of “mip used” feedback for a specific mip/layer.
- Important symbols/configuration: calls `sampler_feedback_decode_mip_used`, outputs `0xff` or `0`.
- Dependencies: decode header and push constants (`mip_level`, offsets).
- Integration role / risks / study notes: Binary used/not-used output stage for diagnostics or downstream processing.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/fs_swapchain_fullscreen.frag`
- Purpose: Present-time fullscreen texture sample.
- Important symbols/configuration: input UV, `sampler2D Tex`, `textureLod(..., 0.0)`.
- Dependencies: vertex shader supplies full-screen UVs.
- Integration role / risks / study notes: Final blit/composite path for swapchain rendering.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/gs_fullscreen.geom`
- Purpose: Geometry pass-through that forwards triangle and sets `gl_Layer`.
- Important symbols/configuration: input `i_layer[3]`, emits 3-vertex strip.
- Dependencies: previous stage must output layer IDs.
- Integration role / risks / study notes: Enables layered rendering for fullscreen operations when VS cannot set layer directly.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/sampler_feedback_decode.h`
- Purpose: Shared decode helpers for sampler feedback min-mip and mip-used queries.
- Important symbols/configuration: push constants for offsets/resolutions/mip params; `fetch_mip`, `sampler_feedback_decode_min_mip`, `sampler_feedback_decode_mip_used`; encoded 4-bit-per-mip scheme and neighbor-bit interpretation.
- Dependencies: array/non-array compile path via `ARRAY`, textureGather behavior.
- Integration role / risks / study notes: Encodes the semantic contract for feedback decoding; NPOT corner handling and bit layout consistency with encoder are critical.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/sampler_feedback_encode.h`
- Purpose: Shared encode helpers for min-mip and mip-used feedback writes.
- Important symbols/configuration: push constants (`src_offset`, `dst_offset`, `resolution`, `src_mip`, `dst_mip`); writes `rg32ui` output; bit set/clear helpers for self/neighbor bits.
- Dependencies: image load/store hazards management by dispatch/barriers outside helper.
- Integration role / risks / study notes: Defines packed feedback representation and neighbor cleanup rules; race/barrier management is a key integration concern.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/vs_fullscreen.vert`
- Purpose: Fullscreen-triangle vertex shader with layer passed as varying.
- Important symbols/configuration: `o_layer = gl_InstanceIndex`; position generated from `gl_VertexIndex` bit tricks.
- Dependencies: downstream stage (e.g., geometry shader) consumes `o_layer`.
- Integration role / risks / study notes: Efficient full-screen primitive generation without vertex buffers.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/vs_fullscreen_layer.vert`
- Purpose: Fullscreen-triangle VS that writes `gl_Layer` directly.
- Important symbols/configuration: requires `GL_ARB_shader_viewport_layer_array`; `gl_Layer = gl_InstanceIndex`.
- Dependencies: extension support determines usability.
- Integration role / risks / study notes: Removes need for geometry shader in layered fullscreen passes when extension is available.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/shaders/vs_swapchain_fullscreen.vert`
- Purpose: Fullscreen-triangle VS for swapchain presentation path with UV generation.
- Important symbols/configuration: outputs `vUV = gl_Position.xy * 0.5 + 0.5`.
- Dependencies: paired with `fs_swapchain_fullscreen.frag`.
- Integration role / risks / study notes: Standard low-overhead screen-space blit vertex stage.


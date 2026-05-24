# Research: sources/graphics/mesa/src/intel/shaders/generate_draws_iris.cl

Source group: `group-021547-023a28e8d1bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/shaders/dgc.cl`
- **Purpose**: Main device-generated-commands (DGC) preprocessing/postprocessing kernel source for ANV. It builds per-sequence command buffers and associated push-constant/data payloads for graphics, compute, and RT paths.
- **Important symbols/config**: `genX(libanv_preprocess_gfx_generate)`, `genX(libanv_preprocess_cs_generate)`, `genX(libanv_postprocess_cs_generate)`, `genX(libanv_preprocess_rt_generate)`, `write_prolog_epilog`, `write_gfx_push_constant_commands`, `emit_dispatch_commands`, `merge_dwords`; heavy compile-time branching on `GFX_VER` and `GFX_VERx10`, plus WA macros (`INTEL_WA_*`).
- **Dependencies**: `libintel_shaders.h` helpers (`write_draw`, `copy_data`, `set_data`, packet writers), `dev/intel_wa.h`, `vulkan/anv_types.h`, generated `GENX(...)` pack/repack macros and Vulkan indirect-command structs.
- **Integration role**: Core GPU-side “command materialization” stage between app-provided indirect streams (`seq_base`) and executable command streams (`cmd_base`/`data_base`), including prolog/epilog control-flow patching (`MI_STORE_DATA_IMM`, `MI_BATCH_BUFFER_START`).
- **Risks**: Extremely pointer/arithmetic heavy; correctness depends on host-provided layout offsets/strides and bounds (`max_seq_count`, descriptor indices). Many architecture-specific codepaths increase regression risk across gens; subtle inline-dword address injection for mesh/task/compute can fail if descriptor metadata is inconsistent.
- **Study notes**: Start by tracing one path end-to-end (e.g., preprocess CS on `GFX_VERx10 >= 125`), then compare with legacy (`<125`) path. Focus on how push constants are staged and how command templates are repacked/OR-merged.

## FILE: `sources/graphics/mesa/src/intel/shaders/dgc_debug.cl`
- **Purpose**: Debug decoder/dumper for generated command streams (`genX(libanv_dgc_dump)`), printing recognized packet names and raw dwords.
- **Important symbols/config**: `CMD`/`CMD5` opcode helpers, switch over `cmd_base[i] & 0xffff0000`, early stop after two `MI_BATCH_BUFFER_START` packets (`bbs_count < 2`).
- **Dependencies**: `libintel_shaders.h` only; relies on OpenCL `printf` and hardcoded opcode encodings.
- **Integration role**: Runtime diagnostics for validating generated streams from DGC kernels; useful for bring-up and WA verification.
- **Risks**: Decode table is manual and can drift from packet definitions; unknown packets abort dump early. Local variable `n_dwords` shadows function parameter name, which can confuse maintenance.
- **Study notes**: Keep this file synchronized with newly emitted packets in `dgc.cl`/`generate*.cl`; treat as best-effort debug aid, not authoritative parser.

## FILE: `sources/graphics/mesa/src/intel/shaders/generate.cl`
- **Purpose**: Low-level packet-emission helpers used by higher-level generation kernels (draw, vertex/index state, batch jumps, primitive commands).
- **Important symbols/config**: `genX(write_address)`, `genX(write_3DSTATE_* )`, `genX(write_3DPRIMITIVE[_EXTENDED])`, `genX(write_MI_BATCH_BUFFER_START)`, `genX(write_draw)`, `genX(write_3DMESH_3D)`; gen guards for Gfx11+ and Gfx12.5+ features.
- **Dependencies**: `libintel_shaders.h`, Vulkan indirect draw structs, `GENX` packers.
- **Integration role**: Shared command-packet abstraction layer consumed by `dgc.cl`, `generate_draws.cl`, `generate_draws_iris.cl`.
- **Risks**: Command field correctness is architecture-sensitive; wrong predicates/topology/extended params produce hard-to-debug GPU faults. `write_draw` behavior diverges significantly for `GFX_VER <= 9` vs newer gens.
- **Study notes**: Read this as “packet DSL primitives”; then map callers to understand when each helper is used and what preconditions callers guarantee.

## FILE: `sources/graphics/mesa/src/intel/shaders/generate_draws.cl`
- **Purpose**: Kernel that writes a sequence of generated draw commands (ANV path), including optional workaround packets and ring/non-ring termination jumps.
- **Important symbols/config**: `genX(libanv_write_draw)`, `end_generated_draws`, flags from `anv_generated_draw_flags` (`INDEXED`, `PREDICATED`, `BASE`, `DRAWID`, `COUNT`, `RING_MODE`, `TBIMR`, WA flags).
- **Dependencies**: `libintel_shaders.h`, `dev/intel_wa.h`, helper functions from `generate.cl`/`util.cl`.
- **Integration role**: Per-item draw command producer for indirect pipelines; translates indexed/non-indexed indirect structs into final `3DPRIMITIVE` commands and control-flow exits.
- **Risks**: Termination logic is branchy and mode-dependent (ring vs non-ring, indirect count vs max count); WA packet sizing/offset accumulation must stay exact.
- **Study notes**: Validate `inst_offset_B` growth and final jump placement for each flag combination; these are common off-by-packet regression points.

## FILE: `sources/graphics/mesa/src/intel/shaders/generate_draws_iris.cl`
- **Purpose**: Iris/Gallium-specific variant of generated-draw kernel with Gallium indirect struct layouts and SGVS vertex-buffer injection handling.
- **Important symbols/config**: local structs `indirect_indexed_draw`/`indirect_draw`, `write_vertex_inputs_iris`, `write_draw_iris`, `end_generated_draws_iris`, `genX(libiris_write_draw)`; flag-packed metadata (`_3dprim_size`, `sgvs_id`, `mocs`) extracted from `flags`.
- **Dependencies**: `libintel_shaders.h`, packet helpers (`write_3DSTATE_VERTEX_BUFFERS`, `write_VERTEX_BUFFER_STATE`, `write_3DPRIMITIVE`, `write_MI_BATCH_BUFFER_START`).
- **Integration role**: Parallel implementation of draw generation for Iris driver conventions, including optional `MI_ARB_CHECK` prefetch re-enable on Gfx12+.
- **Risks**: Heavy semantic overloading of `flags` bitfields increases decode/maintenance risk; draw-id payload includes signed sentinel (`-1`) for indexed path and assumes consumer agreement.
- **Study notes**: Compare with `generate_draws.cl` to isolate ANV-vs-Iris contract differences (indirect struct offsets, ring behavior, SGVS handling).

## FILE: `sources/graphics/mesa/src/intel/shaders/libintel_shaders.h`
- **Purpose**: Shared ABI/header contract between CPU-side code and OpenCL kernels for Intel shader utility kernels.
- **Important symbols/config**: `anv_generated_draw_flags`, query-copy flag defines, OpenCL-only function prototypes (`write_*`, `copy_data`, `set_data`), cross-env includes (`stdint`/Vulkan vs OpenCL pack headers).
- **Dependencies**: Vulkan core headers, Mesa util/compiler enums, OpenCL-side `genxml` pack headers.
- **Integration role**: Central interface binding all shader utility sources; compile-time compatibility shim between host and device builds.
- **Risks**: Prototype semantics must match implementations exactly. `genX(set_data)` declaration parameter naming/order differs from implementation usage pattern, which is a readability/maintenance hazard.
- **Study notes**: Treat this file as contract surface; changes here should trigger a full pass over all `.cl` callers and implementations.

## FILE: `sources/graphics/mesa/src/intel/shaders/meson.build`
- **Purpose**: Build pipeline for Intel shader OpenCL sources into per-GFX SPIR-V blobs and generated C++ bindings, then static library packaging.
- **Important symbols/config**: `intel_shader_files`, `intel_shaders_gens` (80/90/110/120/125/200/300/350), `prog_mesa_clc` invocation with `-DGFX_VERx10`, `prog_vtn_bindgen2`, `libintel_shaders` static library and `idep_intel_shaders`.
- **Dependencies**: `gen_cl_xml_pack`, `intel_dev_wa_src`, compiler include paths under Mesa/intel/genxml, optional Vulkan float64 target.
- **Integration role**: Produces architecture-specialized shader binaries and host-callable bindings used by Intel Vulkan/driver code.
- **Risks**: Version matrix expansion increases build-time and compatibility surface; incorrect include/dep wiring can silently break generated headers or WA-dependent compiles.
- **Study notes**: This file defines the supported generation envelope; add new gens/features here in lockstep with source guards.

## FILE: `sources/graphics/mesa/src/intel/shaders/query_copy.cl`
- **Purpose**: Kernel implementation of query-result copy behavior (`vkCmdCopyQueryPoolResults` style semantics) with flags for width, availability, delta, partial.
- **Important symbols/config**: `genX(libanv_query_copy)`, `ANV_COPY_QUERY_FLAG_*`, per-item bounds check (`copy_item_idx >= num_queries`), delta computation from paired 64-bit values.
- **Dependencies**: `libintel_shaders.h`; assumes query memory layout (`availability` + item pairs) provided by caller parameters.
- **Integration role**: GPU-side result marshaling from internal query pool layout to destination buffer format.
- **Risks**: Layout correctness depends entirely on host-provided `query_stride`, `query_data_offset`, `num_query_items`; no deep validation. Arithmetic uses byte offsets with mixed types and can be fragile if inputs are malformed.
- **Study notes**: Verify host and kernel agree on exact query record schema; partial-result behavior intentionally writes zero when unavailable.

## FILE: `sources/graphics/mesa/src/intel/shaders/util.cl`
- **Purpose**: Generic memory utility kernels/helpers for vectorized copy/set operations used across shader utility sources.
- **Important symbols/config**: `genX(libanv_memcpy)` (lane-parallel dword copy), `genX(copy_data)` (single-lane block copy, 16B chunks), `genX(set_data)` (single-lane block fill).
- **Dependencies**: `libintel_shaders.h`; relies on OpenCL vector types (`uint4/3/2`) and pointer arithmetic.
- **Integration role**: Fundamental data movement primitive backing push-constant staging, command template cloning, and zeroing regions.
- **Risks**: Helpers assume 4-byte granularity and aligned/valid ranges from callers; no tail handling below 4 bytes. `set_data` parameter naming/order should be cross-checked against header/callers to avoid misuse.
- **Study notes**: When debugging corruption, inspect all `copy_data`/`set_data` call sizes first; most higher-level logic depends on these exact byte counts.


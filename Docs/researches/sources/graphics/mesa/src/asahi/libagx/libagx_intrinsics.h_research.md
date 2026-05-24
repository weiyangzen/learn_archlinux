# Research: sources/graphics/mesa/src/asahi/libagx/libagx_intrinsics.h

Source group: `group-020806-68de78f37bd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/asahi/libagx/compression.cl`
- **Purpose:** Implements compute-side AGX compression maintenance: in-place tile decompression (`libagx_decompress`) and fast solid-color clear of compressed surfaces (`libagx_fast_clear`).
- **Important symbols/config:** `KERNEL(32)` workgroups; `HANDLE(field)` bindless descriptor offsets; `index_metadata()` twiddled metadata addressing; MSAA helpers `decompose_px`, `sample_id`, `stretched_sa_to_px`; metadata state markers (`tile_uncompressed`, `solid_mode`).
- **Dependencies:** `libcl`, NIR intrinsics (`nir_bindless_image_*`, `nir_interleave`), AGX pack structs, `libagx_twiddle_coordinates` from intrinsics/texture utilities.
- **Integration role:** Backend utility kernels used by driver command streams for compression transitions and clears, avoiding slower graphics-pipe clears.
- **Risks:** Metadata/body coherence depends on correct barriers and tile ownership; MSAA coordinate transforms are brittle; comments indicate partially reverse-engineered compression behavior and a TODO around blocksize scaling correctness.

## `sources/graphics/mesa/src/asahi/libagx/compression.h`
- **Purpose:** Defines push-constant-style descriptor bundle for decompression kernel.
- **Important symbols/config:** `struct libagx_decompress_images` with `compressed` texture descriptor and `uncompressed` PBE descriptor; `static_assert(... == 48)` ABI lock.
- **Dependencies:** `agx_pack.h` descriptor layouts.
- **Integration role:** Shared ABI contract between host-side setup and `compression.cl`.
- **Risks:** Any descriptor packing/layout drift breaks bindless offset assumptions used by `HANDLE()`.

## `sources/graphics/mesa/src/asahi/libagx/copy.cl`
- **Purpose:** Small generic compute memcpy/memset helpers.
- **Important symbols/config:** `libagx_fill`, `libagx_copy_uint4`, `libagx_copy_uchar`, `libagx_fill_uint4`; alignment asserts for 32-bit/128-bit paths; workgroup sizes `KERNEL(32)` and `KERNEL(16)`.
- **Dependencies:** `compiler/libcl/libcl.h`.
- **Integration role:** Reusable low-level transfer/fill kernels for driver-side housekeeping.
- **Risks:** Caller must dispatch exact bounds and satisfy alignment preconditions; no explicit bounds checks.

## `sources/graphics/mesa/src/asahi/libagx/draws.cl`
- **Purpose:** Compute helpers for indirect draw preprocessing and robust indexed draw fallback.
- **Important symbols/config:** `libagx_predicate_indirect`; `libagx_draw_without_adj` (adjacency remap and index rebasing); robust path `libagx_draw_robust_index` with dynamic heap clone/zero-extend; internal memcpy/memset helpers.
- **Dependencies:** Vulkan draw structs (`libcl_vk.h`), poly geometry/heap helpers, `libagx_dgc.h` draw encoding.
- **Integration role:** Bridges API semantics (indirect count, adjacency, robustBufferAccess2) to AGX command generation.
- **Risks:** Robust path currently “TODO: multiple draws in parallel”; subgroup assumptions (`32`) are hardcoded in helper loops; correctness depends on heap allocator guarantees/alignment.

## `sources/graphics/mesa/src/asahi/libagx/geometry.cl`
- **Purpose:** Geometry/input-assembly/tessellation support kernels (statistics, restart handling, GS/tess setup, prefix sums).
- **Important symbols/config:** `libagx_increment_ia*`, `libagx_unroll_restart`, `libagx_gs_setup_indirect`, `libagx_prefix_sum_geom`, `libagx_prefix_sum_tess`; heavy use of `poly_*` routines.
- **Dependencies:** `poly/cl/restart.h`, `poly/geometry.h`, `poly/prim.h`, `poly/tessellator.h`, math/util headers.
- **Integration role:** Offloads draw preparation and primitive accounting to compute for software-emulated pipeline stages.
- **Risks:** Some scalar fallback logic is explicitly non-vectorized (`TODO`); relies on synchronization/atomic behavior in large (`1024`) workgroups; malformed draw/index parameters can propagate widely.

## `sources/graphics/mesa/src/asahi/libagx/helper.cl`
- **Purpose:** Long-running helper kernel servicing doorbell-driven runtime ops (currently stack map/unmap for spill handling).
- **Important symbols/config:** Doorbell codes (`DB_NEXT/ACK/NACK`), opcodes (`OP_STACK_ALLOC/FREE/.../END`), core-local allocator accounting, stack map intrinsics.
- **Dependencies:** `helper.h` shared structs, AGX helper intrinsics (`nir_load_helper_*`, `nir_stack_*`, `nir_doorbell_agx`).
- **Integration role:** Firmware/driver coordination path for dynamic scratch/stack management per core.
- **Risks:** Infinite loop protocol-sensitive; unsupported threadgroup ops always NACK; default case writes to sentinel MMIO-like address then exits (debug/safety behavior).

## `sources/graphics/mesa/src/asahi/libagx/helper.h`
- **Purpose:** Defines helper-kernel shared memory layout and limits.
- **Important symbols/config:** Core/cluster caps (`AGX_MAX_*`), `AGX_SPILL_SIZE_BUCKETS`, structs `agx_helper_block`, `agx_helper_core`, `agx_helper_header`, size `static_assert`s.
- **Dependencies:** `libcl.h`, `agx_pack.h`, `DEVICE`/`PACKED` macros.
- **Integration role:** ABI-stable contract between CPU setup logic and GPU helper kernel.
- **Risks:** Capacity constants and packed layout are hard ABI constraints; mismatch causes incorrect per-core bookkeeping or memory corruption.

## `sources/graphics/mesa/src/asahi/libagx/libagx_dgc.h`
- **Purpose:** Central helper header for AGX command stream construction (CDM/VDM), draw/grid abstractions, and USC packing.
- **Important symbols/config:** Macros `agx_push`, `agx_push_packed`; draw/grid/workgroup structs; barrier enums; helpers like `agx_cdm_launch`, `agx_vdm_draw`, `agx_*_barrier`, jump/call/return/terminate ops; `agx_shader` and `agx_usc_builder`; adjacency remap helper.
- **Dependencies:** `libcl`, shader enums, `agx_pack.h` generated packet definitions, bitfield/alignment helpers.
- **Integration role:** Shared command-encoding substrate used by multiple kernels (`draws.cl` and others) and likely host/device cooperative command generation.
- **Risks:** Many barrier bits are undocumented (`unk_*`) and intentionally over-conservative; chip-specific quirks embedded inline; mistakes here affect global command correctness.

## `sources/graphics/mesa/src/asahi/libagx/libagx_intrinsics.h`
- **Purpose:** Declares AGX/NIR-specific builtin intrinsics and shared helper prototypes.
- **Important symbols/config:** Doorbell/stack/helper intrinsics; bindless image load/store/bindless-handle constructor; `nir_interleave`; `libagx_twiddle_coordinates`.
- **Dependencies:** `libcl.h`.
- **Integration role:** Interface layer between OpenCL-like kernel code and backend-lowered AGX/NIR intrinsics.
- **Risks:** Pure declaration header; any signature drift vs compiler-lowered implementations breaks codegen/runtime behavior.

## `sources/graphics/mesa/src/asahi/libagx/meson.build`
- **Purpose:** Build graph for libagx compute shader bundle generation.
- **Important symbols/config:** `libagx_shader_files`; `custom_target` invoking `mesa_clc` -> `libagx.spv`; `vtn_bindgen2` -> generated `libagx.cpp/libagx.h`; include paths and `agx_pack` dependency.
- **Dependencies:** Meson tools `prog_mesa_clc`, `prog_vtn_bindgen2`, generated `agx_pack`, shared `cl_args`.
- **Integration role:** Converts `.cl` kernels into linked host-consumable generated sources.
- **Risks:** Include path/order and toolchain coupling are strict; missing shader in list means silent feature omission from generated blob.

## `sources/graphics/mesa/src/asahi/libagx/query.cl`
- **Purpose:** Query subsystem compute kernels (copy/reset query results, GL translation, stats updates, timestamp copy, immediate writes).
- **Important symbols/config:** `query_report` indirection for occlusion remap; Vulkan flags handling in `libagx_copy_query`; unavailable sentinel `LIBAGX_QUERY_UNAVAILABLE`; kernels for XFB counter copy and CS invocation accounting.
- **Dependencies:** `libcl`, `libcl_vk`, `query.h`, `vk_write_query` helper.
- **Integration role:** Implements API-visible query semantics on GPU-side memory with optional availability tracking.
- **Risks:** Semantics vary by pool mode (`availability` present vs sentinel in results); volatile timestamp copy reflects uncertain cache behavior; callers must match `reports_per_query` and strides correctly.

## `sources/graphics/mesa/src/asahi/libagx/query.h`
- **Purpose:** Shared query helper structs/constants.
- **Important symbols/config:** `libagx_xfb_counter_copy`, `libagx_imm_write`, `LIBAGX_QUERY_UNAVAILABLE = -1`.
- **Dependencies:** `libcl.h` `DEVICE` pointer macro.
- **Integration role:** ABI bridge for query utility kernels and host-side argument packing.
- **Risks:** Pointer-bearing structs require exact layout and address-space correctness.

## `sources/graphics/mesa/src/asahi/libagx/tessellation.cl`
- **Purpose:** Setup kernel for tessellation indirect workflow (allocations, parameter wiring, grid generation).
- **Important symbols/config:** `libagx_tess_setup_indirect`; calculates in/out patch counts; single heap blob partitioned into TCS outputs, patch coords, counts, VS output buffer; fills three dispatch grids (VS, TCS, tess stage).
- **Dependencies:** `poly/geometry.h`, `poly/tessellator.h`, heap/index buffer helpers.
- **Integration role:** Pre-dispatch orchestration for tess pipeline emulation path.
- **Risks:** Manual offset math in a monolithic allocation is fragile; comment notes duplicated index-offset logic; assumes indirect draw layout (`5` words).

## `sources/graphics/mesa/src/asahi/libagx/tessellator.cl`
- **Purpose:** Thin kernel wrappers invoking poly tessellator routines by primitive type.
- **Important symbols/config:** `libagx_tess_isoline`, `libagx_tess_tri`, `libagx_tess_quad`, all `KERNEL(64)`.
- **Dependencies:** `poly/cl/tessellator.h`.
- **Integration role:** Dispatch entrypoints selected by higher-level tess setup/control logic.
- **Risks:** Logic is delegated entirely; correctness/perf mostly depends on poly tessellator internals and dispatch sizing.

## `sources/graphics/mesa/src/asahi/libagx/tessellator.h`
- **Purpose:** Macro-based dispatch helper to choose tessellation kernel by primitive.
- **Important symbols/config:** `libagx_tessellate(...)` macro selecting quad/tri/isoline with assertion fallback.
- **Dependencies:** `poly/tessellator.h` enums.
- **Integration role:** Compile-time convenience for call sites issuing tessellation kernels.
- **Risks:** Macro side effects/argument evaluation caveats; primitive enum assumptions are strict.

## `sources/graphics/mesa/src/asahi/libagx/texture.cl`
- **Purpose:** Texture/image utility routines: size/levels/samples queries, robustness workaround, twiddled addressing, texel address math, RGB32 emulation helpers.
- **Important symbols/config:** `libagx_txs`, `libagx_texture_samples`, `libagx_texture_levels`, `libagx_lower_txf_robustness`, `libagx_twiddle_coordinates`, `libagx_image_texel_address`, buffer texture/image offset helpers.
- **Dependencies:** AGX ABI/packing (`agx_unpack`), intrinsics (`nir_interleave`), descriptor software fields (`*_sw`), zero-page null descriptor convention.
- **Integration role:** Core address/shape logic shared by shader lowerings and image/texture operations across libagx kernels.
- **Risks:** Heavy dependence on descriptor software-defined fields and layout invariants; robustness workaround appears hardware-generation-specific (comment notes possible erratum); twiddling math errors would corrupt broad texture/image access paths.

### Cross-file study notes
- `libagx_dgc.h` + `libagx_intrinsics.h` form the key abstraction boundary: packet encoding and intrinsics are foundational for nearly all kernels.
- Compression and texture address math are tightly coupled (`libagx_twiddle_coordinates` shared), so study together for correctness/perf.
- Several paths explicitly document incomplete HW understanding (`unk_*` barriers, compression TODOs), so validation relies on CTS/regression behavior rather than formal hardware docs.


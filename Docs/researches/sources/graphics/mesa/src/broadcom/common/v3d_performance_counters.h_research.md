# Research: sources/graphics/mesa/src/broadcom/common/v3d_performance_counters.h

Source group: `group-020815-727f6d8e3181`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/broadcom/common/v3d_cpu_tiling.h`
- **Purpose:** Inline CPU-side load/store helpers for a single 64-byte V3D utile, shared by V3D/VC4 tiling code.
- **Important symbols/config:** `v3d_load_utile`, `v3d_store_utile`; fast paths for `gpu_stride == 8` and `16`; build/arch gates `V3D_BUILD_NEON`, `DETECT_ARCH_ARM`, `DETECT_ARCH_AARCH64`.
- **Dependencies:** Inline ARM/AArch64 NEON asm and `memcpy` fallback; assumes GNU C pointer arithmetic on `void *`.
- **Integration role:** Called by higher-level tiled image transfer code to accelerate whole-utile moves while preserving generic fallback behavior.
- **Risks:** Architecture-specific asm maintenance burden, potential portability issues outside GNU-style C, and performance drop to scalar loop for unsupported stride/arch cases.
- **Study notes:** The core invariant is “64-byte utile moved as 8 rows” with row width determined by `gpu_stride`.

### `sources/graphics/mesa/src/broadcom/common/v3d_csd.h`
- **Purpose:** Bitfield definitions for compute-shader dispatch (CSD) configuration words.
- **Important symbols/config:** `V3D_CSD_CFG012_*_SHIFT`, `V3D_CSD_CFG3_*`, `V3D_CSD_CFG5_*` flags (`PROPAGATE_NANS`, `SINGLE_SEG`, `THREADING`).
- **Dependencies:** None beyond consumers that build HW packets.
- **Integration role:** Central constants used by command-list emission code for packing compute dispatch fields.
- **Risks:** Bit-position drift vs hardware spec would silently misprogram dispatch.
- **Study notes:** Pure header metadata; correctness depends on packet encoders using these shifts consistently.

### `sources/graphics/mesa/src/broadcom/common/v3d_debug.c`
- **Purpose:** Implements `V3D_DEBUG` environment flag parsing and shader-stage debug flag queries.
- **Important symbols/config:** Global `v3d_mesa_debug`; `debug_control[]` flag table; `DEBUG_GET_ONCE_FLAGS_OPTION`; `v3d_debug_flag_for_shader_stage`; `v3d_process_debug_variable`.
- **Dependencies:** Mesa util debug framework (`util/u_debug.h`), stage enums (`shader_enums.h` via header), macros/assert helpers.
- **Integration role:** Runtime debug switchboard shared by compiler and driver paths.
- **Risks:** Flag table and header bitmasks must stay synchronized; stage count hardcoded by `STATIC_ASSERT(MESA_SHADER_STAGES == 6)`.
- **Study notes:** Some flags are backend-specific (`v3d only` / `v3dv only`), so behavior differs by frontend.

### `sources/graphics/mesa/src/broadcom/common/v3d_debug.h`
- **Purpose:** Public debug flag definitions and lightweight helpers for V3D debug checks.
- **Important symbols/config:** `V3D_DEBUG_*` bitmask constants, `V3D_DEBUG_SHADERS` aggregate mask, `V3D_DBG(flag)` macro, exported `v3d_mesa_debug`.
- **Dependencies:** `compiler/shader_enums.h`, standard integer types.
- **Integration role:** Shared contract between debug parser (`v3d_debug.c`) and all callsites that gate logging/behavior.
- **Risks:** Adding new flags requires coordinated updates in both this header and `debug_control[]`.
- **Study notes:** Bit allocations are sparse (e.g., gap at bit 17), so treat values as ABI-like constants inside Mesa.

### `sources/graphics/mesa/src/broadcom/common/v3d_device_info.c`
- **Purpose:** Queries kernel DRM params and populates `v3d_device_info`.
- **Important symbols/config:** `v3d_get_device_info`; `DRM_V3D_PARAM_*` queries (IDENT0/1, HUB_IDENT3, perf counters, reset counter); version decoding logic.
- **Dependencies:** V3D DRM UAPI (`drm-uapi/v3d_drm.h`), logging (`mesa_loge`), OS page size helper, caller-provided ioctl function pointer.
- **Integration role:** Hardware capability discovery entrypoint used during driver init to select generation-specific behavior.
- **Risks:** Explicitly supports only versions `4.2` and `7.1`; future hardware returns failure until code is extended.
- **Study notes:** Optional params degrade gracefully (`max_perfcnt=0`, `has_reset_counter=false`) when kernel lacks support.

### `sources/graphics/mesa/src/broadcom/common/v3d_device_info.h`
- **Purpose:** Defines hardware capability struct and small feature predicates.
- **Important symbols/config:** `struct v3d_device_info`; `V3D_TFU_READAHEAD_SIZE`; helpers `v3d_device_has_draw_index`, `v3d_device_has_unpack_sat`, `v3d_device_has_unpack_max0`.
- **Dependencies:** Basic C types, bool.
- **Integration role:** Shared capability model across compiler, command emission, and resource/layout logic.
- **Risks:** Revision/compat-revision thresholds encode hardware knowledge that must be kept current.
- **Study notes:** `cle_readahead` and `page_size` are practical safety/allocation parameters, not just descriptive metadata.

### `sources/graphics/mesa/src/broadcom/common/v3d_limits.h`
- **Purpose:** Centralizes V3D architectural/resource limits and tile-allocation constants.
- **Important symbols/config:** `V3D_CHANNELS`, stage input limits, sampler/sample/render-target limits, image/mip limits, tile alloc block sizes and enum conversions.
- **Dependencies:** Macro helpers like `MAX3` expected from including context.
- **Integration role:** Used for API cap exposure, compiler assumptions, render/tile memory planning.
- **Risks:** Hard limits tied to HW quirks (e.g., mip-level cap lowered from theoretical max) can cause regressions if changed casually.
- **Study notes:** `V3D_MAX_RENDER_TARGETS(ver)` and tile alloc block sizes are generation/pipeline sensitive and influence memory pressure.

### `sources/graphics/mesa/src/broadcom/common/v3d_macros.h`
- **Purpose:** Compile-time symbol prefixing for generation-specialized code (`V3D21/42/71`).
- **Important symbols/config:** `V3DX(x)`, `v3dX(x)`, required `V3D_VERSION`.
- **Dependencies:** Preprocessor-only; no runtime deps.
- **Integration role:** Enables shared templates to emit version-specific symbol names cleanly.
- **Risks:** Missing `V3D_VERSION` mapping causes hard compile failure (intentional guardrail).
- **Study notes:** This is part of Mesa’s “compile once per generation” pattern.

### `sources/graphics/mesa/src/broadcom/common/v3d_performance_counters.h`
- **Purpose:** Declares generation-specific performance counter metadata tables.
- **Important symbols/config:** `v3d_performance_counters[][3]` with indices `CATEGORY/NAME/DESCRIPTION`; conditional blocks for `V3D_VERSION >= 71`, `>= 42`, else empty.
- **Dependencies:** `V3D_VERSION` preprocessor define.
- **Integration role:** Supplies human-readable perf counter catalog for tooling/UI/perf query layers.
- **Risks:** Large static tables are easy to desync from kernel/hardware counter IDs if surrounding mapping code changes.
- **Study notes:** Names are normalized strings intended for stable reporting keys.

### `sources/graphics/mesa/src/broadcom/common/v3d_tfu.h`
- **Purpose:** TFU (Texture Formatting Unit) register/bitfield definitions for different generations.
- **Important symbols/config:** `V3D33_TFU_*` and `V3D71_TFU_*` format/stride/nummm/otype/iformat shifts and enums.
- **Dependencies:** None; consumed by TFU job packet builders.
- **Integration role:** Shared constants for encoding TFU input/output formats and mip behavior.
- **Risks:** Cross-generation field differences are substantial; using wrong family macros can produce invalid jobs.
- **Study notes:** Both families include “disable level 0 write” bits (`DIMTW`/`DIMTW` equivalent naming differs).

### `sources/graphics/mesa/src/broadcom/common/v3d_tiling.c`
- **Purpose:** Core pixel address and transfer logic for V3D tiled layouts (UIF, UBLINEAR, LINEARTILE).
- **Important symbols/config:** `v3d_utile_width/height`; per-layout offset calculators; `v3d_move_pixels_unaligned`; `v3d_move_pixels_general_percpp`; `v3d_load_tiled_image`; `v3d_store_tiled_image`.
- **Dependencies:** `pipe_box`, logging/macros, `v3d_cpu_tiling.h` fast utile copy helpers.
- **Integration role:** CPU<->GPU data marshaling for tiled resources, used by resource upload/download and format/layout handling.
- **Risks:** Complex address math and alignment splits are bug-prone; mistakes create subtle corruption. Performance depends heavily on aligned utile fast-path coverage.
- **Study notes:** Strategy is “bulk whole-utiles first, edge pixels fallback.” `cpp`-specialized dispatch avoids repeated branch cost in inner loops.

### `sources/graphics/mesa/src/broadcom/common/v3d_tiling.h`
- **Purpose:** Public API/types for V3D tiling modes and tiled image load/store helpers.
- **Important symbols/config:** `enum v3d_tiling_mode` (`RASTER`, `LINEARTILE`, `UBLINEAR_*`, `UIF_*`); prototypes for utile geometry and image transfer functions.
- **Dependencies:** `util/format/u_format.h`; forward `pipe_box`.
- **Integration role:** Common interface consumed by resource/layout code and tiling implementation.
- **Risks:** Mode semantics must match both HW packet “memory format” fields and software address calculators.
- **Study notes:** Header comments explain UIF block hierarchy clearly and are worth using as mental model.

### `sources/graphics/mesa/src/broadcom/common/v3d_util.c`
- **Purpose:** Misc shared utility logic: compute supergroup packing, tile-size selection, primitive/swizzle translation, tile alloc sizing, and stride math.
- **Important symbols/config:** `v3d_csd_choose_workgroups_per_supergroup`, `v3d_choose_tile_size`, `v3d_translate_pipe_swizzle`, `v3d_hw_prim_type`, `v3d_tile_alloc_sizes`, `v3d_compute_rt_row_row_stride_128_bits`.
- **Dependencies:** `v3d_device_info`, `v3d_limits`, utility macros/math.
- **Integration role:** Bridges high-level pipeline choices to hardware-friendly encodings/sizes across graphics and compute paths.
- **Risks:** Heuristic formulas (especially tile alloc preallocation) trade memory vs stall risk; integer products may overflow for extreme inputs if not bounded upstream.
- **Study notes:** V3D 7.x tile sizing is materially different from 4.x and accounts for depth-TLB reallocation behavior.

### `sources/graphics/mesa/src/broadcom/common/v3d_util.h`
- **Purpose:** Declarations and inline helpers for shared V3D utility functions, plus version dispatch/ioctl wrapper.
- **Important symbols/config:** `v3d_X(devinfo, thing)` function-pointer selector for 4.2 vs 7.1; `log2_tile_size`; `v3d_ioctl` simulator-vs-DRM shim.
- **Dependencies:** `v3d_device_info`, shader/format enums, conditional include of simulator or `xf86drm.h`.
- **Integration role:** Common header used by both real-driver and simulator builds to keep callsites uniform.
- **Risks:** `v3d_X` hard-fails unknown versions (`UNREACHABLE`), so device-info version support and util dispatch must evolve together.
- **Study notes:** This file is a key “portability seam” between runtime targets (simulator vs kernel DRM).


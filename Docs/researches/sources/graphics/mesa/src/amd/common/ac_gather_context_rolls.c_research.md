# Research: sources/graphics/mesa/src/amd/common/ac_gather_context_rolls.c

Source group: `group-020696-2c789f59eb62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/common/ac_formats.c`
- **Purpose:** Central translation layer from Gallium `pipe_format` / `util_format_description` to AMD HW encodings for buffer, texture, color-buffer, depth-buffer, swizzle, endian, and RB+ export/downconvert behavior.
- **Important symbols/config:**
  - Buffer/texture translators: `ac_translate_buffer_numformat`, `ac_translate_buffer_dataformat`, `ac_translate_tex_numformat`, `ac_translate_tex_dataformat`.
  - CB/DB mappings: `ac_get_cb_format`, `ac_get_cb_number_type`, `ac_translate_dbformat`, `ac_is_colorbuffer_format_supported`, `ac_is_zs_format_supported`.
  - Swizzle/packing helpers: `ac_translate_colorswap`, `ac_colorformat_endian_swap`, `ac_border_color_swizzle`, `ac_simplify_cb_format`, `ac_alpha_is_on_msb`.
  - Feature gating/workarounds: `ac_is_reduction_mode_supported`, `ac_set_sx_downconvert_state_for_mrt` (RB+ programming plus GFX10.3–11 `R9G9B9E5` color-mask workaround).
- **Dependencies:** `util/format` metadata, `radeon_info` chip identity (`gfx_level`, `family`), register bitfield macros from `amdgfxregs.h`.
- **Integration role:** Used by pipeline state setup to emit correct register values for images/render targets and to avoid known ASIC-specific hangs/corruption paths.
- **Risks:**
  - Many hardcoded per-format/per-ASIC branches; adding new formats or gfx levels can silently return invalid (`~0`/`INVALID`) if not updated.
  - Correctness depends on exact swizzle/mask logic; subtle regressions can affect blending, MRT masks, stencil sampling, or RB+ performance.
  - Legacy chip exceptions (Carrizo, GFX8, GFX10.3 bugs) are easy to break during refactors.
- **Study notes:** Track each return enum to the specific hardware register field (`BUF_*`, `IMG_*`, `CB_*`, `DB_*`, `SX_*`); this file is effectively the format capability matrix plus workaround policy.

## `sources/graphics/mesa/src/amd/common/ac_formats.h`
- **Purpose:** Public API declarations for AMD format translation helpers used across common/radeonsi/radv code.
- **Important symbols/config:** Declares all entry points from `ac_formats.c`, including RB+ state helper `ac_set_sx_downconvert_state_for_mrt`.
- **Dependencies:** `amd_family.h`, `u_format.h`, `radeon_info`.
- **Integration role:** Contract boundary; callers should use these helpers instead of re-encoding format logic.
- **Risks:** Header/API drift if function semantics change without corresponding caller updates.
- **Study notes:** Useful index of all format-related facilities in `ac` common layer.

## `sources/graphics/mesa/src/amd/common/ac_gather_context_rolls.c`
- **Purpose:** Offline/diagnostic utility to detect and summarize context rolls from parsed PM4 IB streams for performance analysis.
- **Important symbols/config:**
  - State trackers: `ac_context_reg_state`, `ac_context_reg_deltas`, `ac_context_roll_ctx`.
  - Core parser: `ac_ib_gather_context_rolls`.
  - Roll/event handlers: `ac_roll_context`, `ac_record_wait_idle`, `ac_record_set_context_reg`.
  - Output entry point: `ac_gather_context_rolls`.
- **Dependencies:** Packet decode macros (`sid.h`), register tables (`sid_tables.h`), bitsets/hash/dynarray utilities.
- **Integration role:** Debug tooling path; consumes captured IBs plus optional annotation markers and emits per-roll changed register masks.
- **Risks:**
  - Intentionally aborts on unhandled packets (`PKT3_CONTEXT_REG_RMW`, etc.); new packet types require parser extension.
  - `CLEAR_STATE` defaults are manually encoded and gfx-level-conditional; stale defaults can skew diagnostics.
  - Chained IB handling is conservative (`PKT3_INDIRECT_BUFFER` returns early).
- **Study notes:** Colorized output marks non-changing writes vs changed bitmasks; high-frequency rolls are expected to guide driver state reduction work.

## `sources/graphics/mesa/src/amd/common/ac_gpu_info.c`
- **Purpose:** Main hardware/driver capability discovery and policy derivation for AMD GPUs, filling `radeon_info` and compiler-facing limits/workarounds.
- **Important symbols/config:**
  - Query pipeline: `ac_query_gpu_info` (DRM checks, IP/fw/memory queries, chip identify, feature/bug/tess/compiler fills).
  - Fill stages: `ac_fill_hw_ip_info`, `ac_identify_chip`, `ac_fill_memory_info`, `ac_fill_hw_info`, `ac_fill_tiling_info`, `ac_fill_feature_info`, `ac_fill_bug_info`, `ac_fill_tess_info`, `ac_fill_compiler_info`.
  - Env/config hooks: `AMD_CU_MASK`, `AMD_USERQ`, `AMD_PARSE_IB`; deprecated `AMD_FORCE_FAMILY`.
  - Utility outputs: UUID helpers, `ac_print_gpu_info`, compute resource limits, task ring sizing, memory ops/clock.
- **Dependencies:** `ac_linux_drm` wrappers, kernel `drm_amdgpu` info structs, shader/util helpers, register macros.
- **Integration role:** Foundational runtime source of truth for scheduling limits, feature enablement, workaround toggles, queue behavior, and memory/ring sizing across drivers.
- **Risks:**
  - Large matrix of ASIC-specific conditions; wrong predicates can cause hangs, corruption, or disabled performance features.
  - Kernel-version assumptions are explicit (requires DRM 3.54+); behavior varies with `drm_minor`.
  - Fallback heuristics (cache sizes, max submitted IBs) are intentionally approximate when kernel queries fail.
  - Env overrides (`AMD_CU_MASK`, `AMD_USERQ`) can create surprising behavior if invalid or misunderstood.
- **Study notes:** Read in pass order: identify chip/IP -> derive raw hardware numbers -> derive feature/bug booleans -> derive compiler limits; many downstream decisions key off these booleans.

## `sources/graphics/mesa/src/amd/common/ac_gpu_info.h`
- **Purpose:** Defines `radeon_info`, `ac_compiler_info`, task ring metadata, enums, and GPU-info query/fill API.
- **Important symbols/config:**
  - Major structs: `radeon_info`, `ac_compiler_info`, `amd_ip_info`, `ac_task_info`.
  - Constants: channel interleave (`AMD_MEMCHANNEL_INTERLEAVE_BYTES`), mesh scratch sizing constants.
  - API declarations for all query/fill/helper functions.
  - Extensive memory-channel performance guidance comment block.
- **Dependencies:** `amd_family.h`, `ac_video.h`, standard C types.
- **Integration role:** Core shared contract between winsys/common code and frontends (radeonsi/radv/rusticl).
- **Risks:** Struct layout stability matters (e.g., compiler cache keys); adding fields/bitfields must preserve ABI/serialization expectations.
- **Study notes:** The comments document performance intent behind several later heuristics (ring entry sizing, channel distribution).

## `sources/graphics/mesa/src/amd/common/ac_guardband.c`
- **Purpose:** Computes clip/discard guardband rectangles and hardware screen offsets for viewport clipping/culling optimization.
- **Important symbols/config:**
  - `ac_compute_guardband` performs offset centering, quantization-mode-dependent range math, and discard inflation for point/line half-size.
  - Uses gfx-level-dependent offset alignment and max offset caps.
- **Dependencies:** `radeon_info` (`gfx_level`, `se_tile_repeat`), quantization enum from `ac_guardband.h`, utility clamps/min/max macros.
- **Integration role:** Feeds rasterization state programming (clip/discard bounds + `PA_SU_HARDWARE_SCREEN_OFFSET`) to reduce clipping cost while preserving correctness.
- **Risks:**
  - Sensitive to divide-by-zero/degenerate viewport handling (explicit 0x0 fallback).
  - Wrong quantization/range assumptions can produce over-cull or excessive clipping.
- **Study notes:** Core idea: center viewport in representable range to maximize symmetric guardband.

## `sources/graphics/mesa/src/amd/common/ac_guardband.h`
- **Purpose:** Guardband model definitions and API.
- **Important symbols/config:**
  - `enum ac_quant_mode` (three fixed-point quantization modes).
  - `struct ac_guardband` (clip/discard extents and hardware offsets).
  - Detailed conceptual documentation of discard vs clip rectangles and optimization intent.
- **Dependencies:** Forward `radeon_info`.
- **Integration role:** Shared semantics for state setup code that consumes computed guardband values.
- **Risks:** Misinterpreting `discard_*` vs `clip_*` can cause either incorrect clipping or lost optimization.
- **Study notes:** Header comments are the best high-level explanation of AMD guardband behavior in this directory.

## `sources/graphics/mesa/src/amd/common/ac_hw_stage.h`
- **Purpose:** Enumerates AMD hardware shader stages and documents API-to-HW stage mappings across GFX generations and NGG/mesh modes.
- **Important symbols/config:** `enum ac_hw_stage` values (`LOCAL`, `HULL`, `EXPORT`, `LEGACY_GEOMETRY`, `VERTEX`, `NGG`, `PIXEL`, `COMPUTE`) with per-generation meaning comments.
- **Dependencies:** None beyond enum consumers.
- **Integration role:** Canonical stage taxonomy used by compiler/pipeline codepaths.
- **Risks:** Semantic confusion if callers assume API stage meaning rather than generation-specific HW meaning.
- **Study notes:** The table in comments is essential for understanding merged-stage compilation on GFX9+ and NGG.

## `sources/graphics/mesa/src/amd/common/ac_ib_parser.c`
- **Purpose:** Standalone CLI tool to parse IB binaries with `ac_parse_ib`.
- **Important symbols/config:**
  - `main` expects `[LLVM processor] [IB filenames...]`.
  - Resolves `family`/`gfx_level` via `ac_get_llvm_processor_name` + `ac_get_gfx_level`.
  - For each file: load bytes, set up `ac_ib_parser`, call `ac_parse_ib`.
- **Dependencies:** `ac_debug` parser helpers, chip-name mapping APIs.
- **Integration role:** Developer/debug utility for PM4/IB inspection outside runtime.
- **Risks:** Minimal validation (raw binary read, size assumptions); malformed files may produce parser errors.
- **Study notes:** Useful companion to `AMD_PARSE_IB` path in `ac_query_gpu_info`.

## `sources/graphics/mesa/src/amd/common/ac_linux_drm.c`
- **Purpose:** Linux DRM/AMDGPU (and optional virtio AMDGPU) abstraction layer for device init, BO/VA ops, CS submission, syncobjs, info queries, and userqueue ioctls.
- **Important symbols/config:**
  - Device lifecycle: `ac_drm_device_initialize`, `ac_drm_device_deinitialize`.
  - Memory/VA: `ac_drm_bo_*`, `ac_drm_va_range_*`, metadata/query helpers.
  - Queue/submit/sync: `ac_drm_cs_*`, raw submit, fence wait/query, timeline sync, userqueue ops.
  - Query surfaces: firmware/IP/memory/sensor/video/GPUVM fault/MMR readers.
- **Dependencies:** libdrm/amdgpu ABI, util sync provider abstraction, optional `amdvgpu` virtio backend.
- **Integration role:** Backend transport used by GPU-info discovery and likely winsys submission/memory management paths.
- **Risks:**
  - Subtle semantic differences between amdgpu and virtio paths.
  - Timeout conversion and ioctl failure handling must be correct to avoid hangs/spurious failures.
  - Many thin wrappers rely on exact kernel ABI struct layout/flags.
- **Study notes:** Good file to map high-level driver operations to specific DRM ioctls.

## `sources/graphics/mesa/src/amd/common/ac_linux_drm.h`
- **Purpose:** Public interface and platform compatibility definitions for the DRM abstraction layer.
- **Important symbols/config:**
  - On non-Windows: includes real amdgpu/drm headers.
  - On Windows: provides large fallback macro/struct/type shims to allow compilation.
  - Declares `ac_drm_device`, `ac_drm_bo`, import result struct, and all `ac_drm_*` APIs.
- **Dependencies:** Platform headers, `u_stub.h` for stubbed symbols.
- **Integration role:** ABI boundary for all common code using DRM services.
- **Risks:** Windows shim definitions can diverge from upstream ABI; signature drift between header and implementation is high impact.
- **Study notes:** Treat as portability + API surface file; implementation details live in `.c`.

## `sources/graphics/mesa/src/amd/common/ac_msgpack.c`
- **Purpose:** Small msgpack encoder for maps/arrays/strings/unsigned integers into a growable byte buffer.
- **Important symbols/config:**
  - Buffer lifecycle: `ac_msgpack_init`, `ac_msgpack_destroy`, `ac_msgpack_resize_if_required`.
  - Encoders: `ac_msgpack_add_fixmap_op`, `ac_msgpack_add_fixarray_op`, `ac_msgpack_add_fixstr`, `ac_msgpack_add_uint`.
  - Uses explicit msgpack opcode constants and big-endian byte order (`util_bswap*`).
- **Dependencies:** stdlib/string utilities and `util/u_math.h`.
- **Integration role:** Utility serialization path for components needing compact structured binary payloads.
- **Risks:**
  - Uses raw pointer casts for integer writes; potential alignment/aliasing concerns on strict platforms.
  - Resize failure only causes early return; no explicit error propagation in writer APIs beyond silent no-op.
- **Study notes:** Scope is intentionally limited (no signed int API despite constants, no nested object helpers).

## `sources/graphics/mesa/src/amd/common/ac_msgpack.h`
- **Purpose:** Public struct and function declarations for the local msgpack writer.
- **Important symbols/config:** `struct ac_msgpack { mem, mem_size, offset }` and encoder API declarations.
- **Dependencies:** Requires integer typedefs from includers (header itself is minimal).
- **Integration role:** Small utility contract used by callers that manage serialized blobs.
- **Risks:** Caller must manage initialization/destroy and inspect buffer ownership/lifetime correctly.
- **Study notes:** Pair with `.c` to understand failure behavior and supported msgpack types only.


# Research: sources/multimedia/ffmpeg/libswscale/ops_dispatch.c

Source group: `group-023610-8591b3772d44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libswscale/input.c`
- **Purpose:** Legacy/libswscale input adapters that normalize many packed/planar source pixel formats into internal Y/U/V/A working planes (mostly 8/16-bit), plus `ff_sws_init_input_funcs()` dispatcher wiring format -> converter callbacks.
- **Important symbols/config:** Macro-generated converter families (`RGB64FUNCS`, `RGB48FUNCS`, `RGB16_32FUNCS`, `p01x_wrapper`, `shf16_wrapper`, `rgbf32_funcs_endian`, `rgbaf16_funcs_endian`), endian helpers (`AV_RL16/RB16`, `IS_BE`), fixed-point coefficients (`rgb2yuv[RY/RU/... ]`, `RGB2YUV_SHIFT`), and `c->chrSrcHSubSample` branch for UV half-resolution chroma paths.
- **Dependencies:** `libavutil` intread/bswap/assert/float helpers; pixel format enums/macros from swscale internals; half-float conversion tables (`Half2FloatTables`) via `opq`.
- **Integration role:** This is the format-ingest boundary for swscale’s classic path; `ff_sws_init_input_funcs()` sets `lumToYV12`, `chrToYV12`, `alpToYV12`, and planar readers consumed downstream by scaling/color-conversion kernels.
- **Risks:** Very macro-dense and format-matrix-heavy (easy regression when adding formats); many endian/bit-shift assumptions; several `src1==src2` asserts encode hidden calling contracts; monochrome tail logic (`monowhite2Y_c`/`monoblack2Y_c`) is subtle and worth re-validating for width edge cases.
- **Study notes:** Start from `ff_sws_init_input_funcs()` switch tables, then trace one packed RGB path, one semiplanar YUV path, and one float path to understand normalization patterns.

### `sources/multimedia/ffmpeg/libswscale/libswscale.v`
- **Purpose:** ELF symbol version script controlling exported ABI.
- **Important symbols/config:** `LIBSWSCALE_MAJOR` exports only `swscale_*` and `sws_*`; everything else is `local`.
- **Dependencies:** Linker version-script support.
- **Integration role:** Prevents accidental symbol leaks and stabilizes public ABI boundary.
- **Risks:** New public APIs must match export pattern or they remain hidden.
- **Study notes:** Cross-check with installed headers and intended public entry points.

### `sources/multimedia/ffmpeg/libswscale/log2_tab.c`
- **Purpose:** Re-exports/instantiates shared `libavutil` log2 table source in this library build.
- **Important symbols/config:** Single include of `libavutil/log2_tab.c`.
- **Dependencies:** `libavutil` internal table implementation.
- **Integration role:** Ensures required lookup table symbols are linked into libswscale where needed.
- **Risks:** Include-based TU sharing can confuse symbol ownership if build rules change.
- **Study notes:** Verify no duplicate-definition issues across library linkage modes.

### `sources/multimedia/ffmpeg/libswscale/lut3d.c`
- **Purpose:** 3D LUT color-mapping engine (2024+) with optional dynamic tone mapping pipeline.
- **Important symbols/config:** `ff_sws_lut3d_generate/update/apply`, tetrahedral interpolation (`tetrahedral`, `barycentric`) for input LUT, trilinear interpolation for output LUT, per-frame tone map (`apply_tone_map`).
- **Dependencies:** `cms.h`, `csputils.h`, `SwsColorMap` generation helpers (`ff_sws_color_map_generate_*`, `ff_sws_tone_map_generate`), `libavutil` memory/assert.
- **Integration role:** Color-management stage for supported formats; currently hard-gated to `AV_PIX_FMT_RGBA64`.
- **Risks:** Format support intentionally narrow; interpolation precision/rounding and LUT-size constants affect color fidelity/perf; dynamic mode depends on metadata quality (`frame_peak/frame_avg`).
- **Study notes:** Follow static vs dynamic flow in `ff_sws_lut3d_generate`; confirm call sites update metadata each frame before `apply`.

### `sources/multimedia/ffmpeg/libswscale/lut3d.h`
- **Purpose:** Public/internal contract for LUT3D state and API.
- **Important symbols/config:** LUT size constants (`INPUT_LUT_BITS`, `TONE_LUT_BITS`, `OUTPUT_LUT_BITS_*`), `SwsLut3D` layout (`input`, `output`, `tone_map`, `dynamic`), API prototypes.
- **Dependencies:** `cms.h`, `csputils.h`, `format.h`, pixel format headers.
- **Integration role:** Defines memory footprint and update semantics consumed by `lut3d.c` and callers.
- **Risks:** Large static arrays in struct; changing bit constants changes memory/perf/quality tradeoff and ABI/layout assumptions.
- **Study notes:** Keep constants aligned with interpolation code shifts in `lut3d.c`.

### `sources/multimedia/ffmpeg/libswscale/ops.c`
- **Purpose:** Core operation-graph utilities: backend list, op metadata propagation, list management, diagnostics, and enumeration helpers.
- **Important symbols/config:** `ff_sws_op_backends[]`, `ff_sws_apply_op_q`, `ff_sws_op_list_update_comps` (forward value-range + backward dependency analysis), list alloc/dup/insert/remove, op/ops printers, enumeration APIs (`ff_sws_enum_op_lists`, `ff_sws_enum_ops`).
- **Dependencies:** `ops.h`, `ops_internal.h`, `format.h`, `libavutil` rational/bprint/refstruct/cpu helpers.
- **Integration role:** Central planner/analysis layer before backend compilation; drives optimization correctness and debug visibility.
- **Risks:** Component flag/range inference is complex and correctness-critical; mistakes can miscompile optimized pipelines or hide needed components.
- **Study notes:** Study `ff_sws_op_list_update_comps()` carefully; it is the semantic backbone for optimization/compile decisions.

### `sources/multimedia/ffmpeg/libswscale/ops.h`
- **Purpose:** Main operation IR definition for new swscale execution model.
- **Important symbols/config:** `SwsPixelType`, `SwsOpType`, `SwsOp` union payloads (`read/write`, `pack`, `swizzle`, `linear`, `dither`, etc.), component flags/masks, `SwsOpList` metadata and APIs.
- **Dependencies:** `graph.h`, `filters.h`, `libavutil` bprint/rational/assert.
- **Integration role:** Shared interface across optimizer, compiler backends, and dispatcher.
- **Risks:** IR changes ripple through all backends and assembly contracts; semantic mismatch between ops and metadata flags can cause subtle bugs.
- **Study notes:** Treat this as the schema; read together with `ops_internal.h`, `ops_chain.h`, and `ops_dispatch.h`.

### `sources/multimedia/ffmpeg/libswscale/ops_backend.c`
- **Purpose:** Reference C backend (`backend_c`) that compiles op lists into chained table-driven kernels.
- **Important symbols/config:** FP contraction disabled pragmas for bit-exact reference behavior; `SWS_BLOCK_SIZE` (default 32); template instantiation (`ops_tmpl_int.c`, `ops_tmpl_float.c`); `compile()` building `SwsOpChain`.
- **Dependencies:** `ops_backend.h`, op tables generated by templates, `ff_sws_op_compile_tables`.
- **Integration role:** Baseline software fallback and correctness reference versus SIMD/GPU backends.
- **Risks:** Block-size/perf tradeoff; reliance on template tables for coverage; strict FP settings may differ across compilers.
- **Study notes:** Good baseline to understand backend contract before reading arch-specific implementations.

### `sources/multimedia/ffmpeg/libswscale/ops_backend.h`
- **Purpose:** Macro framework and helper types for implementing C-style op kernels/backends.
- **Important symbols/config:** `SwsOpIter`, call/continuation macros (`DECL_FUNC`, `CALL`, `CONTINUE`), table-entry setup helpers (`DECL_ENTRY`, `DECL_SETUP`), pattern wrappers.
- **Dependencies:** `ops_chain.h`, `libavutil` attrs/mem.
- **Integration role:** Reduces boilerplate and enforces consistent signatures/layout for template-generated kernels.
- **Risks:** Macro indirection can hide control flow/data movement bugs; misuse can produce hard-to-debug ABI mismatches.
- **Study notes:** Expand one generated function mentally (or preprocessor output) to learn actual runtime control flow.

### `sources/multimedia/ffmpeg/libswscale/ops_chain.c`
- **Purpose:** Compiles abstract `SwsOp` nodes into concrete implementation chain entries via op-table matching/scoring.
- **Important symbols/config:** `op_match` scoring logic, `ff_sws_op_compile_tables`, chain append/free, setup helpers (`ff_sws_setup_shift/scale/clamp/clear`).
- **Dependencies:** `ops_chain.h`, `ops.h` semantics, CPU flags (`av_get_cpu_flags`).
- **Integration role:** Dispatch-time resolver selecting best kernel variant per op and binding per-op private constants.
- **Risks:** Matching heuristics and flexible entries can choose suboptimal or incorrect kernels if metadata/op definitions drift.
- **Study notes:** Validate assumptions in `op_match` whenever adding new op variants or backend entries.

### `sources/multimedia/ffmpeg/libswscale/ops_chain.h`
- **Purpose:** Defines compiled chain ABI and op-table descriptor system.
- **Important symbols/config:** `SwsOpPriv` (16-byte payload), `SwsOpImpl` fixed layout (assembly-sensitive), `SwsOpChain` capacity (`SWS_MAX_OPS=16`), `SwsOpEntry` matching metadata and setup hooks.
- **Dependencies:** `ops_internal.h`, `libavutil` cpu/mem/refstruct.
- **Integration role:** Shared compile-time/runtime contract between table-based compilers and execution functions (including asm backends).
- **Risks:** Layout changes break assembly; chain length cap can reject unusually long pipelines; ownership/free hooks must stay correct.
- **Study notes:** Keep static assertions and comments in sync with any asm-side definitions.

### `sources/multimedia/ffmpeg/libswscale/ops_dispatch.c`
- **Purpose:** Turns compiled ops into executable graph passes, handles backend selection, slice execution, tail safety, and fallback pass-splitting.
- **Important symbols/config:** `SwsOpPass` runtime state, `ff_sws_ops_compile`, `ff_sws_compile_pass`, tail copy logic for unpadded/negative-stride buffers, filter offset handling (`in_bump_y`, `in_offset_x`), `SWS_OP_FLAG_OPTIMIZE`.
- **Dependencies:** `ops_dispatch.h`, graph/pass infrastructure, frame descriptors, refstruct/memory utilities.
- **Integration role:** Runtime bridge from IR/backend compilation to actual per-slice frame processing.
- **Risks:** Tail/overread/overwrite logic is complex and safety-critical; horizontal/vertical filter offset math must match kernel expectations exactly.
- **Study notes:** Read `op_pass_setup` + `op_pass_run` together; they encode most memory-safety behavior.

### `sources/multimedia/ffmpeg/libswscale/ops_dispatch.h`
- **Purpose:** Dispatch ABI types and compile/attach API.
- **Important symbols/config:** `SwsOpExec` (assembly-sensitive layout), `SwsCompiledOp`, `SwsOpBackend` interface, `ff_sws_compile_pass`.
- **Dependencies:** `graph.h`, `AVFrame`/pixfmt types.
- **Integration role:** Defines how compiled backends are executed and integrated into graph passes.
- **Risks:** Struct layout drift can break non-C backends; incorrect block/overread metadata from backend can violate safety assumptions.
- **Study notes:** Keep `static_assert(sizeof(SwsOpExec)...)` constraints aligned with low-level implementations.

### `sources/multimedia/ffmpeg/libswscale/ops_internal.h`
- **Purpose:** Internal helpers/prototypes shared by ops implementation units.
- **Important symbols/config:** `ff_sws_pixel_expand`, `ff_sws_pack_op_decode`, declarations for shuffle solving and subpass extraction.
- **Dependencies:** `ops.h`, `ops_dispatch.h`, `libavutil/mem_internal.h`.
- **Integration role:** Utility layer supporting optimizer/compilers and backend lowering.
- **Risks:** Bit arithmetic helpers (`pack_decode`, expand factors) are easy to misuse for nonstandard patterns.
- **Study notes:** Check callers of `ff_sws_solve_shuffle` and `ff_sws_op_list_subpass` to understand optimization boundaries.

### `sources/multimedia/ffmpeg/libswscale/ops_memcpy.c`
- **Purpose:** Ultra-fast trivial backend (`backend_murder` named `"memcpy"`) for pure copy/swizzle/constant-clear cases.
- **Important symbols/config:** `MemcpyPriv` (`index[]`, `clear_value[]`), `SWS_MAX_PADDING` heuristic, strict compile-time acceptance of only simple op subsets.
- **Dependencies:** `ops_internal.h`, `libavutil` mem/assert.
- **Integration role:** First backend candidate in `ff_sws_op_backends[]`; bypasses generic kernel chain when transform is equivalent to memcpy/memset.
- **Risks:** Very constrained matcher; any unsupported nuance falls back to other backends; stride/padding heuristics must avoid excess cache/memory penalties.
- **Study notes:** Useful reference for recognizing when full op compilation is unnecessary.


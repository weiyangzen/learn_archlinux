# Research: sources/multimedia/ffmpeg/libswscale/aarch64/swscale_unscaled_neon.S

Source group: `group-023616-b2d8b4f0fbfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libswscale/aarch64/output.S`
- **Purpose:** NEON output kernels for vertical-filtered YUV plane generation and chroma interleave output (`yuv2planeX`, `yuv2plane1`, `yuv2nv12cX`).
- **Key symbols/config:**
  - `ff_yuv2planeX_10_neon`: generic 9/10/12/14-bit output path with `output_bits`, endian swap (`rev16`), and vector/scalar tails.
  - `ff_yuv2planeX_8_neon`: dithered 8-bit path with specializations for `filterSize` 8/4/2 plus even/odd generic loops.
  - `ff_yuv2plane1_8_neon`: single-plane 8-bit conversion from 16-bit intermediate with dither.
  - `ff_yuv2nv12cX_neon_asm`: filtered U/V generation plus interleaved UV/VU output based on `isSwapped`.
- **Dependencies:** `libavutil/aarch64/asm.S`; wired from `swscale.c`.
- **Integration role:** hot-path emit stage after horizontal/vertical filtering in swscale pipeline.
- **Risks:** correctness depends on wrapper guarantees (width/filter assumptions, dither offset usage, endian flag); high complexity in multi-size/tail paths.
- **Study notes:** fixed-point chain is consistent: accumulate + dither, shift/narrow/saturate, clamp, optional byte-swap, store.

### `sources/multimedia/ffmpeg/libswscale/aarch64/range_convert_neon.S`
- **Purpose:** luminance/chroma range conversion between JPEG/full and limited ranges for 8-bit and 16-bit workflows.
- **Key symbols/config:** macro-generated functions:
  - `ff_lumRange{To,From}Jpeg{8,16}_neon`
  - `ff_chrRange{To,From}Jpeg{8,16}_neon`
  - `To` variants clamp upper bound; 16-bit path uses wider accumulators.
- **Dependencies:** `asm.S`; selected by `ff_sws_init_range_convert_aarch64`.
- **Integration role:** assigned to `c->lumConvertRange` / `c->chrConvertRange`.
- **Risks:** ABI/argument width details differ between 8/16 code paths; macro expansion hides subtle differences.
- **Study notes:** good example of reducing duplication with assembly macros while keeping distinct saturation semantics.

### `sources/multimedia/ffmpeg/libswscale/aarch64/rasm.c`
- **Purpose:** runtime assembler IR builder/context management for AArch64 code emission.
- **Key symbols/config:** `RasmContext`, `add_node`, `rasm_add_*`, `rasm_func_begin`, label/comment annotation APIs, `a64op_vec_views`.
- **Dependencies:** `rasm.h`, `libavutil` memory/error/dynarray helpers.
- **Integration role:** foundational C-side builder used by dynamic assembly generation (printed later by backend).
- **Risks:** stateful cursor (`current_node`) manipulation is easy to misuse; error-latching model means later calls become no-ops after first failure.
- **Study notes:** ownership/lifetime handling is explicit and mostly robust; local labels and inline comments are first-class IR metadata.

### `sources/multimedia/ffmpeg/libswscale/aarch64/rasm.h`
- **Purpose:** public API/types for runtime assembler IR plus AArch64 operand/instruction helpers.
- **Key symbols/config:** packed `RasmOp`, node/entry enums, context struct, operand constructors (`IMM`, labels, GPR/VEC/BASE/COND), instruction helper macros (`i_add`, `i_ld1`, branch helpers, etc.).
- **Dependencies:** `libavutil/attributes.h`, `avassert.h`.
- **Integration role:** shared contract between IR construction and print backend.
- **Risks:** packed operand encoding is compact but brittle; label IDs stored in `u16`; helper macros rely heavily on caller correctness.
- **Study notes:** `AArch64VecViews` improves readability by emulating assembler register view syntax in C-generated IR.

### `sources/multimedia/ffmpeg/libswscale/aarch64/rasm_print.c`
- **Purpose:** static backend that emits GNU AArch64 assembly text from `RasmContext`.
- **Key symbols/config:** formatting columns (`INSTR_INDENT`, `COMMENT_COL`), operand printers, local-label forward/backward mapping, instruction name table.
- **Dependencies:** `rasm.h`, `libavutil/mem.h`, stdio.
- **Integration role:** final serialization stage for runtime-generated IR.
- **Risks:** adding new instruction/operand types requires synchronized table/printer updates; asserts hard-fail on unsupported cases.
- **Study notes:** local-label sign-flip strategy (`Nf`/`Nb`) is clean and mirrors hand-written assembly style.

### `sources/multimedia/ffmpeg/libswscale/aarch64/rgb2rgb.c`
- **Purpose:** AArch64 NEON dispatch glue for rgb2rgb and packed/interleaved YUV helpers.
- **Key symbols/config:** `rgb24toyv12` wrapper (16-pixel aligned NEON + C tail), `rgb2rgb_init_aarch64` function-pointer assignment.
- **Dependencies:** CPU feature detection (`have_neon`), global swscale/rgb2rgb function pointers, NEON assembly symbols.
- **Integration role:** runtime selection of accelerated converters.
- **Risks:** performance/correctness for unaligned tails depends on C fallback path staying in sync with NEON core behavior.
- **Study notes:** clean split: vectorized bulk work delegated to asm, scalar/odd remainder handled in C.

### `sources/multimedia/ffmpeg/libswscale/aarch64/rgb2rgb_neon.S`
- **Purpose:** NEON implementations for RGB/BGR shuffles, RGB24↔BGR24/32, RGB24→YV12, byte interleave/deinterleave, and UYVY/YUYV planar extraction.
- **Key symbols/config:** shuffle tables (`shuf_*`), optimized TBL masks (`rgb32tobgr24_tbl`, `rgb24tobgr32_tbl`), macros (`rgbconv16`, `interleaved_yuv_to_planar`, fast/slow/tail helpers).
- **Dependencies:** `asm.S`; function pointers assigned in `rgb2rgb.c`.
- **Integration role:** high-throughput format-conversion primitives used by swscale/rgb2rgb.
- **Risks:** many macro-specialized paths increase maintenance risk; some kernels rely on wrapper-imposed alignment/shape constraints.
- **Study notes:** explicit micro-architecture scheduling comments (A55) make optimization intent clear and auditable.

### `sources/multimedia/ffmpeg/libswscale/aarch64/swscale.c`
- **Purpose:** AArch64 NEON initialization/selection for scaled swscale pipeline components.
- **Key symbols/config:** offset `static_assert`s vs `asm-offsets.h`; wrapper families for `hscale16to{15,19}`; `yuv2NBPS` wrappers for 9/10/12/14-bit plane output; init entry points:
  - `ff_sws_init_range_convert_aarch64`
  - `ff_sws_init_xyzdsp_aarch64`
  - `ff_sws_init_swscale_aarch64`
- **Dependencies:** `SwsInternal`, pixfmt descriptors/helpers, many external asm symbols.
- **Integration role:** central NEON wiring of horizontal scale, vertical scale, yuv2plane, yuv2nv12, RGB->YUV inputs, XYZ conversion.
- **Risks:** function-pointer assignment matrix is broad; unsupported filter-size cases can leave defaults; behavior depends on precise format predicates.
- **Study notes:** good map for “which asm kernel is used when” across bit depth, format, and CPU flags.

### `sources/multimedia/ffmpeg/libswscale/aarch64/swscale_unscaled.c`
- **Purpose:** unscaled conversion wrapper generation and NEON selection for YUV/NVx/YUVA -> RGB/GBRP/RGB16 paths.
- **Key symbols/config:** macro-generated wrappers (`DECLARE_FF_*`), selection gates (`SET_FF_NVX_TO_RGBX_FUNC`), `nv24_to_yuv420p_neon_wrapper`, `ff_yuv2rgb_init_aarch64`.
- **Dependencies:** `SwsInternal`, YUV->RGB coefficient fields, NEON asm entry points.
- **Integration role:** plugs fast unscaled converters into `convert_unscaled`/`ff_yuv2rgb_init_aarch64`.
- **Risks:** strict constraints (even height, width multiple of 16, no accurate rounding) must hold or fallback occurs; format-routing macros are dense and easy to misread.
- **Study notes:** wrappers encapsulate argument marshaling and table setup, keeping assembly signatures stable.

### `sources/multimedia/ffmpeg/libswscale/aarch64/swscale_unscaled_neon.S`
- **Purpose:** NEON chroma downsample for NV24/NV42 -> YUV420P (`ff_nv24_to_yuv420p_chroma_neon`).
- **Key symbols/config:** two-line processing, `uaddlp`/`uadalp` pairwise accumulation, `/4` via shift, row padding updates.
- **Dependencies:** called from `nv24_to_yuv420p_neon_wrapper`.
- **Integration role:** specialized helper used in otherwise C-driven wrapper flow.
- **Risks:** assumes 2-line iteration semantics and correct caller constraints.
- **Study notes:** compact and focused kernel; easy to reason about mathematically (2x2 chroma average).

### `sources/multimedia/ffmpeg/libswscale/aarch64/xyz2rgb_neon.S`
- **Purpose:** NEON XYZ12 -> RGB48LE conversion with gamma LUT in/out and 3x3 matrix transform.
- **Key symbols/config:** `ff_xyz12Torgb48le_neon_asm`, `SCX_*` offsets, dual-line vectorized loops + residual handling, matrix sign handling (`abs` + add/sub paths).
- **Dependencies:** `asm-offsets.h`, `SwsColorXform` layout guarantees, selected from `swscale.c`.
- **Integration role:** accelerated color-space transform path for XYZ input.
- **Risks:** very high complexity (bitfield extraction, LUT indexing, packed stores, many tails); sensitive to struct-layout and endianness assumptions.
- **Study notes:** contains both bulk (2x4 pixels) and odd-width/odd-height scalarized vector tails; worth tracing with test vectors.

### `sources/multimedia/ffmpeg/libswscale/aarch64/yuv2rgb_neon.S`
- **Purpose:** macro-generated NEON YUV/NVx/YUVA -> ARGB/RGBA/ABGR/BGRA/GBRP/RGB24/BGR24/RGB565/BGR565/RGB555/BGR555 converters.
- **Key symbols/config:** ABI-aware arg loaders (`__APPLE__` handling), chroma loaders per input layout, row increment macros, shared `compute_rgb`, 16bpp pack helper `pack_rgb16`, conditional d8/d9 save/restore for AAPCS.
- **Dependencies:** `asm.S`; wrappers and selection in `swscale_unscaled.c`.
- **Integration role:** principal unscaled YUV->RGB SIMD backend.
- **Risks:** no scalar tail inside kernels (expects width chunking constraints from caller); macro matrix is large and can hide format-specific bugs.
- **Study notes:** strong reuse pattern: one computational core, many format-specific store packings.


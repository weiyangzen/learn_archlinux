# Research: sources/gaming/wine/libs/jpeg/jfdctint.c

Source group: `group-020142-d8711afd7000`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/jpeg/jfdctint.c`

- **Purpose:** Integer forward DCT implementation set for JPEG encoding, with a baseline accurate 8x8 path (`jpeg_fdct_islow`) plus many scaled-size forward DCT variants (`1x1` through `16x16`, and mixed `2NxN`/`Nx2N`) to support direct down/up-scaling and subsampling-aligned transforms.
- **Important symbols/configuration:** `DCT_ISLOW_SUPPORTED`, `DCT_SCALING_SUPPORTED`, `DCTSIZE == 8` hard requirement; precision macros `CONST_BITS`, `PASS1_BITS`, `PASS2_BITS`; fixed constants `FIX_*`; arithmetic helpers `MULTIPLY`, `PASS1_OUTPUT`, `PASS2_OUTPUT`, `PASS1_DECR`, `PASS1_OUTDEC`; extensive `DESCALE/RIGHT_SHIFT` rounding points.
- **Dependencies:** `jinclude.h`, `jpeglib.h`, `jdct.h`; IJG core types/macros (`DCTELEM`, `JSAMPARRAY`, `GETJSAMPLE`, `CENTERJSAMPLE`, `MEMZERO`, `DCTSIZE2`, shift helper macros).
- **Integration role:** Encoder-side DCT backend selected by JPEG DCT manager for component/block geometry; outputs stay scaled (not fully normalized), with final scale compensation expected during quantization (noted in comments as handled in manager path).
- **Risks:** Very high numeric complexity and duplication across many kernels; scaling/rounding correctness is fragile; overflow constraints depend on compile-time sample precision assumptions; portability depends on signed-shift/descale macro behavior; hard to safely modify without regression tests across all block-size variants.
- **Study notes:** Read in layers: first `jpeg_fdct_islow` 8x8 LL&M flow, then small-size kernels (`4x4`, `2x2`, `1x1`), then large/mixed kernels using workspace for partial N-point transforms (>8) that keep only low 8 frequency outputs.

## `sources/gaming/wine/libs/jpeg/jidctflt.c`

- **Purpose:** Floating-point inverse DCT + dequantization (`jpeg_idct_float`) using AA&N factorization for high numerical fidelity.
- **Important symbols/configuration:** `DCT_FLOAT_SUPPORTED`; `DEQUANTIZE(coef, quantval)`; `FAST_FLOAT` workspace; AA&N constants (`1.414213562`, `1.847759065`, `1.082392200`, `2.613125930`); `RANGE_CENTER`, `RANGE_MASK`, `IDCT_range_limit`.
- **Dependencies:** JPEG decompressor structures (`j_decompress_ptr`, `jpeg_component_info`, `compptr->dct_table` as `FLOAT_MULT_TYPE*`), coefficient block input, output sample buffers.
- **Integration role:** Decoder IDCT implementation option chosen by decompression pipeline when float DCT path is enabled; performs both dequantization and 2-pass IDCT before clamped sample output.
- **Risks:** Output can vary slightly across platforms due FP rounding behavior; performance is hardware-FPU dependent; only column-level zero-AC shortcut is used (row shortcut intentionally skipped for cost reasons).
- **Study notes:** Compare directly with `jidctfst.c`: same AA&N structure but this file keeps multiplications in float until final clamp, improving accuracy versus fixed-point compromises.

## `sources/gaming/wine/libs/jpeg/jidctfst.c`

- **Purpose:** Fast integer inverse DCT + dequantization (`jpeg_idct_ifast`) prioritizing speed over precision, also AA&N-based.
- **Important symbols/configuration:** `DCT_IFAST_SUPPORTED`; reduced `CONST_BITS=8`; `PASS1_BITS`/`PASS2_BITS` depend on `JPEG_DATA_PRECISION` and `BITS_IN_JSAMPLE`; precomputed `FIX_*`; optional `USE_ACCURATE_ROUNDING` behavior (otherwise `DESCALE` becomes truncating shift); `DEQUANTIZE` path differs for low vs higher precision; `FINAL_OUTPUT` macro handles final shift/clamp.
- **Dependencies:** Same decoder-side core deps as float path plus integer shift helpers (`SHIFT_TEMPS`, `ISHIFT_TEMPS`), `IFAST_MULT_TYPE` quant table scaling from DCT manager setup.
- **Integration role:** Alternative decoder IDCT backend for throughput-sensitive builds; includes column zero-AC fast path and optional row zero test (`NO_ZERO_ROW_TEST` can disable).
- **Risks:** Documented quality loss, especially at high-quality JPEG settings (small quant entries amplify fixed-point quantization/scaling error); compile-time rounding/perf flags materially change output; precision behavior depends strongly on build configuration.
- **Study notes:** Best read after `jidctflt.c`: identical AA&N flow, but immediate-descaling strategy and low-precision constants explain where speed gains and fidelity losses come from.


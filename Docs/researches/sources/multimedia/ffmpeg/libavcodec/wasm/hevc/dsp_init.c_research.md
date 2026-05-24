# Research: sources/multimedia/ffmpeg/libavcodec/wasm/hevc/dsp_init.c

Source group: `group-023474-7e8748555df8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/wasm/hevc/Makefile`
- **Purpose**: Wires WebAssembly HEVC decoder DSP objects into FFmpeg’s build.
- **Important config/symbols**:
  - `OBJS-$(CONFIG_HEVC_DECODER) += wasm/hevc/dsp_init.o`
  - `SIMD128-OBJS-$(CONFIG_HEVC_DECODER) += wasm/hevc/idct.o wasm/hevc/sao.o`
- **Dependencies**: FFmpeg’s per-feature/per-CPU object selection (`CONFIG_HEVC_DECODER`, `SIMD128` build bucket).
- **Integration role**: Ensures scalar init code is always present for HEVC decoder, while SIMD implementations are only linked for SIMD128-capable wasm builds.
- **Risks**: Misconfigured `SIMD128` build flags can silently drop optimized objects; runtime may fall back to generic C paths.
- **Study notes**: This file is the compile-time gate; runtime gate is in `dsp_init.c`.

### `sources/multimedia/ffmpeg/libavcodec/wasm/hevc/dsp_init.c`
- **Purpose**: Runtime registration of wasm SIMD HEVC DSP function pointers into `HEVCDSPContext`.
- **Important symbols/configuration**:
  - Entry: `ff_hevc_dsp_init_wasm(HEVCDSPContext *c, int bit_depth)`.
  - Runtime check: `av_get_cpu_flags()` + `CPUEXT(..., SIMD128)`.
  - Compile-time check: `#if HAVE_SIMD128`.
  - Registers `idct[0..3]` for 8-bit and 10-bit; SAO band/edge filters only for 8-bit.
- **Dependencies**: `libavutil/cpu_internal.h`, `libavcodec/hevc/dsp.h`, local `idct.h`, `sao.h`.
- **Integration role**: Bridge between FFmpeg generic HEVC DSP table and wasm-specific kernels.
- **Risks**:
  - No SAO SIMD path assigned for 10-bit in this file (likely intentional but coverage gap).
  - Incorrect CPU flag plumbing would skip all wasm optimizations.
- **Study notes**: Read alongside `libavcodec/hevc/dsp.c` call chain to see fallback precedence.

### `sources/multimedia/ffmpeg/libavcodec/wasm/hevc/idct.c`
- **Purpose**: WebAssembly SIMD128 HEVC inverse transform (IDCT-like stage) kernels for 4x4/8x8/16x16/32x32, for 8-bit and 10-bit decode paths.
- **Important symbols/configuration**:
  - Public entrypoints: `ff_hevc_idct_{4,8,16,32}x{4,8,16,32}_{8,10}_simd128`.
  - Shared constants: `transform[]` lookup table.
  - Two-pass scaling shift pattern: first pass `7`, second pass `20 - bit_depth`.
  - Heavy macro layer: `tr_4x4_8`, `tr_8x4`, `load16`, `butterfly*`, `add_member*`.
  - Temporary aligned stacks via `DECLARE_ALIGNED`.
- **Dependencies**: `<wasm_simd128.h>`, `libavutil/mem_internal.h`, local `idct.h`.
- **Integration role**: Supplies high-throughput block transform primitives selected by `dsp_init.c` for HEVC reconstruction.
- **Risks**:
  - Very macro-dense SIMD math is hard to audit; small sign/index mistakes can cause silent visual artifacts.
  - `col_limit` parameter is unused in wrappers; behavior relies on caller compatibility with full-block transform.
  - Uses `char *` pointer arithmetic over coefficient buffers in 16/32 paths; correctness depends on strict layout assumptions.
- **Study notes**:
  - Verify against scalar/reference HEVC transform outputs per block size and bit depth.
  - Focus review on transpose/load-store helpers and pass-2 shift (`20 - bit_depth`) correctness.

### `sources/multimedia/ffmpeg/libavcodec/wasm/hevc/idct.h`
- **Purpose**: Declares wasm SIMD HEVC IDCT entrypoints used for DSP table wiring.
- **Important symbols**: 8 exported functions for `{4,8,16,32}` block sizes × `{8,10}` bit depth.
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Contract between `dsp_init.c` and `idct.c`.
- **Risks**: API includes `col_limit` but implementation currently ignores it; future callers must not assume partial-column optimization.
- **Study notes**: Keep signatures synchronized with HEVC DSP function pointer typedefs in FFmpeg core.

### `sources/multimedia/ffmpeg/libavcodec/wasm/hevc/sao.c`
- **Purpose**: WebAssembly SIMD128 SAO (Sample Adaptive Offset) filters for HEVC: band and edge modes, with 8x8 and 16x16 variants (8-bit only).
- **Important symbols/configuration**:
  - Band filters: `ff_hevc_sao_band_filter_8x8_8_simd128`, `...16x16...`.
  - Edge filters: `ff_hevc_sao_edge_filter_8x8_8_simd128`, `...16x16...`.
  - Direction table: `pos[4][2][2]` for EO modes.
  - Internal stride assumption for edge path: `stride_src = 2 * HEVC_MAX_PB_SIZE + AV_INPUT_BUFFER_PADDING_SIZE`.
  - Uses swizzle-based class lookup and saturating adds for clipped reconstruction.
- **Dependencies**: local `sao.h`, `<wasm_simd128.h>`, `libavcodec/defs.h`.
- **Integration role**: Post-transform in-loop filtering step in HEVC decode pipeline, plugged via `dsp_init.c`.
- **Risks**:
  - 8x8 variants largely ignore `width` (process fixed lanes/rows), so caller must respect expected block dimensions.
  - Edge filter correctness depends on padded source layout matching hardcoded `stride_src` formula.
  - Only 8-bit implementations present here; 10-bit path must fall back elsewhere.
- **Study notes**:
  - Confirm source buffer layout contract from HEVC SAO caller site.
  - Validate EO direction handling with boundary-heavy test vectors.

### `sources/multimedia/ffmpeg/libavcodec/wasm/hevc/sao.h`
- **Purpose**: Declares wasm SIMD SAO filter entrypoints.
- **Important symbols**: 4 exported 8-bit functions (band/edge × 8x8/16x16).
- **Dependencies**: `<stddef.h>`, `<stdint.h>`.
- **Integration role**: Header-level ABI between SAO implementation and DSP init/dispatch logic.
- **Risks**: No 10-bit declarations, reinforcing that higher bit depths rely on non-wasm-SIMD SAO paths.
- **Study notes**: Parameter naming (`_dst`, `_src`) is cosmetic; ensure function pointer signatures match HEVC DSP context fields exactly.


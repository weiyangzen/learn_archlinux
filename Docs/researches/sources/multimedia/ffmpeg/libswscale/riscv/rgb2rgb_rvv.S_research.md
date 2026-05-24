# Research: sources/multimedia/ffmpeg/libswscale/riscv/rgb2rgb_rvv.S

Source group: `group-023621-ea291d214ef4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libswscale/riscv/Makefile`
- **Purpose**: Registers RISC-V-specific `libswscale` objects, split by ISA feature groups.
- **Important symbols/config**:
  - `OBJS`: baseline RISC-V sources (`rgb2rgb.o`, `swscale.o`).
  - `RV-OBJS`: RVB-focused source (`rgb2rgb_rvb.o`).
  - `RVV-OBJS`: RVV vectorized sources (`input_rvv.o`, `range_rvv.o`, `rgb2rgb_rvv.o`).
  - `SHLIBOBJS`: shared CPU helper (`cpu_common.o`).
- **Dependencies**: FFmpeg build system feature buckets (`RV`, `RVV`).
- **Integration role**: Controls which optimized units are compiled and linked based on configured CPU feature sets.
- **Risks**: Mis-bucketing a file can cause unresolved symbols or runtime feature mismatch.
- **Study notes**: This is the compile-time gate; runtime dispatch is done in `rgb2rgb.c` / `swscale.c`.

### `sources/multimedia/ffmpeg/libswscale/riscv/cpu_common.c`
- **Purpose**: Reuses common RISC-V CPU support implementation from `libavutil`.
- **Important symbols/config**: Single include of `libavutil/riscv/cpu_common.c`.
- **Dependencies**: Internal FFmpeg `libavutil` RISC-V CPU logic.
- **Integration role**: Ensures `libswscale` links the same CPU probing/common helpers as other modules.
- **Risks**: Include-based `.c` reuse can be brittle if upstream include assumptions change.
- **Study notes**: No local logic; behavior entirely inherited from included source.

### `sources/multimedia/ffmpeg/libswscale/riscv/input_rvv.S`
- **Purpose**: RVV assembly kernels for RGB/BGR/RGBA-family to Y/UV conversion used by swscale input stage.
- **Important symbols/config**:
  - Entry points: `ff_{rgb24,bgr24,rgba32,bgra32,argb32,abgr32}ToY_rvv`, `...ToUV_rvv`, `...ToUV_half_rvv`.
  - Macro `rgba_input` generates 32-bit packed-format variants with channel-order parameterization.
  - ISA annotations: mostly `zve32x`, some `zba`.
  - Uses coefficient tables via pointer args (`RY/GY/BY`, `RU/GU/BU`, `RV/GV/BV`).
  - Fixed-point math with rounding constants and narrowing shifts (`vnsra.wi`).
- **Dependencies**: `libavutil/riscv/asm.S` macros (`func`, `endfunc`, `lpad`), ABI/call signatures expected by `swscale.c`.
- **Integration role**: Hot-path SIMD conversion feeding planar YUV generation.
- **Risks**:
  - Tight coupling to coefficient layout offsets (hardcoded `lw` offsets).
  - Precision/rounding behavior is fixed-point and must match C reference.
  - Tail/vector-length handling correctness depends on `vsetvli` loops.
- **Study notes**: Good place to verify channel-order correctness and chroma-half subsampling logic (`vlseg6e8` / `vlseg2e32` paths).

### `sources/multimedia/ffmpeg/libswscale/riscv/range_rvv.S`
- **Purpose**: RVV implementations for luma/chroma range conversion between MPEG/TV and JPEG/full-range in 16-bit intermediate space.
- **Important symbols/config**:
  - `ff_range_lum_to_jpeg_16_rvv`, `ff_range_lum_from_jpeg_16_rvv`.
  - `ff_range_chr_to_jpeg_16_rvv`, `ff_range_chr_from_jpeg_16_rvv`.
  - Uses hardcoded fixed-point constants and shifts; `vmin` clamps in `*_to_jpeg` paths.
- **Dependencies**: `libavutil/riscv/asm.S`; function pointers expected in `swscale.c`.
- **Integration role**: Intended accelerator for range-convert stage.
- **Risks**:
  - Currently not active at higher level (disabled init block in `swscale.c`), so potential drift from current base implementation.
  - Magic constants need exact parity with scalar implementation.
- **Study notes**: These kernels exist but are effectively dormant unless init code is re-enabled and kept in sync.

### `sources/multimedia/ffmpeg/libswscale/riscv/rgb2rgb.c`
- **Purpose**: Runtime CPU-dispatch initializer wiring RISC-V optimized rgb2rgb helpers.
- **Important symbols/config**:
  - Declares RVV/RVB assembly functions.
  - `rgb2rgb_init_riscv()` sets global function pointers (`shuffle_bytes_*`, `interleaveBytes`, `deinterleaveBytes`, `uyvytoyuv422`, `yuyvtoyuv422`).
  - Feature checks:
    - RVB 32-bit byte-swap path (`AV_CPU_FLAG_RVB_BASIC`) guarded to RV64.
    - RVV paths require `AV_CPU_FLAG_RVV_I32` and `AV_CPU_FLAG_RVB`.
- **Dependencies**: `config.h`, `libavutil/cpu.h`, `libswscale/rgb2rgb.h`, RISC-V CPU flags.
- **Integration role**: Central runtime selection point between generic and RISC-V optimized routines.
- **Risks**:
  - Multiple feature-flag conjunctions may be conservative; unsupported combos fall back silently.
  - Global pointer assignment order matters for thread-safe init expectations.
- **Study notes**: Confirms that compile-time inclusion alone is insufficient; runtime flags must match.

### `sources/multimedia/ffmpeg/libswscale/riscv/rgb2rgb_rvb.S`
- **Purpose**: RVB scalar bit-manipulation implementation for 32-bit byte order reversal.
- **Important symbols/config**:
  - `ff_shuffle_bytes_3210_rvb` (RV64+ only).
  - Requires `zbb`; reuses `bswap32_rvb` macro from `bswap_rvb.S`.
- **Dependencies**: `libavutil/riscv/asm.S`, `libavutil/riscv/bswap_rvb.S`.
- **Integration role**: Fast path for one shuffle pattern when RVB basic features are available.
- **Risks**: ISA/XLEN constraints; unavailable on RV32.
- **Study notes**: Minimal wrapper file; core operation is macro-provided.

### `sources/multimedia/ffmpeg/libswscale/riscv/rgb2rgb_rvv.S`
- **Purpose**: RVV vector kernels for byte shuffles, interleave/deinterleave, and packed YUYV/UYVY to planar 4:2:2 conversion.
- **Important symbols/config**:
  - Shuffle funcs: `ff_shuffle_bytes_{0321,2103,1230,3012}_rvv`.
  - Plane ops: `ff_interleave_bytes_rvv`, `ff_deinterleave_bytes_rvv`.
  - YUV unpack: `ff_uyvytoyuv422_rvv`, `ff_yuyvtoyuv422_rvv` via macro `yuy2_to_i422p`.
  - Uses `vsetvli` loops and segmented vector loads/stores (`vlseg*`, `vsseg*`).
- **Dependencies**: `libavutil/riscv/asm.S`; dispatch from `rgb2rgb.c`.
- **Integration role**: Provides most RVV-accelerated rgb2rgb and packed-to-planar primitives.
- **Risks**:
  - Width handling assumes byte/word alignment expectations (`a2 >>= 2` in shuffles).
  - YUY2 macro depends on stack-passed arg retrieval (`lw t6, (sp)`), sensitive to ABI/call signature.
- **Study notes**: Verify tail handling and even-VL logic in `yuy2_to_i422p` (`min`/`srli`) for odd or small widths.

### `sources/multimedia/ffmpeg/libswscale/riscv/swscale.c`
- **Purpose**: RISC-V swscale init hooks for range conversion and RGB->YUV input conversion.
- **Important symbols/config**:
  - Declares RVV range and input conversion symbols.
  - `ff_sws_init_range_convert_riscv()` currently fully disabled (`#if 0`) with note about base implementation changes.
  - `RVV_INPUT` macro declares per-format conversion prototypes.
  - `ff_sws_init_swscale_riscv()` maps `SwsInternal` function pointers (`lumToYV12`, `chrToYV12`) by source pixel format and `chrSrcHSubSample`.
  - Runtime feature requirement: `AV_CPU_FLAG_RVV_I32` + `AV_CPU_FLAG_RVB`.
- **Dependencies**: `libavutil/riscv/cpu.h`, `swscale_internal.h`, RVV assembly kernels.
- **Integration role**: Main bridge from swscale context (`SwsInternal`) to RISC-V accelerated converters.
- **Risks**:
  - Disabled range conversion means potential performance gap/inconsistency vs other arches.
  - Format switch only covers listed RGB/BGR families; others rely on generic paths.
- **Study notes**: Highest-value follow-up is reconciling and re-enabling range conversion once base-function parity is restored.


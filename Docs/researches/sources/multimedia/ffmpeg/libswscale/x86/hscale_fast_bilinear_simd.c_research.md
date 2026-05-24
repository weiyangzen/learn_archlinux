# Research: sources/multimedia/ffmpeg/libswscale/x86/hscale_fast_bilinear_simd.c

Source group: `group-023624-f57834febec0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

# Research Notes: group-023624-f57834febec0

## `sources/multimedia/ffmpeg/libswscale/x86/Makefile`
- **Purpose:** Build wiring for x86 `libswscale` objects; separates C objects (`OBJS`) and NASM objects (`X86ASM-OBJS`).
- **Important symbols/config:** `HAVE_MMXEXT_INLINE` gates `hscale_fast_bilinear_simd.o`; `CONFIG_XMM_CLOBBER_TEST` gates `w64xmmtest.o`; `ARCH_X86_64 && CONFIG_UNSTABLE` gates new ops backend files (`ops_int.o`, `ops_float.o`, `ops.o`).
- **Dependencies:** Depends on FFmpeg configure-time feature macros and architecture flags; `.asm` objects correspond to SIMD kernels used by runtime dispatch.
- **Integration role:** Central toggle point determining whether legacy MMXEXT scaler paths and newer 2025 op-chain backend are compiled into x86 swscale.
- **Risks:** Feature mismatch between configured CPU flags and compiled object set can silently remove fast paths; `CONFIG_UNSTABLE` makes ops backend opt-in and easy to miss in builds.
- **Study notes:** When tracing missing symbol/runtime path issues, start by confirming which of these object groups are actually enabled in build logs.

## `sources/multimedia/ffmpeg/libswscale/x86/hscale_fast_bilinear_simd.c`
- **Purpose:** Legacy MMXEXT horizontal fast-bilinear scaler with runtime-generated machine code fragments.
- **Important symbols/config:** `ff_init_hscaler_mmxext` emits per-width code into `filterCode`; `RET` (`0xC3`) terminates generated stubs; fragment A/B selection depends on whether 4 or 5 source pixels are needed for 4 output pixels.
- **Dependencies:** Uses `SwsInternal` fields (`hLumFilterPos`, `hLumFilter`, `lumMmxextFilterCode`, chroma equivalents), x86 register macros from `libavutil/x86/asm.h`, and MMXEXT instructions.
- **Integration role:** Precomputes filter coefficients/positions plus executable micro-kernel; `ff_hyscale_fast_mmxext`/`ff_hcscale_fast_mmxext` invoke generated code repeatedly for luma/chroma.
- **Risks:** Self-modifying/runtime-generated code path is fragile (buffer sizing, executable memory assumptions, ABI/register-save sensitivity); edge-handling depends on careful `shift` logic to avoid overread.
- **Study notes:** Useful historical optimization pattern, but hard to maintain; compare with modern asm-only fixed kernels for audit or replacement work.

## `sources/multimedia/ffmpeg/libswscale/x86/input.asm`
- **Purpose:** SIMD input-side transforms: packed-format deinterleave, RGB/RGBA to Y/U/V plane conversion, and planar RGB depth/endian/float conversion helpers.
- **Important symbols/config:** Coefficient tables (`RY/GY/BY`, `RU/GU/BU`, `RV/GV/BV`), shuffle masks (`shuf_rgb_*`, endian masks), and large macro families (`RGB24_*`, `RGB32_*`, `YUYV_*`, `NVXX_*`, `planar_rgb_*`).
- **Dependencies:** Heavy use of `x86util.asm` macros (`cglobal`, `INIT_XMM/INIT_YMM`, `cpuflag` branching, deinterleave helpers); runtime CPU dispatch chooses SSE2/SSSE3/AVX/AVX2 variants.
- **Integration role:** Front-end ingest layer for swscale pipelines, normalizing many source pixel organizations into working planar/intermediate forms.
- **Risks:** Macro complexity and many ISA-specific branches increase regression risk; tail handling and endian paths are easy to break when editing.
- **Study notes:** Read by feature family, not linearly: RGB24/32 conversion macros, YUYV/NV12 shuffles, then planar high-bit-depth/float conversions.

## `sources/multimedia/ffmpeg/libswscale/x86/ops.c`
- **Purpose:** C-side compiler/registry for the new x86 op-chain backend (`SwsOpBackend backend_x86`), introduced in 2025.
- **Important symbols/config:** Macro-generated `SwsOpEntry`/`SwsOpTable` sets (`ops8*`, `ops16*`, `ops32*`); setup/check hooks (`setup_filter_h`, `setup_filter_4x4_h`, `setup_dither`, `check_filter_fma`, `check_filter_4x4_h`); fast path `solve_shuffle`.
- **Dependencies:** `ops_chain.h` interfaces, `av_get_cpu_flags`, rational math helpers, allocator APIs, and asm symbols declared via `ff_*` function names.
- **Integration role:** Compiles high-level op lists into executable x86 kernel chains with per-op private data, block sizes, overread/overwrite accounting, and selected process trampoline (`ff_sws_process{1..4}_x86`).
- **Risks:** Complex preprocessing of filter weights/transposes is correctness-critical; bitexact constraints selectively disable FMA paths; gather-vs-4x4 heuristic is hardware-sensitive.
- **Study notes:** For behavior debugging, follow `compile()` order: `get_mmsize` -> `solve_shuffle` fast path -> chain compile via tables -> process function selection.

## `sources/multimedia/ffmpeg/libswscale/x86/ops_common.asm`
- **Purpose:** Shared ABI/macro substrate for op-chain asm kernels.
- **Important symbols/config:** `SwsOpExec` and `SwsOpImpl` struct layouts, register contract (`execq`, `implq`, plane pointers, `mx..mw`/`mx2..mw2`), control-flow macros (`LOAD_CONT`, `CONTINUE`, `decl_v2`, `decl_pattern`).
- **Dependencies:** Included by `ops_int.asm` and `ops_float.asm`; must stay layout-compatible with C-side structures used by `ops.c`.
- **Integration role:** Defines the internal calling convention allowing kernels to jump directly kernel-to-kernel without normal function prolog/epilog overhead.
- **Risks:** Any struct/register contract drift between C and asm will cause hard-to-diagnose corruption; this file is effectively ABI for all op kernels.
- **Study notes:** Treat comments here as architectural spec; review this file first before touching op kernels.

## `sources/multimedia/ffmpeg/libswscale/x86/ops_float.asm`
- **Purpose:** AVX2 float-domain kernels for op-chain backend: type conversion, arithmetic, dithering, linear transforms, and filtering.
- **Important symbols/config:** `SWS_FILTER_SCALE`, `bias16/bias32/scale_inv`; kernels like `convert_U8_F32`, `min/max`, `dither{0..8}`, `linear_*`, `filter_v`, `filter_h`, `filter_4x4_h`.
- **Dependencies:** Relies on `ops_common.asm` calling convention and private data prepared by `ops.c` setup hooks (weights, matrices, offsets).
- **Integration role:** Executes high-precision or mixed-precision stages after integer read/unpack; provides both generic and FMA-enabled vertical filter variants.
- **Risks:** Precision/bitexact differences are real (especially FMA and transpose-based 4x4 filter order); gather-heavy kernels may underperform on CPUs with slow gather.
- **Study notes:** Map each kernel family back to corresponding `DECL_*` in `ops.c` to understand when each one is selected.

## `sources/multimedia/ffmpeg/libswscale/x86/ops_int.asm`
- **Purpose:** Integer-domain op-chain implementation plus shared process entrypoints and packed-shuffle fast-path executors.
- **Important symbols/config:** `sws_process{1..4}_x86` block/line loop engine; `packed_shuffleIN_OUT` specializations; read/write planar/packed, bit/nibble IO, pack/unpack, swizzle, clear, and integer conversions/shifts.
- **Dependencies:** `ops_common.asm` register ABI/macros; function tables in `ops.c` reference these exported symbols.
- **Integration role:** Primary data movement and integer manipulation layer around float kernels; also provides standalone fast path for reducible shuffle-only chains.
- **Risks:** Highly macro-generated with V2 variants (`_m1/_m2`); bugs can manifest only in specific ISA+block-size combinations.
- **Study notes:** Distinguish three concerns when reading: process trampoline, shuffle fast path, and per-op kernels.

## `sources/multimedia/ffmpeg/libswscale/x86/output.asm`
- **Purpose:** Output-side vertical scaling and format emission kernels (YUV plane outputs, NV12/NV21 chroma packing, YUV->planar GBR(A) conversions across depths/endian/float).
- **Important symbols/config:** `yuv2planeX_*`, `yuv2plane1_*`, AVX2 `yuv2nv12cX/yuv2nv21cX`, and extensive `yuv2gbrp*` macro expansions; constants for dithering, clipping, shuffle/pack masks.
- **Dependencies:** `x86util.asm` infra, ISA-conditional paths (SSE2/SSE4/AVX/AVX2), and `SwsInternal` coefficient fields for YUV->RGB math.
- **Integration role:** Final emission stage from filtered internal buffers to destination pixel formats and bit depths.
- **Risks:** Multiple depth/endian codepaths with separate rounding/clipping logic can diverge subtly; chroma packing shuffle logic is easy to regress.
- **Study notes:** Separate legacy yuv2plane paths from newer AVX2 NV12 and from yuv2gbrp family when auditing.

## `sources/multimedia/ffmpeg/libswscale/x86/range_convert.asm`
- **Purpose:** SIMD luma/chroma range conversion between limited/full (JPEG) domains for 8-bit and 16-bit intermediate buffers.
- **Important symbols/config:** `LUMCONVERTRANGE` and `CHRCONVERTRANGE` macro families generate `ToJpeg`/`FromJpeg` variants; uses coefficient+offset affine transform with different shift/pack logic by depth.
- **Dependencies:** `x86util.asm`; ISA coverage is SSE2 (8-bit paths), SSE4 (16-bit), AVX2 (both).
- **Integration role:** Post/pre-processing utility in color range handling, likely used around colorspace conversion boundaries.
- **Risks:** Fixed-point scaling constants and shifts are correctness-critical; saturation/clamp behavior differs between 8-bit and 16-bit paths.
- **Study notes:** Verify coefficients/offsets passed by callers when investigating range mismatch artifacts, since kernels are generic affine operators.


# Research: sources/multimedia/ffmpeg/libavutil/mips/generic_macros_msa.h

Source group: `group-023597-fae4f4783efd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavutil/mips/Makefile`
- **Purpose:** Registers MIPS-specific libavutil objects in FFmpeg’s build.
- **Important symbols/config:**
  - `OBJS += mips/float_dsp_mips.o mips/cpu.o`
  - `MSA-OBJS-$(CONFIG_PIXELUTILS) += mips/pixelutils_msa.o`
- **Dependencies:** FFmpeg build-system feature toggles (`CONFIG_PIXELUTILS`, MSA object class handling).
- **Integration role:** Ensures base MIPS CPU/float DSP code is always compiled for this target, and MSA SAD optimization is only built when pixelutils is enabled.
- **Risks:** Mis-set `CONFIG_PIXELUTILS` or MSA build flags can silently drop optimized code paths.
- **Study notes:** This file is the activation gate; runtime dispatch happens later in `cpu.c`/`pixelutils.h`.

## `sources/multimedia/ffmpeg/libavutil/mips/asmdefs.h`
- **Purpose:** Common MIPS inline-asm portability layer (ABI-width pointer ops + register parsing macro).
- **Important symbols/config:**
  - ABI-dependent typedef/opcode strings: `mips_reg`, `PTR_*` (`PTR_ADDIU`, `PTR_L`, `PTR_S`, etc.).
  - `parse_r` assembler macro converts compiler-chosen `$n` register names to numeric indices for manual `.word` encoding.
  - `union mmi_intfloat64` for int/float reinterpretation (clang adaptation).
- **Dependencies:** `_ABI64`, `_MIPS_SIM`, C inline assembly support.
- **Integration role:** Used by MIPS asm-heavy files (`cpu.c`, `float_dsp_mips.c`, `mmiutils.h`) to avoid hardcoding register numbers and pointer-width instruction variants.
- **Risks:** Inline-asm/toolchain compatibility; if assembler macro semantics change, low-level instruction encoding breaks.
- **Study notes:** `parse_r` is key for toolchains lacking mnemonics for newer instructions.

## `sources/multimedia/ffmpeg/libavutil/mips/cpu.c`
- **Purpose:** Runtime CPU feature detection for MIPS and alignment policy selection.
- **Important symbols/config:**
  - Linux/Android path only (`__linux__ || __ANDROID__`).
  - `HWCAP_LOONGSON_CPUCFG` via `ff_getauxval(AT_HWCAP)`.
  - `read_cpucfg()` emits encoded CPUCFG instruction using `parse_r`.
  - Feature bits: `AV_CPU_FLAG_MMI`, `AV_CPU_FLAG_MSA`.
  - Fallback parser of `/proc/cpuinfo` (`cpu model`, `ASEs implemented`).
  - `ff_get_cpu_max_align_mips()` returns 16 for MSA/MMI else 8.
- **Dependencies:** `cpu.h`, `cpu_internal.h`, `config.h`, `asmdefs.h`, `avstring.h`, auxv/procfs on Linux-family systems.
- **Integration role:** Feeds FFmpeg’s runtime dispatch and memory-alignment decisions for MIPS-optimized kernels.
- **Risks:** Kernel/userland reporting differences; `/proc/cpuinfo` string matching is brittle; non-Linux path always returns no SIMD.
- **Study notes:** Detection prioritizes CPUCFG when available, then degrades to textual probing.

## `sources/multimedia/ffmpeg/libavutil/mips/cpu.h`
- **Purpose:** Lightweight MIPS CPU capability helpers.
- **Important symbols/config:** `have_mmi(flags)`, `have_msa(flags)` wrappers over `CPUEXT`.
- **Dependencies:** `libavutil/cpu.h`, `libavutil/cpu_internal.h`.
- **Integration role:** Used by MIPS init code (e.g., pixelutils init) for readable runtime feature checks.
- **Risks:** Minimal; correctness depends on upstream flag population (`ff_get_cpu_flags_mips`).
- **Study notes:** Pure convenience header; no detection logic itself.

## `sources/multimedia/ffmpeg/libavutil/mips/float_dsp_mips.c`
- **Purpose:** MIPS FPU inline-asm accelerations for `AVFloatDSPContext` operations.
- **Important symbols/config:**
  - Gated by `HAVE_INLINE_ASM && HAVE_MIPSFPU && !HAVE_MIPS32R6 && !HAVE_MIPS64R6`.
  - Implements:
    - `vector_fmul_mips`
    - `vector_fmul_scalar_mips`
    - `vector_fmul_window_mips`
    - `butterflies_float_mips`
    - `vector_fmul_reverse_mips`
  - `ff_float_dsp_init_mips()` assigns function pointers into `fdsp`.
- **Dependencies:** `float_dsp.h`, `asmdefs.h`, compile-time MIPS/FPU feature macros.
- **Integration role:** Overrides scalar/reference float DSP kernels on supported MIPS targets.
- **Risks:** Several loops are 4-way unrolled with implicit length-shape assumptions; if callers violate expected multiples, boundary correctness can fail. Inline asm scheduling/constraints are toolchain-sensitive.
- **Study notes:** Good target for regression tests with odd lengths and randomized buffers.

## `sources/multimedia/ffmpeg/libavutil/mips/generic_macros_msa.h`
- **Purpose:** Core macro toolkit for MSA SIMD kernels (load/store, arithmetic, packing, transpose, filtering, clipping, reductions).
- **Important symbols/config:**
  - Base types/macros: `LD_*`, `ST_*`, `ALIGNMENT`, `ALLOC_ALIGNED`.
  - R6 vs pre-R6 unaligned memory handling branches (`HAVE_MIPS32R6 || HAVE_MIPS64R6`).
  - Large families: `ILV*`, `PCK*`, `DOTP*`, `DPADD*`, `SAT*`, `CLIP*`, `TRANSPOSE*`, `AVER*`, `HADD_*`, etc.
- **Dependencies:** `<msa.h>`, `config.h`, MSA-enabled toolchain and vector intrinsics.
- **Integration role:** Shared building blocks used by MIPS MSA C files (e.g., `pixelutils_msa.c`) and likely other MIPS-optimized codec/util paths.
- **Risks:** Macro side effects, argument re-evaluation, and type-casting complexity; portability tied tightly to MSA intrinsics and compiler behavior.
- **Study notes:** Treat as ISA abstraction layer; learn naming conventions (`LD_UB4`, `ILVRL_B2`, `TRANSPOSE8x8_*`) to decode higher-level kernels quickly.

## `sources/multimedia/ffmpeg/libavutil/mips/intreadwrite.h`
- **Purpose:** Optimized unaligned 32-bit read primitive for MIPS64 non-R6.
- **Important symbols/config:**
  - Active only when `ARCH_MIPS64 && HAVE_INLINE_ASM && !HAVE_MIPS64R6`.
  - Overrides `AV_RN32` using `lwl/lwr`.
  - Endianness-sensitive pointer setup via `HAVE_BIGENDIAN`.
- **Dependencies:** `config.h`, inline asm support.
- **Integration role:** Low-level read utility used by generic FFmpeg integer read/write macros on applicable MIPS targets.
- **Risks:** Very architecture-specific; incorrect endianness/packing assumptions would corrupt loads.
- **Study notes:** Classic MIPS unaligned load idiom wrapped in FFmpeg’s abstraction.

## `sources/multimedia/ffmpeg/libavutil/mips/libm_mips.h`
- **Purpose:** Inline asm replacement for `lrintf` on MIPS.
- **Important symbols/config:**
  - `lrintf_mips(float)` uses `cvt.w.s` + `mfc1`.
  - `#undef lrintf` then `#define lrintf(x) lrintf_mips(x)`.
  - `#define HAVE_LRINTF 1`.
- **Dependencies:** FPU instruction availability, `attributes.h`.
- **Integration role:** Forces fast MIPS-specific float-to-int rounding path where this header is included.
- **Risks:** Behavior depends on FPU rounding mode/exceptions; may differ from libm edge-case semantics.
- **Study notes:** Verify conformance around NaN/overflow/rounding-mode-sensitive code paths.

## `sources/multimedia/ffmpeg/libavutil/mips/mmiutils.h`
- **Purpose:** Loongson MMI SIMD inline-asm macro library, including memory-access helpers and data transforms.
- **Important symbols/config:**
  - Split implementations for `HAVE_LOONGSON2` vs `HAVE_LOONGSON3`.
  - Memory/FPR helpers: `MMI_LWX`, `MMI_ULWC1`, `MMI_SQC1`, etc.
  - Register save/restore bundles: `BACKUP_REG`, `RECOVER_REG`.
  - Transform/math helpers: `TRANSPOSE_2W/4H/8B`, `PSRAB_MMI`, `ROUND_POWER_OF_TWO_MMI`.
- **Dependencies:** `config.h`, `mem_internal.h`, `asmdefs.h`, Loongson-specific assembler support.
- **Integration role:** Shared primitives for Loongson-targeted optimized kernels elsewhere in FFmpeg.
- **Risks:** Heavy reliance on `$at` and ABI conditionals; subtle assembler/ABI differences can break correctness or clobber rules.
- **Study notes:** Understand this as stringized asm templates consumed by other `.c` files’ inline asm blocks.

## `sources/multimedia/ffmpeg/libavutil/mips/pixelutils.h`
- **Purpose:** MIPS runtime init hook for pixel SAD function table.
- **Important symbols/config:**
  - Declares `ff_pixelutils_sad16_msa(...)`.
  - `ff_pixelutils_sad_init_mips(...)` sets `sad[3]` when `have_msa(av_get_cpu_flags())`.
- **Dependencies:** local `cpu.h`, `libavutil/pixelutils.h`, CPU flag infrastructure.
- **Integration role:** Dispatch bridge from generic pixelutils to MSA implementation.
- **Risks:** Only installs 16x16 SAD slot (`sad[3]`); other block sizes remain generic unless handled elsewhere.
- **Study notes:** `aligned` parameter is currently unused in this path.

## `sources/multimedia/ffmpeg/libavutil/mips/pixelutils_msa.c`
- **Purpose:** MSA implementation of 16x16 SAD kernel.
- **Important symbols/config:**
  - `ff_pixelutils_sad16_msa(...)` processes 16 rows in 4 loop iterations (4 rows/iter).
  - Uses `LD_UB2`, `SAD_UB2_UH`, and `HADD_UH_U32` from `generic_macros_msa.h`.
- **Dependencies:** `generic_macros_msa.h`, `pixelutils.h`, MSA vector types/intrinsics.
- **Integration role:** Hot-path primitive selected by `ff_pixelutils_sad_init_mips` on MSA-capable CPUs.
- **Risks:** Assumes fixed 16x16 geometry by design; wrong function-table wiring would misapply it to other sizes.
- **Study notes:** Good minimal example of how the giant MSA macro header is used in real kernels.


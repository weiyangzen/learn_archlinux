# Research: sources/multimedia/ffmpeg/libavutil/riscv/pixelutils_rvv.S

Source group: `group-023599-abf2136c85e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/Makefile`
- **Purpose:** Registers RISC-V libavutil objects and RVV-specific objects for build inclusion.
- **Important symbols/config:** `OBJS`, `RVV-OBJS`, `RVV-OBJS-$(CONFIG_PIXELUTILS)`.
- **Dependencies:** FFmpeg configure-generated vars (`CONFIG_PIXELUTILS`, RVV enablement logic in parent make system).
- **Integration role:** Controls which RISC-V init/runtime files get compiled and linked; gates pixelutils RVV assembly by feature config.
- **Risks:** Misconfigured feature flags can silently drop optimized paths; object list drift can leave declared init hooks without implementation.
- **Study notes:** Trace these object names to the corresponding C/ASM initializers to understand dispatch coverage.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/asm.S`
- **Purpose:** Shared assembler macro layer for RISC-V backends (function/const declarations, arch extension toggling, RVV vtype helpers).
- **Important symbols/config:** `NOHWF/NOHWD/HWF/HWD` ABI-gating macros; `func/endfunc`, `const/endconst`, `archadd`; RVV helpers `parse_vtype`, `vtype_ivli`, `vtype_vli`, `vwtypei`, `vntypei`; `RV_V_ELEN`, `VSEW_MAX`.
- **Dependencies:** Toolchain predefines (`__riscv_*` macros), assembler `.option arch`, CSR access (`vlenb`), optional `zicfilp` (`lpad` fallback macro).
- **Integration role:** Included by all `.S` files here; centralizes ISA-extension-local assembly portability and function section boilerplate.
- **Risks:** Macro misuse can produce invalid `vtype`; assumptions on `ELEN`/runtime detection may mismatch unusual embedded RVV implementations.
- **Study notes:** Understand `vtype_*` math first; many kernels rely on dynamic LMUL/SEW selection from these macros.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/bswap.h`
- **Purpose:** RISC-V-specialized byte-swap inline functions using Zbb `rev8` when available at runtime.
- **Important symbols/config:** `av_bswap16` -> builtin; `av_bswap32_rv`, `av_bswap64_rv`; runtime gate `ff_rv_zbb_support()`.
- **Dependencies:** `config.h` (`HAVE_RV`), `cpu.h` runtime Zbb probe, GCC/Clang builtins, `__riscv_xlen`.
- **Integration role:** Overrides generic byte-swap macros for this arch, giving fast path without requiring compile-time `__riscv_zbb`.
- **Risks:** Inline asm arch option must match assembler support; fallback correctness depends on builtins and type-width shifts.
- **Study notes:** Compare with `intmath.h` pattern: same “runtime extension + builtin fallback” strategy.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/bswap_rvb.S`
- **Purpose:** Macro implementing batch 32-bit byte-swap loop optimized for RVB (`rev8`) on xlen>=64.
- **Important symbols/config:** `bswap32_rvb out,in,count` macro; alignment handling, 64-bit chunk processing, tail processing.
- **Dependencies:** Requires `rev8`, load/store ops (`lwu`, `ld`, `sw`), `__riscv_xlen` conditionals.
- **Integration role:** Reusable low-level primitive likely included by concrete symbol-exporting assembly sources elsewhere.
- **Risks:** Pointer/count semantics are subtle (count interpreted in bytes/elements through arithmetic); easy to misuse if caller contract is unclear.
- **Study notes:** Track where macro is instantiated to recover exact API contract.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/cpu.c`
- **Purpose:** Detects RISC-V CPU feature flags for FFmpeg runtime dispatch.
- **Important symbols/config:** `ff_get_cpu_flags_riscv`; probes via `riscv_hwprobe` (preferred) or `AT_HWCAP`; sets `AV_CPU_FLAG_RVI/RVB/RVB_BASIC/RVV_* /RV_ZVBB/RV_MISALIGNED`.
- **Dependencies:** OS headers (`sys/hwprobe.h`, `sys/auxv.h`), syscall fallback for `__riscv_hwprobe`, compile-time ISA macros.
- **Integration role:** Core capability source used by all RISC-V init functions to select optimized implementations.
- **Risks:** Kernel/userspace header feature skew (ifdef maze); heuristic assumption `vlenb>=16` for Zve subset path; partial feature reporting may over/under-enable code.
- **Study notes:** This is the dispatch root; validate flag semantics against `libavutil/cpu.h` definitions.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/cpu.h`
- **Purpose:** RISC-V CPU helper API for runtime extension checks and RVV vector-length querying.
- **Important symbols/config:** `ff_rv_zbb_supported` extern, `ff_rv_zbb_support()`, `ff_get_rv_vlenb()`, `ff_rv_vlen_least(bits)`.
- **Dependencies:** `config.h` (`HAVE_RVV`), inline asm CSR read (`vlenb`), compile-time vector macros.
- **Integration role:** Shared by C and inline-asm-assisted code to gate optional instructions and vector-size-dependent kernels.
- **Risks:** Commented UB caveat: calling RVV CSR helpers without vectors implemented is unsafe; embedded small-vlen assumptions may not hold universally.
- **Study notes:** Key contract: only call RVV helpers after CPU flags indicate RVV support.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/cpu_common.c`
- **Purpose:** Provides runtime storage/probe hook for Zbb support when not compiled with static `__riscv_zbb`.
- **Important symbols/config:** global `ff_rv_zbb_supported`; constructor `probe_zbb()` under `__ELF__`.
- **Dependencies:** `av_get_cpu_flags()`, `AV_CPU_FLAG_RVB_BASIC`.
- **Integration role:** Enables cheap `ff_rv_zbb_support()` checks used by inline fast paths (`bswap.h`, `intmath.h`).
- **Risks:** Constructor ordering assumptions; non-ELF builds skip constructor (value stays 0 unless otherwise initialized).
- **Study notes:** Type mismatch nuance: header declares `bool`, source defines `unsigned char`; ABI-compatible but worth noting for strictness.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/fixed_dsp_init.c`
- **Purpose:** Hooks RVV fixed-point DSP kernels into `AVFixedDSPContext` based on runtime flags.
- **Important symbols/config:** `ff_fixed_dsp_init_riscv`; assigns function pointers for `vector_fmul*`, `scalarproduct_fixed`, `butterflies_fixed`.
- **Dependencies:** `av_get_cpu_flags()`, flags `AV_CPU_FLAG_RVV_I32/I64` and `AV_CPU_FLAG_RVB`, assembly symbols in `fixed_dsp_rvv.S`.
- **Integration role:** Runtime dispatch bridge between generic API and RISC-V vectorized implementations.
- **Risks:** Mixed gating (I32 + RVB baseline, extra I64 for some funcs) can leave partial acceleration; correctness depends on matching signature/ABI with assembly.
- **Study notes:** Map each pointer assignment to corresponding `.S` function to audit coverage and missing fallbacks.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/fixed_dsp_rvv.S`
- **Purpose:** RVV implementations of fixed-point vector DSP primitives.
- **Important symbols/config:** exports `ff_vector_fmul_window_scaled_rvv`, `ff_vector_fmul_window_fixed_rvv`, `ff_vector_fmul_fixed_rvv`, `ff_vector_fmul_reverse_fixed_rvv`, `ff_vector_fmul_add_fixed_rvv`, `ff_scalarproduct_fixed_rvv`, `ff_butterflies_fixed_rvv`; uses `zve32x/zve64x` and `zba`.
- **Dependencies:** `asm.S` macros, RVV integer/widening/narrowing ops, `vxrm` rounding mode.
- **Integration role:** Hot-path math kernels consumed by codec/audio routines via `AVFixedDSPContext`.
- **Risks:** Saturation/rounding behavior is instruction-specific (`vnclip`, `vsmul`, `vxrm=0`); subtle numerical differences vs scalar C are possible.
- **Study notes:** Pay attention to reverse/window kernels using gather (`vrgatherei16`) and lane-width switching; these dominate complexity/perf tradeoffs.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/float_dsp_init.c`
- **Purpose:** Installs RVV float/double DSP kernels into `AVFloatDSPContext`.
- **Important symbols/config:** `ff_float_dsp_init_riscv`; F32 assignments (`vector_fmul`, `fmac_scalar`, `fmul_window`, etc.); F64 assignments (`vector_dmul`, `scalarproduct_double`, etc.).
- **Dependencies:** Runtime flags `AV_CPU_FLAG_RVB`, `AV_CPU_FLAG_RVV_F32/F64`, assembly symbols in `float_dsp_rvv.S`.
- **Integration role:** Runtime dispatch entry for floating-point optimized paths.
- **Risks:** Requires RVB + RVV_F*; if flags are conservative, optimization is skipped; ABI assumptions for scalar argument passing handled in assembly macros.
- **Study notes:** Same structure as fixed init; compare gating differences to understand policy consistency.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/float_dsp_rvv.S`
- **Purpose:** RVV float/double DSP kernels for vector multiply, FMA scalar/vector, windowing, reverse, butterflies, and scalar products.
- **Important symbols/config:** exported `ff_vector_*_rvv` and `ff_scalarproduct_*_rvv`; uses `NOHWF/NOHWD` macros for soft/single/double ABI handling; ISA tags `zve32f`, `zve64d`, `zba`.
- **Dependencies:** `asm.S`, RVV FP ops (`vfmul/vfmacc/vfredusum`), gather for reverse/window patterns.
- **Integration role:** Core numerical acceleration backend attached by `ff_float_dsp_init_riscv`.
- **Risks:** FP reduction order differs from scalar and can change rounding; soft-float ABI shims are easy failure points on 32-bit/xlen variants.
- **Study notes:** The ABI-conditioning macros are critical; verify calling convention paths (`fa0` materialization) per toolchain/ABI mode.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/intmath.h`
- **Purpose:** RISC-V-optimized integer math intrinsics and clipping helpers with optional runtime Zbb acceleration.
- **Important symbols/config:** overrides `av_clip_int8/int16/int32`, `av_clip_intp2`, optional `av_clipf/av_clipd`; bit ops `ff_ctz/ff_clz/ff_log2`, `av_popcount`, `av_parity`.
- **Dependencies:** GCC/Clang builtins, `ff_rv_zbb_support()`, inline asm `ctz/clz/cpop`, compile-time F/D or zfinx/zdinx macros.
- **Integration role:** Replaces generic libavutil helpers on RISC-V, affecting broad call sites across codecs/filters.
- **Risks:** UB constraints of builtins (`ctz/clz` with zero) still apply unless guarded by callers; macro remapping can surprise debugging if symbol names differ.
- **Study notes:** Good example of hybrid dispatch: runtime-accelerated asm only for non-constant inputs, builtin for constants.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/lls_init.c`
- **Purpose:** Initializes RISC-V RVV implementations for least-least-squares (LLS) model update/evaluation.
- **Important symbols/config:** `ff_lls_update_covariance_rvv`, reuse of `ff_scalarproduct_double_rvv`; wrappers `ff_lls_update_rvv`, `ff_lls_evaluate_rvv`; `ff_init_lls_riscv`.
- **Dependencies:** `LLSModel` from `libavutil/lls.h`, CPU flags (`RVB` + `RVV_F64`), `ff_get_rv_vlenb()`.
- **Integration role:** Conditional acceleration for statistical model operations used by components relying on LLS.
- **Risks:** `ff_get_rv_vlenb() > m->indep_count` gate is strict and byte-based; may disable update acceleration unexpectedly for some model sizes.
- **Study notes:** Evaluation always accelerated when flags match; update path additionally constrained by vector-length heuristic.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/lls_rvv.S`
- **Purpose:** RVV kernel to update LLS covariance matrix using vectorized fused multiply-add.
- **Important symbols/config:** `ff_lls_update_covariance_rvv`; uses `vtype_vli`, `vsetvl`, `vslidedown`, `vfmacc`; requires `zve64d, zbb`.
- **Dependencies:** `asm.S` macros and RVV FP64 support.
- **Integration role:** Called by `lls_init.c` wrapper for covariance update hot loop.
- **Risks:** Hardcoded row stride math `(36 + 1) * 8` encodes matrix layout assumptions; any struct/layout change would break correctness.
- **Study notes:** Analyze alongside `LLSModel` covariance dimensions to confirm the `36` constant’s origin.

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/pixelutils.h`
- **Purpose:** Declares RVV SAD kernels and inline initializer for pixelutils dispatch table.
- **Important symbols/config:** `ff_pixelutils_sad16_rvv`, `ff_pixelutils_sad8_rvv`; `ff_pixelutils_init_riscv(sad, aligned)`.
- **Dependencies:** `HAVE_RVV`, `av_get_cpu_flags()`, `ff_rv_vlen_least(128)`, `AV_CPU_FLAG_RVV_I32`.
- **Integration role:** Hooks 8x8 and 16x16 SAD implementations into `sad[]` table entries `[2]` and `[3]`.
- **Risks:** `aligned` parameter currently unused; potential confusion if callers expect alignment-sensitive selection.
- **Study notes:** Dispatch is minimal and conservative (requires 128-bit+ vector length).

## FILE: `sources/multimedia/ffmpeg/libavutil/riscv/pixelutils_rvv.S`
- **Purpose:** RVV SAD implementations for 16x16 and 8x8 blocks.
- **Important symbols/config:** `ff_pixelutils_sad16_rvv`, `ff_pixelutils_sad8_rvv`; shared macro `pix_abs_ret`; uses unsigned widening subtract + `vmax` to compute abs diff and `vwredsum` reduction.
- **Dependencies:** `asm.S`, RVV integer subset (`zve32x`), row stride inputs.
- **Integration role:** Performance kernels for motion/search-like pixel difference metrics via pixelutils SAD table.
- **Risks:** Fixed loop counts (`16`/`8`) and VL setup assume exact block geometry; wrong caller dimensions would miscompute.
- **Study notes:** The abs-diff trick (`max(a-b, b-a)`) avoids signed-abs instructions and is a useful RVV idiom.


# Research: sources/multimedia/ffmpeg/libavutil/aarch64/pixelutils_neon.S

Source group: `group-023594-80fa62e6474e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/Makefile`
- **Purpose:** Build wiring for AArch64 libavutil objects, split by ISA feature sets.
- **Important symbols/config:** `OBJS`, `ARMV8-OBJS`, `NEON-OBJS`, `SVE-OBJS`, `SME-OBJS`, `NEON-OBJS-$(CONFIG_PIXELUTILS)`.
- **Dependencies:** `config`-driven build flags (`CONFIG_PIXELUTILS`, feature groups).
- **Integration role:** Decides which optimized C/ASM units enter final libavutil depending on target CPU/toolchain capability.
- **Risks:** Mis-grouping objects can compile code paths without runtime guards or omit optimized paths.
- **Study notes:** Track which source file lands in which ISA bucket before debugging missing symbols/perf regressions.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/asm.S`
- **Purpose:** Central AArch64 assembly support layer (macros, section helpers, ISA enable/disable directives, security annotations).
- **Important symbols/config:** `function/endfunc`, `const/endconst`, `movrel`, `ENABLE_*`/`DISABLE_*` for CRC/PMULL/EOR3/DOTPROD/I8MM/SVE/SVE2/SME/SME2, BTI/PAC/GCS macros (`AARCH64_VALID_*`, `AARCH64_SIGN_LINK_REGISTER`).
- **Dependencies:** `config.h` feature probes (`HAVE_AS_*`, `CONFIG_PIC`, platform macros), assembler support for `.arch_extension`.
- **Integration role:** Included by all AArch64 ASM files; standardizes ABI behavior, symbol export, relocation, and optional hardening metadata.
- **Risks:** Incorrect PAC/BTI usage can break indirect-call safety or return-flow correctness; wrong section/relocation macro use can break PIC builds.
- **Study notes:** This file defines the “contract” for all downstream ASM implementations; read first when auditing assembly correctness.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/cpu.c`
- **Purpose:** Runtime CPU feature detection for AArch64 across Linux/ELF auxv, Apple sysctl, OpenBSD sysctl, and Windows APIs.
- **Important symbols/config:** `detect_flags()`, `ff_get_cpu_flags_aarch64()`, `ff_get_cpu_max_align_aarch64()`, HWCAP/HWCAP2 bit mappings to `AV_CPU_FLAG_*`.
- **Dependencies:** `libavutil/cpu.h`, `cpu_internal.h`, OS-specific headers (`sys/auxv.h`, `sysctl`, `windows.h`), compile-time `HAVE_*`.
- **Integration role:** Feeds dispatch logic used by init code (CRC/FFT/FloatDSP/pixelutils); combines compile-time macros with runtime probes.
- **Risks:** Platform probe drift (new bits/macros), false positives/negatives in feature mapping, alignment assumptions tied to NEON availability.
- **Study notes:** Validate both compile-time and runtime flag paths when diagnosing unexpected scalar fallback.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/cpu.h`
- **Purpose:** AArch64 CPU capability helper header for libavutil.
- **Important symbols/config:** `have_*` macros (`have_neon`, `have_pmull`, `have_sve2`, `have_sme2`, etc.), optional declarations `ff_aarch64_sve_length`, `ff_aarch64_sme_length`.
- **Dependencies:** `libavutil/cpu.h`, `cpu_internal.h`, compile flags `HAVE_SVE/HAVE_SME`.
- **Integration role:** Uniform predicate layer used by per-module init/dispatch code.
- **Risks:** Macro/flag mismatch can silently mis-dispatch.
- **Study notes:** Keep this header aligned with `AV_CPU_FLAG_*` definitions and `cpu.c` detection logic.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/cpu_sme.S`
- **Purpose:** Exposes SME vector-length query helper.
- **Important symbols/config:** `ENABLE_SME`, exported `ff_aarch64_sme_length`.
- **Dependencies:** `asm.S` function macro; SME instruction availability (`smstart`, `cntb`, `smstop`).
- **Integration role:** Runtime helper for code needing SME vector length.
- **Risks:** Calling on unsupported hardware if dispatch is wrong would trap.
- **Study notes:** Minimal leaf routine; relies on external feature gating.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/cpu_sve.S`
- **Purpose:** Exposes SVE vector-length query helper.
- **Important symbols/config:** `ENABLE_SVE`, exported `ff_aarch64_sve_length` (`cntb`).
- **Dependencies:** `asm.S`, SVE-capable assembler/CPU.
- **Integration role:** Runtime helper for SVE-aware code paths.
- **Risks:** Same dispatch/trap risk as SME helper if called without guard.
- **Study notes:** Straightforward single-instruction query routine.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/crc.S`
- **Purpose:** AArch64 CRC implementations: scalar-ish ARM CRC32 instruction path and high-throughput NEON+PMULL+EOR3 folding paths.
- **Important symbols/config:** `ff_crc32_aarch64`, `ff_crc_neon_pmull`, `ff_crc_le_neon_pmull`; macros `FOLD_SINGLE`, `FOLD_128_TO_64`, `FOLD_64_TO_32`; constants `reverse_shuffle`, `partial_bytes_shuf_tab`.
- **Dependencies:** `asm.S` macros, feature guards `HAVE_ARM_CRC`, `HAVE_PMULL && HAVE_EOR3`, context layout (`CTX_OFFSET` + precomputed constants).
- **Integration role:** Backend compute kernels selected by `crc.h` dispatch/context type.
- **Risks:** Highly sensitive to endianness, context constant layout, tail-byte handling, and stack scratch handling for <16-byte inputs.
- **Study notes:** Verify correctness around labels `5/8/9/13` (partial blocks and very short inputs); benchmark 4x-fold vs 1x-fold crossover.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/crc.h`
- **Purpose:** Dispatch/init glue for AArch64 CRC acceleration plus PMULL constant tables.
- **Important symbols/config:** function decls for ASM kernels; `crc_table_pmull`; `crc_init_aarch64`; `ff_crc_init_aarch64`; `ff_crc_aarch64`; `ff_crc_get_table_aarch64`; enum `CRC_C/PMULL_BE/PMULL_LE`.
- **Dependencies:** CPU flags (`have_pmull`, `have_eor3`, `have_arm_crc`), `crc_internal.h` math helpers (`reverse`, `xnmodp`), AVCRC structures.
- **Integration role:** Creates arch-specific CRC contexts and dispatch token in `ctx[0]`.
- **Risks:** Context format coupling with ASM (`CTX_OFFSET`), `av_unreachable` default path assumes valid setup, mixed licensing in linked implementation files.
- **Study notes:** Keep table/init formulas and ASM fold expectations synchronized; this is the control plane for CRC kernels.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/float_dsp_init.c`
- **Purpose:** Registers NEON Float DSP implementations into `AVFloatDSPContext`.
- **Important symbols/config:** `ff_float_dsp_init_aarch64`; assigns function pointers for multiply/mac/butterflies/scalarproduct/window ops.
- **Dependencies:** `av_get_cpu_flags()`, `have_neon`, external NEON ASM symbols.
- **Integration role:** Runtime dispatch entrypoint used by higher-level audio/transform routines.
- **Risks:** If called with non-NEON CPU, pointers remain default C path (expected); any signature mismatch is fatal.
- **Study notes:** Clean single-point mapping; inspect this first when optimized path isn’t invoked.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/float_dsp_neon.S`
- **Purpose:** NEON implementations of Float DSP primitives.
- **Important symbols/config:** exported kernels `ff_vector_*_neon`, `ff_butterflies_float_neon`, `ff_scalarproduct_float_neon`.
- **Dependencies:** `asm.S` macros; implicit assumptions on `len` granularity in several loops.
- **Integration role:** Hot-path numeric kernels installed by `float_dsp_init.c`.
- **Risks:** Many loops decrement by fixed quanta (`#4/#8/#16`); incorrect caller lengths can cause under/over-processing.
- **Study notes:** Cross-check each kernel’s required `len` multiple against C callers/tests.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/intreadwrite.h`
- **Purpose:** NEON intrinsic helpers for 128-bit copy/zero.
- **Important symbols/config:** `AV_COPY128`, `AV_ZERO128`; enabled under `HAVE_INTRINSICS_NEON`.
- **Dependencies:** `<arm_neon.h>`, `av_always_inline`.
- **Integration role:** Low-level utility used by generic code via architecture override.
- **Risks:** Requires proper alignment assumptions at call sites if performance-critical.
- **Study notes:** Tiny but frequently reused primitive; useful when tracing memcpy-like hot spots.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/neontest.h`
- **Purpose:** Test utility macros to detect clobbering of callee-saved NEON regs `d8-d15`.
- **Important symbols/config:** `storeneonregs`, `testneonclobbers`, `wrap`.
- **Dependencies:** inline asm, `av_log`, `av_bswap64`, linker wrapping (`__wrap_`/`__real_`).
- **Integration role:** QA/debug instrumentation for ABI compliance of optimized routines.
- **Risks:** Test-only macro misuse can alter linkage or abort process on mismatch.
- **Study notes:** Good reference when writing new ASM: preserve `d8-d15` or update prologue/epilogue.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/pixelutils.h`
- **Purpose:** Declares NEON SAD kernels and init routine for pixelutils dispatch table.
- **Important symbols/config:** `ff_pixelutils_sad{8,16,32}_neon`, `ff_pixelutils_sad_init_aarch64`.
- **Dependencies:** CPU flags (`have_neon`), `av_pixelutils_sad_fn`.
- **Integration role:** Populates SAD function array slots `[2..4]` (8/16/32 block widths).
- **Risks:** `aligned` parameter currently unused; potential confusion if callers expect alignment-specific variants.
- **Study notes:** Dispatch is simple and unconditional on NEON presence only.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/pixelutils_neon.S`
- **Purpose:** NEON SAD kernels for 8x8, 16x16, 32x32 blocks.
- **Important symbols/config:** `ff_pixelutils_sad8_neon`, `ff_pixelutils_sad16_neon`, `ff_pixelutils_sad32_neon`; uses `uabal/uabal2` accumulation.
- **Dependencies:** `asm.S`; assumes fixed block heights (8/16/32) via loop counters.
- **Integration role:** Fast metric routines for motion/search utilities through pixelutils dispatch.
- **Risks:** Hardcoded iteration counts; not generic SAD for arbitrary sizes.
- **Study notes:** Accumulate in 16-bit lanes then horizontal sum (`uaddlv`); straightforward SIMD pattern.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/timer.h`
- **Purpose:** AArch64 cycle/time counter reader for benchmarks.
- **Important symbols/config:** `AV_READ_TIME`, `read_time()`, `isb` + `mrs` of `cntvct_el0` (Android/Apple) or `pmccntr_el0` (others).
- **Dependencies:** `HAVE_INLINE_ASM`, privilege/access policy of system registers.
- **Integration role:** Timing backend used by FFmpeg benchmarking macros.
- **Risks:** Counter accessibility differs by OS/kernel; cross-platform comparability can vary due to different counters/resolution.
- **Study notes:** Comments clearly explain tradeoff (accessibility vs resolution).

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/tx_float_init.c`
- **Purpose:** Registers AArch64 NEON float FFT codelets and init callbacks.
- **Important symbols/config:** `TX_DECL_FN(...)`, `neon_init()`, `ff_tx_codelet_list_float_aarch64[]`, flags like `FF_TX_PRESHUFFLE`, `AV_TX_INPLACE`.
- **Dependencies:** `tx_priv.h` codelet framework, CPU feature tag `NEON`, revtab generators (`ff_tx_gen_*`).
- **Integration role:** Capability/shape metadata linking transform planner to specific NEON ASM implementations.
- **Risks:** Wrong codelet metadata (len, flags, init) can cause planner mis-selection or bad permutation assumptions.
- **Study notes:** This is the declarative dispatch table; pair with `tx_float_neon.S` for implementation details.

## FILE: `sources/multimedia/ffmpeg/libavutil/aarch64/tx_float_neon.S`
- **Purpose:** Large NEON assembly implementation of float FFT kernels (2/4/8/16/32 and split-radix up to 131072).
- **Important symbols/config:** macro framework (`FFT4/8/16`, `SR_COMBINE*`, `FFT_SPLIT_RADIX_FN`), constants (`subadd`, `tab_8pt`, `tab_16pt`), exported symbols `ff_tx_fft*_..._neon`, PAC macros in recursive paths.
- **Dependencies:** `asm.S`, lookup tables (`ff_tx_tab_*_float`), codelet planner expectations from `tx_float_init.c`, callee-saved NEON register discipline.
- **Integration role:** Core high-performance float transform engine for libavutil TX on AArch64 NEON.
- **Risks:** Very high complexity; fragile around deinterleave special cases (64-point path), recursion/stack save-restore, table addressing, and permutation variants (`ns` vs normal).
- **Study notes:** Start from small kernels (`fft2/4/8`) then follow split-radix control flow labels (`32`, `64`, `128`, ...). Keep ABI preservation and PAC pairing in focus during modifications.


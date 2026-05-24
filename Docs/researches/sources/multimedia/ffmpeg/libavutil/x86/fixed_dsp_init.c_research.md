# Research: sources/multimedia/ffmpeg/libavutil/x86/fixed_dsp_init.c

Source group: `group-023603-e65efc51cf45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes — group-023603-e65efc51cf45

### `sources/multimedia/ffmpeg/libavutil/x86/Makefile`
- **Purpose:** Build wiring for x86-specific `libavutil` objects (C + external asm).
- **Important symbols/config:** `X86ASM-OBJS`, `X86ASM-OBJS-$(HAVE_AESNI_EXTERNAL)`, `X86ASM-OBJS-$(CONFIG_PIXELUTILS)`, MMX-dependent `EMMS_OBJS`.
- **Dependencies:** Configure-time feature flags (`HAVE_*`, `CONFIG_*`) control inclusion.
- **Integration role:** Central switchboard deciding which optimized units are compiled into libavutil.
- **Risks:** Mis-set feature macros can silently drop optimized paths or produce unresolved symbols.
- **Study notes:** Track object->init function pairing (`*_init.c`) when debugging “optimization not used” issues.

### `sources/multimedia/ffmpeg/libavutil/x86/aes.asm`
- **Purpose:** AES-NI block encrypt/decrypt kernels for 10/12/14 rounds.
- **Important symbols/config:** `AES_CRYPT` macro emits `ff_aes_{en,de}crypt_{10,12,14}_aesni`; optional IV handling (CBC-like xor/update behavior).
- **Dependencies:** `x86util.asm`/`x86inc` calling macros; AESNI ISA.
- **Integration role:** Called via function pointers set in `aes_init.c`.
- **Risks:** Expects key schedule layout at fixed offsets; count handled in 16-byte blocks only; wrong `iv`/round pairing breaks correctness.
- **Study notes:** Read with `a->rounds` dispatch in `aes_init.c`; verify IV update semantics for enc vs dec.

### `sources/multimedia/ffmpeg/libavutil/x86/aes_init.c`
- **Purpose:** Runtime dispatch for AES crypt function pointers on x86.
- **Important symbols/config:** `ff_init_aes_x86`, `EXTERNAL_AESNI(cpu_flags)`, `a->rounds`.
- **Dependencies:** `av_get_cpu_flags()`, `libavutil/aes_internal.h`, asm entrypoints.
- **Integration role:** Binds `AVAES.crypt` to best AESNI routine for encrypt/decrypt.
- **Risks:** Only handles rounds 10/12/14; no fallback assignment here if unsupported.
- **Study notes:** Confirm generic C path initializes `a->crypt` before/after this hook.

### `sources/multimedia/ffmpeg/libavutil/x86/asm.h`
- **Purpose:** C-side x86 asm portability helpers (register names, mangling, constraints).
- **Important symbols/config:** `x86_reg`, `MANGLE`, `LABEL_MANGLE`, `LOCAL_MANGLE`, `XMM_CLOBBERS`, `NAMED_CONSTRAINTS*`.
- **Dependencies:** `config.h` feature macros (`ARCH_X86_*`, `HAVE_INLINE_ASM_DIRECT_SYMBOL_REFS`, `PIC`).
- **Integration role:** Shared header enabling consistent inline asm across compilers/ABIs.
- **Risks:** Constraint/mangling mismatch can produce subtle compile or link failures on specific toolchains.
- **Study notes:** Key file when porting inline asm between GCC/Clang/MSVC-like environments.

### `sources/multimedia/ffmpeg/libavutil/x86/bswap.h`
- **Purpose:** x86-specialized byte-swap intrinsics/inlines.
- **Important symbols/config:** `av_bswap16/32/64` definitions gated by `_MSC_VER`, `HAVE_INLINE_ASM`, `__INTEL_COMPILER`.
- **Dependencies:** Compiler intrinsics headers, `config.h`.
- **Integration role:** Overrides generic swaps where compiler/hardware support is known.
- **Risks:** Partial coverage by compiler branch; behavior depends on macro visibility and architecture.
- **Study notes:** Check which branch compiles in your toolchain before benchmarking byte-order hot paths.

### `sources/multimedia/ffmpeg/libavutil/x86/cpu.c`
- **Purpose:** x86 CPU feature detection and max alignment selection.
- **Important symbols/config:** `ff_get_cpu_flags_x86`, `ff_get_cpu_max_align_x86`, `cpuid/xgetbv` usage, vendor/family/model slow-path flags (`SSE2SLOW`, `AVXSLOW`, `SLOW_GATHER`, etc.).
- **Dependencies:** asm wrappers or inline asm, `libavutil/cpu*.h`.
- **Integration role:** Foundation for all runtime SIMD dispatch decisions across x86 code.
- **Risks:** Vendor/model heuristics can age; incorrect feature gating can crash on unsupported OS state (AVX/XCR0 logic mitigates this).
- **Study notes:** Critical file for “wrong codepath chosen” debugging and platform performance anomalies.

### `sources/multimedia/ffmpeg/libavutil/x86/cpu.h`
- **Purpose:** Macro API for testing x86 CPU flags across external/inline implementations.
- **Important symbols/config:** `X86_*`, `EXTERNAL_*`, `INLINE_*`, `ff_cpu_cpuid/xgetbv/cpuid_test` declarations.
- **Dependencies:** `cpu.h`/`cpu_internal.h` flag framework.
- **Integration role:** Uniform predicate layer consumed by all x86 init/dispatch files.
- **Risks:** Misuse of `FAST/SLOW` variants can pick suboptimal or unsafe paths.
- **Study notes:** Understand `CPUEXT_SUFFIX*` semantics before adding new dispatch checks.

### `sources/multimedia/ffmpeg/libavutil/x86/cpuid.asm`
- **Purpose:** External asm implementations of `cpuid`, `xgetbv`, and 32-bit CPUID availability test.
- **Important symbols/config:** `ff_cpu_cpuid`, `ff_cpu_xgetbv`, `ff_cpu_cpuid_test` (x86_32 only).
- **Dependencies:** `x86util.asm` calling convention macros.
- **Integration role:** Used by `cpu.c` when `HAVE_X86ASM` is enabled.
- **Risks:** ABI/register save correctness is critical; tiny mistakes propagate into all feature detection.
- **Study notes:** Compare against inline-asm fallback to validate parity.

### `sources/multimedia/ffmpeg/libavutil/x86/crc.asm`
- **Purpose:** CLMUL-accelerated CRC kernels (big-endian and little-endian forms).
- **Important symbols/config:** `CRC 0/1` macro emits `ff_crc_clmul` and `ff_crc_le_clmul`; folding macros `FOLD_*`; small-length copy/shift helpers.
- **Dependencies:** CLMUL + SSE4-ish instructions, context constants layout expected by `crc.h`.
- **Integration role:** High-performance backend selected when CLMUL is available.
- **Risks:** Heavy macro logic with many length branches; context constant mismatch yields wrong CRCs.
- **Study notes:** Validate against multiple CRC polynomials and boundary lengths (<16, <64, non-multiple blocks).

### `sources/multimedia/ffmpeg/libavutil/x86/crc.h`
- **Purpose:** x86 CLMUL CRC dispatch, precomputed tables, and runtime context initialization.
- **Important symbols/config:** `crc_table_clmul`, `crc_init_x86`, `ff_crc_get_table_x86`, `ff_crc_init_x86`, `ff_crc_x86`, enum `{CRC_C, CLMUL_BE, CLMUL_LE}`.
- **Dependencies:** `crc_internal.h` math helpers (`xnmodp`, `reverse`), CPU flag checks.
- **Integration role:** Bridges generic CRC API to CLMUL-specific tables/kernels.
- **Risks:** Table/context format coupling with asm is strict; wrong `ctx[0]` tag breaks dispatch.
- **Study notes:** Distinguish fixed table path vs generated context path for custom polynomials.

### `sources/multimedia/ffmpeg/libavutil/x86/emms.asm`
- **Purpose:** Emits `avpriv_emms_asm` to clear MMX/FPU state (`emms`).
- **Important symbols/config:** Single exported symbol `emms_asm`.
- **Dependencies:** x86util macro layer.
- **Integration role:** Optional cleanup helper when MMX state needs explicit reset.
- **Risks:** If omitted where needed, legacy FP/MMX interop bugs can appear.
- **Study notes:** Mostly ABI/state hygiene; tiny but important for older MMX codepaths.

### `sources/multimedia/ffmpeg/libavutil/x86/fixed_dsp.asm`
- **Purpose:** SSE2 fixed-point butterfly transform (`ff_butterflies_fixed_sse2`).
- **Important symbols/config:** Integer vector add/sub loop over `len`.
- **Dependencies:** SSE2, x86util calling macros.
- **Integration role:** Optimized `AVFixedDSPContext.butterflies_fixed`.
- **Risks:** Assumes vector-friendly length/alignment behavior from caller contract.
- **Study notes:** Cross-check signature comment vs C prototype (`int*`, not float).

### `sources/multimedia/ffmpeg/libavutil/x86/fixed_dsp_init.c`
- **Purpose:** Runtime binding of fixed DSP butterfly to SSE2 version.
- **Important symbols/config:** `ff_fixed_dsp_init_x86`, `EXTERNAL_SSE2`.
- **Dependencies:** `av_get_cpu_flags`, `AVFixedDSPContext`.
- **Integration role:** Populates function pointer in fixed DSP context.
- **Risks:** No multi-tier fallback logic here; relies on generic defaults pre-set elsewhere.
- **Study notes:** Simple dispatch file; good template for other context init modules.

### `sources/multimedia/ffmpeg/libavutil/x86/float_dsp.asm`
- **Purpose:** Large suite of SIMD float/double DSP primitives (mul, fmac, scalarproduct, butterflies, etc.).
- **Important symbols/config:** Macro-generated variants for `sse/sse2/avx/avx2/fma3`; key funcs include `vector_fmul`, `vector_dmul`, `vector_fmul_add`, `scalarproduct_*`.
- **Dependencies:** x86util macro/instruction abstraction, CPU feature suffixing.
- **Integration role:** Implements hot kernels used by `AVFloatDSPContext`.
- **Risks:** Many ISA-specific implementations must remain numerically/ABI consistent; tail handling and alignment assumptions matter.
- **Study notes:** Map each symbol to `float_dsp_init.c` assignments to understand actual runtime selection.

### `sources/multimedia/ffmpeg/libavutil/x86/float_dsp_init.c`
- **Purpose:** Multi-level runtime dispatch for float DSP context.
- **Important symbols/config:** `ff_float_dsp_init_x86`; priority chain SSE -> SSE2 -> AVX_FAST -> AVX2_FAST -> FMA3_FAST.
- **Dependencies:** `cpu.h` predicates, asm symbols from `float_dsp.asm`.
- **Integration role:** Chooses best kernel per operation, not just one global ISA.
- **Risks:** Later checks override earlier assignments; ordering is intentional and performance-sensitive.
- **Study notes:** Useful example of per-function selective upgrading across ISA levels.

### `sources/multimedia/ffmpeg/libavutil/x86/imgutils.asm`
- **Purpose:** SSE4 uncached-to-cached image plane copy kernel using `movntdqa`.
- **Important symbols/config:** `ff_image_copy_plane_uc_from_sse4`.
- **Dependencies:** SSE4, aligned bytewidth behavior expected by caller.
- **Integration role:** Backend for x86-specific `image_copy_plane_uc_from`.
- **Risks:** Loop assumes width processed in fixed SIMD chunks; caller must align/validate line sizes.
- **Study notes:** Pair with init wrapper to see preconditions (`FFALIGN(bytewidth, 64)`).

### `sources/multimedia/ffmpeg/libavutil/x86/imgutils_init.c`
- **Purpose:** x86 gate for `image_copy_plane_uc_from`.
- **Important symbols/config:** `ff_image_copy_plane_uc_from_x86`, `EXTERNAL_SSE4`, `FFALIGN`.
- **Dependencies:** CPU flags, line-size constraints, asm symbol.
- **Integration role:** Selects SSE4 copy when both feature and stride constraints are met; else `ENOSYS`.
- **Risks:** Returns `ENOSYS` if constraints fail, so callers need fallback path.
- **Study notes:** Practical example of dispatch conditioned on both ISA and geometry.

### `sources/multimedia/ffmpeg/libavutil/x86/intmath.h`
- **Purpose:** x86/compiler-specific integer math intrinsics overrides (`log2`, `ctz`, `zero_extend`, popcount).
- **Important symbols/config:** `ff_log2`, `ff_ctz`, `ff_ctzll`, `av_zero_extend` with BMI2/builtin/asm fallbacks.
- **Dependencies:** compiler intrinsics, `HAVE_FAST_CLZ`, `__BMI2__`, gcc version checks.
- **Integration role:** Speeds low-level bit operations in generic codepaths.
- **Risks:** Heavy preprocessor branching; behavior differs notably by compiler/version.
- **Study notes:** Verify builtins chosen on target compiler before assuming instruction mapping.

### `sources/multimedia/ffmpeg/libavutil/x86/intreadwrite.h`
- **Purpose:** SSE2 intrinsic helpers for 128-bit copy/zero operations.
- **Important symbols/config:** `AV_COPY128`, `AV_COPY128U`, `AV_ZERO128`.
- **Dependencies:** SSE2 intrinsics headers and compile-time macros.
- **Integration role:** Fast path helpers used by memory-heavy utility code.
- **Risks:** Aligned versions require aligned pointers (`_mm_load_si128/_store_si128`).
- **Study notes:** Check caller alignment guarantees before using aligned helpers.

### `sources/multimedia/ffmpeg/libavutil/x86/lls.asm`
- **Purpose:** SIMD acceleration for linear least squares model update/evaluation.
- **Important symbols/config:** `ff_update_lls_{sse2,avx,fma3}`, `ff_evaluate_lls_sse2`; `LLSModel` layout constants.
- **Dependencies:** strict struct field offsets, SSE2/AVX/FMA3 variants.
- **Integration role:** Optimized math backend for `LLSModel` operations.
- **Risks:** Tight coupling to `LLSModel` memory layout and `indep_count`; macro complexity makes maintenance error-prone.
- **Study notes:** Validate with multiple `indep_count` sizes, especially edge cases around 2/4 boundaries.

### `sources/multimedia/ffmpeg/libavutil/x86/lls_init.c`
- **Purpose:** CPU-based function pointer selection for LLS model routines.
- **Important symbols/config:** `ff_init_lls_x86`; SSE2 baseline, AVX/FMA3 override for `update_lls`; `evaluate_lls` only when `indep_count >= 4`.
- **Dependencies:** CPU flags and asm symbols.
- **Integration role:** Binds model methods to fastest compatible implementation.
- **Risks:** `evaluate_lls` optimization is conditional; small models stay on generic path.
- **Study notes:** Dispatch asymmetry (`update` has more ISA variants than `evaluate`) is intentional.

### `sources/multimedia/ffmpeg/libavutil/x86/pixelutils.asm`
- **Purpose:** SIMD SAD (sum of absolute differences) kernels for 8x8/16x16/32x32 blocks.
- **Important symbols/config:** SSE2 aligned/unaligned variants (`_a_`, `_u_`), AVX2 32x32 variant.
- **Dependencies:** x86util macros, ISA-specific load choices.
- **Integration role:** Backend for pixelutils SAD function table.
- **Risks:** Correct variant selection for pointer alignment is required for best performance and safety.
- **Study notes:** Compare SSE2 vs AVX2 32x32 reduction logic when validating regressions.

### `sources/multimedia/ffmpeg/libavutil/x86/pixelutils.h`
- **Purpose:** Declarations + x86 runtime SAD init helper.
- **Important symbols/config:** `ff_pixelutils_sad_init_x86(sad, aligned)`; dispatch by `aligned` and CPU flags.
- **Dependencies:** `av_get_cpu_flags`, exported asm symbols.
- **Integration role:** Populates SAD function table entries (`sad[2]`, `sad[3]`, `sad[4]`).
- **Risks:** Duplicated SSE2 checks for 16x16 and 32x32 are intentional but easy to mis-edit; AVX2 overrides only `sad[4]`.
- **Study notes:** Alignment enum meanings are documented in comments and matter for variant choice.

### `sources/multimedia/ffmpeg/libavutil/x86/timer.h`
- **Purpose:** High-resolution cycle counter abstraction on x86.
- **Important symbols/config:** `AV_READ_TIME`, `read_time()` using `rdtsc`, `lfence` serialization when available.
- **Dependencies:** inline asm or intrinsics (`__rdtsc`).
- **Integration role:** Benchmark/profiling utility primitive.
- **Risks:** `rdtsc` semantics vary across cores/power states; not wall-clock time.
- **Study notes:** `lfence` inclusion improves ordering but does not solve cross-core drift concerns.

### `sources/multimedia/ffmpeg/libavutil/x86/tx_float.asm`
- **Purpose:** Very large SIMD transform engine for float FFT/MDCT codelets (small kernels + split-radix + PFA + inverse MDCT).
- **Important symbols/config:** Core macros (`FFT2/4/8/16`, `SPLIT_RADIX_COMBINE*`, `LOAD64_LUT`), exported families (`fft*`, `fft_sr*`, `fft_pfa_15xM*`, `mdct_inv*`) across `sse3/avx/fma3/avx2`.
- **Dependencies:** `x86util.asm` abstraction, transform tables (`tab_*_float`, `tab_53_float`), `AVTXContext` field layout.
- **Integration role:** Main x86 compute backend for `libavutil/tx` float codelets.
- **Risks:** Extremely macro-dense; correctness depends on map/table generation, ABI conventions, and ISA-specific permutations.
- **Study notes:** Read alongside `doc/transforms.md` (referenced in file) and `tx_float_init.c` codelet registrations.

### `sources/multimedia/ffmpeg/libavutil/x86/tx_float_init.c`
- **Purpose:** Registers x86 float transform codelets and their init functions/options.
- **Important symbols/config:** `TX_DECL_FN`, `TX_DEF`, `ff_tx_codelet_list_float_x86`, init helpers (`factor_init`, `m_inv_init`, `fft_pfa_init`, `DECL_INIT_FN`).
- **Dependencies:** tx framework (`tx_priv.h`), CPU flags, table/map generators, asm symbols from `tx_float.asm`.
- **Integration role:** Dispatch/catalog layer mapping transform sizes/types/flags to concrete x86 kernels.
- **Risks:** Complex flag combinations (`FF_TX_PRESHUFFLE`, `FF_TX_ASM_CALL`, map_dir) can break if mismatched with asm expectations.
- **Study notes:** Best entry point for understanding which asm transform is eligible for a given FFT/MDCT request.

### `sources/multimedia/ffmpeg/libavutil/x86/w64xmmtest.h`
- **Purpose:** Win64 test harness macros to detect callee-saved XMM register clobbers.
- **Important symbols/config:** `storexmmregs`, `testxmmclobbers`, `wrap(func)` linker-wrap pattern.
- **Dependencies:** inline asm support, logging/abort path, `av_bswap64`.
- **Integration role:** QA/debug utility for ABI compliance of asm functions.
- **Risks:** Test-only wrapper mechanics can be intrusive; must match linker wrapping setup.
- **Study notes:** Useful when validating new Win64 asm routines touching XMM6–XMM15.

### `sources/multimedia/ffmpeg/libavutil/x86/x86inc.asm`
- **Purpose:** Core x86 NASM/YASM macro framework for ABI abstraction, cpuflag specialization, register naming, prologues/epilogues, and instruction wrappers.
- **Important symbols/config:** `cglobal/cvisible`, `PROLOGUE/RET/REP_RET`, `INIT_XMM/YMM/ZMM`, `cpuflags_*`, AVX emulation/wrappers, register permutation system.
- **Dependencies:** build-time macros (`ARCH_X86_*`, output format, PIC, stack alignment).
- **Integration role:** Foundation layer all FFmpeg x86 asm files depend on.
- **Risks:** Any change has repo-wide impact on all asm objects; subtle ABI/stack bugs possible across platforms.
- **Study notes:** Mandatory reference before editing any x86 asm function signature or ISA suffix behavior.

### `sources/multimedia/ffmpeg/libavutil/x86/x86util.asm`
- **Purpose:** FFmpeg-specific utility macros built on `x86inc.asm` (transposes, abs/sum helpers, load/store patterns, broadcast/shuffle helpers, etc.).
- **Important symbols/config:** `private_prefix ff`, `public_prefix avpriv`; many DSP helper macros (`TRANSPOSE*`, `SUMSUB*`, `HADD*`, `SPLAT*`, `FMULADD_PS`).
- **Dependencies:** `x86inc.asm` instruction/ABI infrastructure.
- **Integration role:** Shared macro toolbox used by most x86 asm kernels in libavutil and beyond.
- **Risks:** Macro side effects (`SWAP`, register permutation assumptions) can confuse maintenance and introduce silent logic bugs.
- **Study notes:** When reading any kernel file here, resolve utility macros from this file first to understand true instruction flow.


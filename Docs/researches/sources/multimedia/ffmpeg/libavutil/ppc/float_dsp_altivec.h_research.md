# Research: sources/multimedia/ffmpeg/libavutil/ppc/float_dsp_altivec.h

Source group: `group-023598-6dc22bd021b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavutil/ppc/Makefile`
- **Purpose:** Declares PPC-specific `libavutil` objects and feature-gated SIMD objects.
- **Important symbols/configuration:**
  - `OBJS += ppc/cpu.o ppc/float_dsp_init.o`
  - `ALTIVEC-OBJS += ppc/float_dsp_altivec.o`
  - `VSX-OBJS += ppc/float_dsp_vsx.o`
- **Dependencies:** FFmpeg build system feature flags (`ALTIVEC`, `VSX`) from configure-generated config/make logic.
- **Integration role:** Ensures runtime CPU detection/init is always built, while SIMD kernels are only linked when enabled.
- **Risks:** Misconfigured feature flags can omit optimized objects or compile unsupported intrinsics.
- **Study notes:** This file is the compile-time gate; runtime dispatch happens later in `float_dsp_init.c`.

### `sources/multimedia/ffmpeg/libavutil/ppc/cpu.c`
- **Purpose:** Runtime PPC CPU capability detection and max alignment selection.
- **Important symbols/configuration:**
  - `ff_get_cpu_flags_ppc()`, `ff_get_cpu_max_align_ppc()`
  - HWCAP bits: `HWCAP_PPC_ALTIVEC`, `HWCAP_PPC_VSX`, `HWCAP2_PPC_ARCH_2_07`
  - Returns FFmpeg flags: `AV_CPU_FLAG_ALTIVEC`, `VSX`, `POWER8`
- **Dependencies:**
  - OS-specific APIs: `getauxval`/`elf_aux_info`, `sysctl`, `/proc/self/auxv`, AmigaOS Exec API.
  - `libavutil/cpu*.h`, `av_assert0`.
- **Integration role:** Central source of PPC CPU flags consumed by codec/util init paths; alignment feeds memory/SIMD assumptions.
- **Risks:**
  - Platform-conditional branches are complex and can drift.
  - Linux `/proc/self/auxv` parser assumes pair layout; robust but low-level.
  - Fallback “assume AltiVec if compiled for it” may over-assume on unusual systems.
- **Study notes:** VSX implies AltiVec assertion on Linux path; `max_align` returns 16 for SIMD-capable PPC, else 8.

### `sources/multimedia/ffmpeg/libavutil/ppc/cpu.h`
- **Purpose:** PPC CPU feature convenience macros for dispatch checks.
- **Important symbols/configuration:**
  - `PPC_ALTIVEC(flags)`, `PPC_VSX(flags)`, `PPC_POWER8(flags)` via `CPUEXT`.
- **Dependencies:** `libavutil/cpu.h`, `cpu_internal.h` for `CPUEXT` and flag definitions.
- **Integration role:** Used by PPC init files (e.g., `float_dsp_init.c`) to keep feature checks readable.
- **Risks:** Thin wrapper; risk mainly if flag naming changes upstream.
- **Study notes:** No logic beyond macro mapping.

### `sources/multimedia/ffmpeg/libavutil/ppc/float_dsp_altivec.c`
- **Purpose:** AltiVec implementations of float DSP vector primitives.
- **Important symbols/configuration:**
  - `ff_vector_fmul_altivec`
  - `ff_vector_fmul_window_altivec`
  - `ff_vector_fmul_add_altivec`
  - `ff_vector_fmul_reverse_altivec`
- **Dependencies:** `util_altivec.h` vector types/macros, AltiVec intrinsics (`vec_ld`, `vec_madd`, `vec_perm`, etc.).
- **Integration role:** Performance kernels assigned into `AVFloatDSPContext` on AltiVec CPUs.
- **Risks:**
  - Loops process SIMD blocks only (`len-7`/`len-3`), so tail handling must exist in generic fallback path.
  - Unaligned/edge stores in `vector_fmul_add_altivec` (`vec_ld` at 15-byte offset + permute) are subtle and architecture-sensitive.
  - Numerical differences vs scalar may affect strict bit-exact behavior.
- **Study notes:** Window/reverse variants rely on explicit lane reversal via permutation constants; good candidates for correctness tests on odd lengths.

### `sources/multimedia/ffmpeg/libavutil/ppc/float_dsp_altivec.h`
- **Purpose:** Declarations for AltiVec float DSP kernels.
- **Important symbols/configuration:** Prototypes for the four `*_altivec` vector functions.
- **Dependencies:** Included by PPC init/dispatch units.
- **Integration role:** Compile-time interface boundary between init logic and SIMD implementation.
- **Risks:** Signature drift risk if implementation changes without header update.
- **Study notes:** Mirrors VSX header shape, enabling interchangeable dispatch.

### `sources/multimedia/ffmpeg/libavutil/ppc/float_dsp_init.c`
- **Purpose:** Installs PPC-optimized function pointers into `AVFloatDSPContext`.
- **Important symbols/configuration:**
  - `ff_float_dsp_init_ppc(AVFloatDSPContext *fdsp, int bit_exact)`
  - Feature checks: `PPC_ALTIVEC(av_get_cpu_flags())`, `PPC_VSX(...)`
  - `bit_exact` gates `vector_fmul_window`.
- **Dependencies:** `libavutil/float_dsp.h`, PPC CPU macros, altivec/vsx headers.
- **Integration role:** Runtime dispatch layer between generic float DSP API and PPC SIMD kernels.
- **Risks:**
  - Calls `av_get_cpu_flags()` multiple times; minor overhead/consistency concern (usually stable).
  - VSX path intentionally overrides only `vector_fmul_add`; other VSX funcs are disabled to avoid duplication.
  - Behavior/perf tradeoff depends on commented-out VSX hooks staying synchronized with implementations.
- **Study notes:** Effective precedence is AltiVec baseline, with selective VSX override for add.

### `sources/multimedia/ffmpeg/libavutil/ppc/float_dsp_vsx.c`
- **Purpose:** VSX variants of the same float DSP primitives.
- **Important symbols/configuration:**
  - `ff_vector_fmul_vsx`
  - `ff_vector_fmul_window_vsx`
  - `ff_vector_fmul_add_vsx`
  - `ff_vector_fmul_reverse_vsx`
  - Uses `vec_vsx_ld/st` for more direct unaligned loads/stores.
- **Dependencies:** `util_altivec.h` (shared vector helper macros/types), VSX-capable compiler/target.
- **Integration role:** Optional higher-level SIMD implementations; currently only `vector_fmul_add_vsx` is wired in init.
- **Risks:**
  - Unused (dispatched-off) functions can bit-rot.
  - Same tail-length caveat as AltiVec kernels.
- **Study notes:** Code parallels AltiVec closely, supporting maintainability but motivating the “disable duplicates” comment in init.

### `sources/multimedia/ffmpeg/libavutil/ppc/float_dsp_vsx.h`
- **Purpose:** Declarations for VSX float DSP kernels.
- **Important symbols/configuration:** Prototypes for four `*_vsx` functions.
- **Dependencies:** Included where PPC dispatch chooses VSX routines.
- **Integration role:** Header contract for VSX implementation unit.
- **Risks:** Low; mostly API consistency maintenance.
- **Study notes:** Same API surface as AltiVec header simplifies swap/override logic.

### `sources/multimedia/ffmpeg/libavutil/ppc/intreadwrite.h`
- **Purpose:** PPC-optimized byte-swap load/store primitives used by endian-agnostic read/write macros.
- **Important symbols/configuration:**
  - Feature gates: `HAVE_XFORM_ASM`, `HAVE_LDBRX`, `HAVE_BIGENDIAN`
  - Inline asm helpers: `av_read_bswap16/32/64`, `av_write_bswap16/32/64`
  - Macro remapping (`AV_RL*`/`AV_RB*`, `AV_WL*`/`AV_WB*`) based on host endianness.
- **Dependencies:** GCC-style inline asm and PPC instructions (`lhbrx`, `lwbrx`, `ldbrx`, `sthbrx`, etc.), `config.h`.
- **Integration role:** Drops into FFmpeg’s generic intreadwrite interface for faster endian conversion on PPC.
- **Risks:**
  - Inline asm constraints are fragile across compilers/ABIs.
  - 64-bit fallback path (without `ldbrx`) is more complex and easier to miscompile on edge toolchains.
- **Study notes:** Header-only, performance-critical primitives; correctness depends on strict aliasing/alignment expectations in callers.

### `sources/multimedia/ffmpeg/libavutil/ppc/timer.h`
- **Purpose:** PPC cycle/time-base counter reader for benchmarking (`AV_READ_TIME`).
- **Important symbols/configuration:**
  - `#define AV_READ_TIME read_time`
  - `read_time()` uses `mftbu/mftb` retry loop to avoid rollover inconsistency.
- **Dependencies:** PPC assembly support; `config.h` and `<stdint.h>`.
- **Integration role:** Provides architecture-specific timing backend for FFmpeg’s internal perf measurement helpers.
- **Risks:** Returns time-base ticks, not wall-clock units; consumers must convert appropriately.
- **Study notes:** The double-read of upper TB is the key correctness pattern here.

### `sources/multimedia/ffmpeg/libavutil/ppc/util_altivec.h`
- **Purpose:** Shared PPC SIMD utility layer (types, permute constants, load/store/endian adaptation macros, helpers).
- **Important symbols/configuration:**
  - Vector typedef macros: `vec_u8`, `vec_s16`, `vec_f`, etc.
  - Permute builders: `vcprm`, `vcswapi2s`, `vcswapc`
  - Matrix macro: `TRANSPOSE8`
  - Endian-aware abstraction macros: `VEC_LD`, `VEC_ST`, `VEC_MERGEH/L`, `VEC_SPLAT16`, `VEC_SLD16`
  - Helpers: `unaligned_load`, `load_with_perm_vec`, `vsx_ld_u8_s16`
  - Gates: `HAVE_ALTIVEC`, `HAVE_VSX`, `HAVE_BIGENDIAN`
- **Dependencies:** `config.h`, `<altivec.h>` when enabled, VSX intrinsics.
- **Integration role:** Foundation header used by PPC SIMD source files to hide BE/LE and AltiVec/VSX differences.
- **Risks:**
  - Macro-heavy API can obscure type/order bugs.
  - Big-endian vs little-endian path divergence is significant; tests need both.
  - Some macros evaluate arguments multiple times (caller side-effect safety required).
- **Study notes:** This is the key portability shim for PPC SIMD in `libavutil`; understanding its endian abstractions is essential before touching kernels.


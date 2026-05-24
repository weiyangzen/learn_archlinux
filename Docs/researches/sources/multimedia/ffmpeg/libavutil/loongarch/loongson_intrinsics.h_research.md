# Research: sources/multimedia/ffmpeg/libavutil/loongarch/loongson_intrinsics.h

Source group: `group-023596-62dfb874edc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/ffmpeg/libavutil/loongarch/Makefile](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavutil/loongarch/Makefile)
- **Purpose:** Registers LoongArch-specific CPU detection object for `libavutil`.
- **Important symbols/config:** `OBJS += loongarch/cpu.o`.
- **Dependencies:** FFmpeg build system object aggregation.
- **Integration role:** Ensures LoongArch runtime CPU flag/max-alignment logic is linked into `libavutil`.
- **Risks:** Minimal; if omitted, LoongArch dispatch/alignment logic would silently fall back or be unavailable.
- **Study notes:** This file is the build entry point for this subdir; useful anchor when tracing architecture enablement.

### [sources/multimedia/ffmpeg/libavutil/loongarch/cpu.c](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavutil/loongarch/cpu.c)
- **Purpose:** Runtime feature probing and alignment policy for LoongArch.
- **Important symbols/config:** `LA_HWCAP_LSX`, `LA_HWCAP_LASX`, `cpu_flags_getauxval()`, `ff_get_cpu_flags_loongarch()`, `ff_get_cpu_max_align_loongarch()`.
- **Dependencies:** `ff_getauxval(AT_HWCAP)`, Linux `<sys/auxv.h>`, FFmpeg CPU flag constants (`AV_CPU_FLAG_LSX/LASX`), `av_get_cpu_flags()`.
- **Integration role:** Feeds FFmpeg’s CPU dispatch and memory-alignment decisions for optimized code paths.
- **Risks:** Non-Linux builds always return no SIMD (`0`); assumes HWCAP bit mapping is stable; wrong flags can cause missed optimization or unsafe SIMD path selection.
- **Study notes:** Alignment policy is tiered `LASX=32`, `LSX=16`, fallback `8`; this directly affects buffer alignment assumptions in vectorized code.

### [sources/multimedia/ffmpeg/libavutil/loongarch/cpu.h](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavutil/loongarch/cpu.h)
- **Purpose:** Tiny LoongArch CPU-feature helper header.
- **Important symbols/config:** `have_lsx(flags)`, `have_lasx(flags)` via `CPUEXT`.
- **Dependencies:** `libavutil/cpu.h`, `libavutil/cpu_internal.h`.
- **Integration role:** Gives architecture code a consistent shorthand for feature-gated branches.
- **Risks:** None significant; correctness depends on upstream flag definitions.
- **Study notes:** This is mostly glue; real logic lives in generic CPU internals plus `cpu.c`.

### [sources/multimedia/ffmpeg/libavutil/loongarch/loongson_intrinsics.h](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavutil/loongarch/loongson_intrinsics.h)
- **Purpose:** Large utility layer wrapping LSX/LASX intrinsics with reusable inline ops and macro kernels (dot products, clipping, transpose, butterfly, etc.).
- **Important symbols/config:** Version macros `LSOM_VERSION_*`; duplication helpers `DUP2_ARG*`/`DUP4_ARG*`; feature guards `__loongarch_sx` and `__loongarch_asx`; many `__lsx_*` / `__lasx_*` inline helpers; transform macros `LSX_*`/`LASX_*`; debug `VECT_PRINT`.
- **Dependencies:** Compiler intrinsic headers `lsxintrin.h`, `lasxintrin.h`; vector types `__m128i`/`__m256i`; C stdio for debug print macro usage.
- **Integration role:** Acts as a shared SIMD “math toolbox” for LoongArch-optimized codec/DSP code, reducing duplicated low-level shuffle/arithmetic sequences.
- **Risks:** Heavy macro usage can obscure debugging, type errors, and side effects; portability tied to compiler intrinsic support and predefined feature macros; in-place transform macros assume caller handles aliasing/lifetime correctly.
- **Study notes:** Treat this as a primitives catalog. For maintenance, map each macro family to algorithm class: `TRANSPOSE*` (data layout), `BUTTERFLY*` (DCT/FFT-like stages), `clip/dp/addwl/maddwl` (pixel/filter arithmetic).

### [sources/multimedia/ffmpeg/libavutil/loongarch/timer.h](/home/sansha/Github/learn_archlinux/sources/multimedia/ffmpeg/libavutil/loongarch/timer.h)
- **Purpose:** Provides architecture-specific cycle/time counter read primitive for benchmarking/timing.
- **Important symbols/config:** `AV_READ_TIME`, `read_time()`, `HAVE_INLINE_ASM`, `ARCH_LOONGARCH64`; asm ops `rdtime.d` and `rdtimel.w`.
- **Dependencies:** `config.h` feature macros, inline asm support, `<stdint.h>`.
- **Integration role:** Hooks into FFmpeg timing macros used by perf tests/bench instrumentation on LoongArch.
- **Risks:** Availability/semantics depend on toolchain and CPU; value source is hardware timer (not wall clock), so cross-core/frequency behavior must be interpreted carefully.
- **Study notes:** `id` output is read but unused, likely required by instruction form; 32-bit path widens to `uint64_t` for API consistency.


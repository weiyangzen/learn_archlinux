# Research: sources/multimedia/ffmpeg/libavfilter/riscv/vf_blackdetect_init.c

Source group: `group-023539-3aeffb99f4b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/riscv/Makefile`

- **Purpose**: Registers RISC-V-specific `libavfilter` objects for AFIR and blackdetect, including RVV-optimized objects and shared CPU helper object.
- **Important symbols/configuration**:
  - `OBJS-$(CONFIG_AFIR_FILTER) += riscv/af_afir_init.o`
  - `RVV-OBJS-$(CONFIG_AFIR_FILTER) += riscv/af_afir_rvv.o`
  - `OBJS-$(CONFIG_BLACKDETECT_FILTER) += riscv/vf_blackdetect_init.o`
  - `RVV-OBJS-$(CONFIG_BLACKDETECT_FILTER) += riscv/vf_blackdetect_rvv.o`
  - `SHLIBOBJS += riscv/cpu_common.o`
- **Dependencies**: FFmpeg build-system feature toggles (`CONFIG_*`), RVV object class handling, and shared lib object list.
- **Integration role**: Build-time wiring only; determines whether runtime dispatch/init code and RVV kernels are present in the binary.
- **Risks**: Misconfigured `CONFIG_*` or RVV build flags can silently omit acceleration paths.
- **Study notes**: `RVV-OBJS-*` suggests conditional assembly inclusion tied to vector extension support, separate from generic init C code.

---

### `sources/multimedia/ffmpeg/libavfilter/riscv/af_afir_init.c`

- **Purpose**: Runtime CPU-feature dispatch for AFIR DSP on RISC-V.
- **Important symbols/configuration**:
  - `ff_afir_init_riscv(AudioFIRDSPContext *s)`
  - Assigns `s->fcmul_add = ff_fcmul_add_rvv` only when `HAVE_RVV` and CPU flags contain both `AV_CPU_FLAG_RVV_F64` and `AV_CPU_FLAG_RVB`.
- **Dependencies**:
  - `av_get_cpu_flags()` from `libavutil/cpu.h`
  - `AudioFIRDSPContext` from `af_afirdsp.h`
  - Assembly symbol `ff_fcmul_add_rvv`
- **Integration role**: Connects generic AFIR filter flow to optimized RVV kernel via function pointer.
- **Risks**:
  - Tight flag gating may disable acceleration on CPUs lacking `RVB` despite partial RVV capability.
  - No fallback assignment here (must rely on prior generic initialization).
- **Study notes**: `av_cold` marks init-time-only path; performance-critical work is entirely in the assembly routine.

---

### `sources/multimedia/ffmpeg/libavfilter/riscv/af_afir_rvv.S`

- **Purpose**: RVV implementation of complex multiply-accumulate add for AFIR (`ff_fcmul_add_rvv`).
- **Important symbols/configuration**:
  - Function attributes: `func ff_fcmul_add_rvv, zve64f, zba`
  - Processes vectors via `vsetvli`, `vle64.v`, narrows/splits with `vnsrl.wx`, math via `vfmacc/vfnmsac`, stores via `vsseg2e32.v`.
  - Scalar tail handling with `flw/fmadd.s/fsw`.
- **Dependencies**:
  - `libavutil/riscv/asm.S` macro framework (`func`, `endfunc`, `lpad`)
  - Requires vector floating-point and bit-manip/add extensions indicated in signature.
- **Integration role**: Hot-path DSP kernel invoked through `AudioFIRDSPContext::fcmul_add`.
- **Risks**:
  - Correctness depends on implicit data layout assumptions (interleaved complex float packing).
  - Tail path appears scalar single-element cleanup; edge-case behavior depends on upstream length contract.
- **Study notes**: The loop structure indicates vectorized complex MAC using packed real/imag lanes derived from 64-bit segment loads.

---

### `sources/multimedia/ffmpeg/libavfilter/riscv/cpu_common.c`

- **Purpose**: Re-exports/includes common RISC-V CPU support implementation for this library unit.
- **Important symbols/configuration**: Single include: `#include "libavutil/riscv/cpu_common.c"`.
- **Dependencies**: Directly depends on `libavutil` internal C implementation file.
- **Integration role**: Ensures CPU feature detection/common helpers are linked for `libavfilter` RISC-V objects.
- **Risks**: C-file inclusion pattern can be brittle if shared implementation changes assumptions or symbol visibility.
- **Study notes**: This is glue, not logic; behavior must be studied in `libavutil/riscv/cpu_common.c`.

---

### `sources/multimedia/ffmpeg/libavfilter/riscv/vf_blackdetect_init.c`

- **Purpose**: Runtime dispatcher choosing RVV pixel-count kernel for blackdetect based on bit depth and CPU flags.
- **Important symbols/configuration**:
  - `ff_blackdetect_get_fn_riscv(int depth)` returns `ff_blackdetect_fn` or `NULL`.
  - 8-bit path: requires `AV_CPU_FLAG_RVV_I32`.
  - 16-bit path: requires `AV_CPU_FLAG_RVV_I32` + `AV_CPU_FLAG_RVB`.
  - `HAVE_RVV` compile-time guard.
- **Dependencies**:
  - `av_get_cpu_flags()`
  - Function type `ff_blackdetect_fn` and caller contract from `vf_blackdetect.h`
  - Assembly symbols `ff_count_pixels_8_rvv`, `ff_count_pixels_16_rvv`
- **Integration role**: Hook point used by blackdetect filter to select accelerated per-pixel threshold-count function.
- **Risks**:
  - Returns `NULL` for unsupported cases; caller must robustly fallback.
  - Depth handling is coarse (`<=8`, `<=16`); relies on upstream pixel format-depth normalization.
- **Study notes**: Asymmetric requirements (8-bit no `RVB`, 16-bit needs `RVB`) match assembly pointer arithmetic differences.

---

### `sources/multimedia/ffmpeg/libavfilter/riscv/vf_blackdetect_rvv.S`

- **Purpose**: RVV kernels counting pixels `<= threshold` for blackdetect at 8-bit and 16-bit sample depths.
- **Important symbols/configuration**:
  - `func ff_count_pixels_8_rvv, zve32x`
  - `func ff_count_pixels_16_rvv, zve32x, zba`
  - Core ops: `vmsleu.vx` (mask compare), `vcpop.m` (count true bits), row/stride loops.
- **Dependencies**:
  - `libavutil/riscv/asm.S` macro infrastructure
  - ABI argument contract from C declarations:
    - `(src, stride, width, height, threshold)`
- **Integration role**: High-throughput primitive for black frame detection metrics in filter processing.
- **Risks**:
  - Accumulator `a5` is integer-width bounded; very large frame-area totals could approach overflow limits.
  - Correctness assumes stride/width units from caller are consistent with byte vs pixel math (16-bit path adjusts via `slli`/`sh1add`).
- **Study notes**:
  - Both functions iterate row-by-row with inner vector chunks.
  - 16-bit path explicitly converts width to bytes and uses `zba` helpers for address updates.


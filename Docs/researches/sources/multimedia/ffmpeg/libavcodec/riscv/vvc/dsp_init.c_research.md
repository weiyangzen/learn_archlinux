# Research: sources/multimedia/ffmpeg/libavcodec/riscv/vvc/dsp_init.c

Source group: `group-023463-8454bcb90d99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/riscv/vvc/Makefile`
- **Purpose**: Wires RISC-V VVC decoder DSP objects into FFmpeg’s build when `CONFIG_VVC_DECODER` is enabled.
- **Important config/symbols**:
  - `OBJS-$(CONFIG_VVC_DECODER) += riscv/vvc/dsp_init.o`
  - `RVV-OBJS-$(CONFIG_VVC_DECODER) += riscv/vvc/mc_rvv.o riscv/vvc/sad_rvv.o`
- **Dependencies**: FFmpeg’s architecture-aware build system and RVV object grouping (`RVV-OBJS-*`).
- **Integration role**: Ensures runtime init (`dsp_init.o`) and RVV kernels (`mc_rvv.o`, `sad_rvv.o`) are compiled/linked for VVC decode on RISC-V.
- **Risks**: If RVV objects are omitted/misclassified, runtime init may reference missing symbols or silently fall back to scalar C paths.
- **Study notes**: Track how `RVV-OBJS-*` is consumed in top-level RISC-V make rules to understand assembler feature gating.

### `sources/multimedia/ffmpeg/libavcodec/riscv/vvc/dsp_init.c`
- **Purpose**: Runtime dispatch for VVC DSP function pointers based on CPU flags and RVV vector length (`vlenb`).
- **Important symbols/configuration**:
  - Entry point: `ff_vvc_dsp_init_riscv(VVCDSPContext *c, int bd)`.
  - Guards: `#if HAVE_RVV`, `AV_CPU_FLAG_RVV_I32`, `AV_CPU_FLAG_RVB`.
  - Vector-length split: `vlenb >= 32` selects `_rvv_256`; `vlenb >= 16` selects `_rvv_128`.
  - Assignments include: `c->inter.avg`, `c->inter.w_avg` (64-bit only), `c->inter.dmvr[][]`, `c->inter.dst[...]`, `c->inter.sad` (for `bd==10`).
- **Dependencies**:
  - CPU detection: `av_get_cpu_flags()`, `ff_get_rv_vlenb()`.
  - VVC DSP context layout from `libavcodec/vvc/dsp.h`.
  - External RVV asm symbols from `mc_rvv.S` / `sad_rvv.S`.
- **Integration role**: Bridges generic decoder pipeline and optimized RVV implementations by populating `VVCDSPContext`.
- **Risks**:
  - Bit-depth coverage is partial: most inter ops are only wired for `bd==8`; `bd==10` only sets SAD here.
  - `w_avg` is gated by `__riscv_xlen == 64`; 32-bit targets lose this optimization.
  - Correctness depends on exact function-table indexing (`dst[C][w][idx1][idx2]`), which is macro-populated for `w=1..6`.
- **Study notes**: Cross-check `VVCDSPContext` table semantics and fallback defaults to verify no uninitialized slots are used for unsupported widths/bit-depth combinations.

### `sources/multimedia/ffmpeg/libavcodec/riscv/vvc/mc_rvv.S`
- **Purpose**: RVV assembly kernels for VVC inter prediction primitives: average, weighted average, DMVR variants, and put-pixels.
- **Important symbols/configuration**:
  - Exported funcs include:
    - `ff_vvc_avg_8_rvv_128/256`
    - `ff_vvc_w_avg_8_rvv_128/256` (64-bit only section)
    - `ff_vvc_dmvr_8_rvv_128/256`, `..._h_...`, `..._v_...`, `..._hv_...`
    - `func_put_pixels 256, 128, vvc` and `func_put_pixels 128, 128, vvc` expansions.
  - Uses macro-generated width specializations (`2..128` for avg/w_avg, DMVR special handling for widths `12/20`).
  - Requires ISA extensions declared in function attributes: `zve32x, zbb, zba`.
- **Dependencies**:
  - Shared asm macro layer: `libavcodec/riscv/h26x/asm.S` (`func`, `endfunc`, `POW2_JMP_TABLE`, `func_put_pixels`, etc.).
  - Filter table symbol: `ff_vvc_inter_luma_dmvr_filters`.
  - RISC-V vector CSRs/instructions (`vsetvli`, `vxrm`, narrowing/rounding ops).
- **Integration role**: Provides the high-throughput implementations that `dsp_init.c` installs into VVC inter DSP hooks.
- **Risks**:
  - Heavy macro metaprogramming raises maintenance/debug complexity.
  - Correct behavior depends on stride/layout assumptions (notably `128`-based stepping and paired-row processing).
  - Rounding/saturation behavior (`vxrm`, `vnclipu`, shifts) must match VVC spec and C reference paths exactly.
- **Study notes**: Verify each asm function signature against C prototypes and inspect the shared `asm.S` macros to resolve calling convention and width dispatch details.

### `sources/multimedia/ffmpeg/libavcodec/riscv/vvc/sad_rvv.S`
- **Purpose**: RVV implementation of VVC SAD cost computation used in inter search/refinement.
- **Important symbols/configuration**:
  - Exported funcs: `ff_vvc_sad_rvv_256`, `ff_vvc_sad_rvv_128`.
  - Computes source pointer offsets from `dx`, `dy` with fixed `128`-stride model.
  - Width-specialized loops for `w=8` and `w=16` via macro labels.
- **Dependencies**:
  - Shared asm support: `libavcodec/riscv/h26x/asm.S`.
  - RVV integer/vector ops for abs-diff accumulation (`vsub`, `vneg`, `vmax`, `vwaddu`, `vredsum`).
- **Integration role**: Wired by `dsp_init.c` for `bd==10` SAD path (128/256-bit vlen variants).
- **Risks**:
  - Specialized width support appears narrow (8/16 in this file); other block widths likely rely on fallback or different paths.
  - Hard-coded geometric assumptions (`128` pitch, two-row stepping) require consistent upstream buffer layout.
- **Study notes**: Compare against VVC SAD call sites to confirm only supported block sizes reach this kernel and that `dx/dy` range assumptions are enforced by callers.


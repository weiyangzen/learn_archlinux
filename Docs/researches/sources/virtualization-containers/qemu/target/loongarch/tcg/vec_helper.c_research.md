# Research: sources/virtualization-containers/qemu/target/loongarch/tcg/vec_helper.c

Source group: `group-036728-c9af18656c34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/loongarch/tcg/vec_helper.c`

### Purpose
Implements LoongArch LSX/LASX vector TCG runtime helpers (`HELPER(...)`) for integer, bit-manipulation, shuffle/pack/unpack, compare, saturating/narrowing shifts, and floating-point vector instructions.  
This is the execution layer used after decode/translation selects a helper.

### Important symbols / configuration
- `VReg`: vector register view with typed lane accessors (`B/H/W/D/Q`, signed/unsigned variants).
- `simd_oprsz(desc)`: active vector byte width (drives loop bounds for LSX/LASX forms).
- `LSX_LEN`, `LASX_LEN`: architectural lane-group sizing used in pack/interleave/narrow helpers.
- Macro families generate most helpers:
  - Widen/even/odd: `DO_ODD_EVEN`, `DO_EVEN`, `DO_ODD`, `*_U_S`.
  - Generic lane ops: `DO_3OP`, `DO_2OP`, `VMINMAXI`, `VDIV`, `DO_BIT`, `DO_BITI`.
  - Shift/narrow/saturate/rounding variants: `VSR*`, `VSSR*` families.
  - FP helpers: `DO_2OP_F`, `DO_3OP_F`, `DO_4OP_F`, `FCVT_2OP`, `FTINT`, `FFINT`.
- FP exception plumbing:
  - `vec_update_fcsr0_mask`, `vec_update_fcsr0`, `vec_clear_cause`.
  - Bridges softfloat flags to LoongArch `fcsr0`, raises `EXCCODE_FPE` when enabled traps fire.

### Dependencies
- QEMU core headers: `cpu.h`, `exec/helper-proto.h`, `internals.h`, `vec.h`, `tcg-gvec-desc.h`.
- Softfloat APIs (`float32_*`, `float64_*`, rounding mode/status APIs).
- Int128 helpers (`int128_*`) for widened 128-bit lanes and q-lane narrowing/rounding logic.
- Utility ops/macros (e.g., `DO_ADD`, `DO_SUB`, `R_SHIFT`, `ctpop*`, `muls64/mulu64`) from LoongArch/QEMU support headers.

### Integration role
- Called by translated TCG ops for LoongArch vector ISA semantics.
- Handles in-place semantics carefully for many “...ni” forms by using `VReg temp`.
- Updates architectural FP state (`env->fp_status`, `env->fcsr0`, condition flags `env->cf[]`).
- Implements both LSX-sized and LASX-wide behavior via `desc` + constants.

### Risks / correctness hotspots
- Heavy macro generation: easy to introduce subtle signedness/lane-width mistakes.
- Immediate shift safety depends on decode constraints; some immediate helpers do not re-`% BIT`.
- Mixed signed/unsigned narrowing/saturation paths (`vssr*` families) are complex and branchy.
- Some helpers intentionally write partial lanes/fields (e.g., mask-producing ops); easy to misread as missing initialization.
- FP behavior correctness is tightly coupled to per-lane exception update timing and rounding-mode save/restore.

### Study notes
- Read by operation families, not top-to-bottom (widen-add/sub, mul/div, shifts/narrows, pack/shuffle, FP).
- Track naming conventions:
  - `ev/od` = even/odd lane selection.
  - `u` suffix = unsigned lane type.
  - `n/ni` = narrow (register/immediate control variants).
  - `r` infix often indicates rounded shift.
- For FP review, start with `vec_update_fcsr0_*` and confirm each helper calls clear/update in the right place.
- For bug-hunting, prioritize `*_q_*` Int128 variants and mixed signed/unsigned saturation helpers.


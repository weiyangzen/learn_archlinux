## `sources/virtualization-containers/qemu/target/mips/tcg/msa_helper.c` (chunk 1/2)

### Purpose
Implements a large portion of MIPS MSA (SIMD) TCG helper semantics for QEMU. This chunk covers integer/vector bit ops, arithmetic, compare/div/mod/mul/sub families, interleave/pack/shuffle/shift/move/copy/insert/fill paths, plus MSA control/status and floating-point exception plumbing.

### Important symbols and configuration
- Core lane/format macros:
  - `DF_BITS(df)`, `DF_ELEMENTS(df)`, `DF_MAX_INT/UINT`, `DF_MIN_INT`
  - `UNSIGNED(...)`, `SIGNED(...)`, `BIT_POSITION(...)`
- Register access model:
  - Uses `wr_t` lanes (`b/h/w/d`) from `env->active_fpu.fpr[*].wr`
- Codegen-style macro templates:
  - `MSA_BINOP_IMM_DF`, `MSA_BINOP_IMMU_DF`, `MSA_TEROP_IMMU_DF`, `MSA_BINOP_DF`, `MSA_TEROP_DF`, `MSA_FN_DF`
  - Reduce duplication for per-lane instruction helpers.
- Endianness-sensitive behavior:
  - Many `#if HOST_BIG_ENDIAN` branches in interleave/pack/copy/insert helpers.
- FP control/status:
  - `helper_msa_ctcmsa`, `helper_msa_cfcmsa`
  - `update_msacsr`, `check_msacsr_cause`, `ieee_to_mips_xcpt_msa`
  - Exception bits mapped between softfloat and MIPS MSACSR.

### Dependencies
- QEMU CPU/TCG internals: `cpu.h`, `internal.h`, `tcg/tcg.h`, `exec/helper-proto.h`
- MIPS state and exception flow: `CPUMIPSState`, `do_raise_exception`, `restore_msa_fp_status`
- Softfloat: `fpu/softfloat.h`, `fpu_helper.h` for conversions, comparisons, exception flags.

### Integration role
- Acts as the execution backend for translated MSA instructions in TCG.
- Helper naming (`helper_msa_*`) matches decoder/emitter expectations.
- Updates vector registers and scalar GPRs (copy/insert/fill/control ops), and raises MSA FP exceptions when enabled.

### Risks and edge cases
- Alias semantics matter: many ternary ops read/write `wd` in-place; correctness depends on intended MSA destructive behavior.
- Heavy macro expansion and manual lane assignments increase maintenance/regression risk.
- Signed/unsigned saturation and overflow edge handling is subtle (`MIN_INT / -1`, divide/mod by zero, fixed-point Q formats).
- Endianness-specific lane remapping is error-prone and hard to verify by inspection.
- FP exception behavior is nuanced (flush-to-zero, inexact/underflow handling, enabled vs non-enabled exception causes).

### Study notes
- Treat file as a pattern library:
  1. Scalar per-lane primitive (`msa_*_df`)
  2. Typed helper wrappers (`*_b/h/w/d`)
  3. Macro-generated df/immediate wrappers.
- For review/testing, prioritize:
  - Endian-differentiated helpers (`ilv*`, `pck*`, `copy/insert`)
  - Saturating arithmetic boundaries
  - FP exception propagation via `update_msacsr`.
- Chunk ends mid floating-point compare macro region (`MSA_FLOAT_*`), so full FP compare helper set is in the next chunk.

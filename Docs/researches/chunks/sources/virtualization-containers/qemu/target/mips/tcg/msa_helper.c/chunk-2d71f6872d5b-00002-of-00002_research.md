### `sources/virtualization-containers/qemu/target/mips/tcg/msa_helper.c` (chunk `2d71f6872d5b-00002-of-00002`)

**Purpose**
- Implements a large part of MIPS MSA TCG helpers for floating-point vector ops and vector memory load/store.
- Handles per-lane FP comparisons, arithmetic, conversions, classification, reciprocal/log ops, and endian-correct vector memory access.

**Important symbols / configuration**
- Comparison macro families: `MSA_FLOAT_COND`, `MSA_FLOAT_{UEQ,UNE,ULE,ULT,OR,NE,AF}` and `compare_*` wrappers.
- FP execution wrappers: `MSA_FLOAT_BINOP`, `MSA_FLOAT_UNOP`, `MSA_FLOAT_UNOP0`, `MSA_FLOAT_UNOP_XD`, `MSA_FLOAT_MULADD`, `MSA_FLOAT_RECIPROCAL`, `MSA_FLOAT_LOGB`, `MSA_FLOAT_MAXOP`.
- NaN/min-max behavior controls: `NUMBER_QNAN_PAIR`, `FMAXMIN_A`.
- CSR/exception flow is consistent: `clear_msacsr_cause` -> per-lane op -> `update_msacsr`/`check_msacsr_cause`.
- Data-format selectors: `DF_WORD`, `DF_DOUBLE`, `DF_ELEMENTS(df)`, `DF_BITS(df)`.
- Endianness helpers for element layout: `bswap16x4`, `bswap32x2`, `mips_env_is_bigendian`.
- Memory helpers: `helper_msa_ld_{b,h,w,d}`, `helper_msa_st_{b,h,w,d}`, `ensure_writable_pages`, `MSA_PAGESPAN`.

**Dependencies**
- QEMU softfloat APIs (`float32_*`, `float64_*`, `set_float_exception_flags`, `set_float_rounding_mode`, etc.).
- MIPS CPU state and FPU register layout (`CPUMIPSState`, `env->active_fpu.fpr[].wr`, `env->active_tc.msa_fp_status`, `msacsr`).
- TCG/runtime memory APIs (`cpu_ldq_*_ra`, `cpu_stq_*_ra`, `probe_write`, MMU index helpers).
- Utility/assert APIs (`g_assert_not_reached`, `GETPC`, bit/rotate helpers).

**Integration role**
- These helpers are the execution backend called by translated MSA instructions; they enforce ISA-visible FP exception/NaN/rounding behavior and vector lane semantics.
- Load/store helpers bridge guest vector element ordering with host/target endianness and page-crossing write safety.

**Risks / edge cases**
- Exception synthesis path (`DEST = ((FLOAT_SNAN... ) | c)`) is subtle; easy to regress if `update_msacsr` flags or enabled-exception checks change.
- `float16_is_zero` / `float16_is_zero_or_denormal` are hardcoded to `0` here, so denormal detection for 16-bit paths is effectively disabled in this chunk.
- `helper_msa_flog2_df` temporarily changes rounding mode and restores it; missing restore in future edits would be high-impact.
- `fmin/fmax` have manual per-lane duplicated logic; maintenance risk vs loop abstraction.
- `ensure_writable_pages` has a FIXME and probes pages coarsely; behavior is correctness-oriented but may be suboptimal.

**Study notes**
- The file uses a macro-template style to keep lane/type variants consistent; understanding one macro family unlocks most helpers.
- Trace one op end-to-end (`helper_msa_fadd_df` or `helper_msa_fmax_df`) to learn the standard control pattern.
- For memory ops, focus on “always load/store 64-bit chunks” plus post/pre byte-swap rules for `h/w` element views.

# Research: sources/virtualization-containers/qemu/target/m68k/softfloat_fpsp_tables.h

Source group: `group-036731-27231037f253`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/target/m68k/softfloat.c`
- **Purpose:** Implements M68k-specific `floatx80` math helpers and transcendental functions (log/exp/trig/hyperbolic/inverse) used to emulate 68881/68882 FPSP behavior on top of QEMU SoftFloat.
- **Important symbols/configuration:**
  - Core helpers: `propagateFloatx80NaNOneArg`, `floatx80_make_compact`, `floatx80_move`, `floatx80_getman`, `floatx80_getexp`, `floatx80_scale`.
  - Domain/error handling via `float_raise(...)` and IEEE flags (`invalid`, `divbyzero`, `inexact`), NaN/Inf/subnormal special paths.
  - Rounding control pattern: save `status->float_rounding_mode` and `status->floatx80_rounding_precision`, force `nearest_even` + `floatx80_precision_x` for polynomial/table kernels, then restore.
  - Heavy use of piecewise thresholds (`compact` hex cutoffs) to select argument reduction and approximation regimes.
  - Constants/macros: `one_exp/one_sig`, `pi_exp/piby2_exp/pi_sig`.
- **Dependencies:**
  - `softfloat.h` and `fpu/softfloat-macros.h` for `floatx80` arithmetic, pack/extract, conversions, normalization, rounding.
  - `softfloat_fpsp_tables.h` for lookup tables: `log_tbl`, `exp_tbl`, `exp2_tbl`, `pi_tbl`, `atan_tbl`, plus correction tables.
- **Integration role:** This is the numerics core for m68k FPU transcendental instruction emulation; `softfloat.h` exports these entry points for target code to call.
- **Risks/maintenance concerns:**
  - Many hard-coded coefficients/thresholds and `goto`-based control flow make correctness audits difficult.
  - Subtle dependency on table index math (`j`, `tbl_index`, `n` parity) and exact bit packing.
  - State-mutation risk: every early return inside temporary rounding mode sections must restore status correctly.
  - Frequent unconditional `float_raise(float_flag_inexact)` may differ from strict IEEE edge expectations in some paths.
- **Study notes:**
  - Read by function family: logs (`lognp1/logn/log10/log2`), exponentials (`etox/twotox/tentox/etoxm1`), trig (`tan/sin/cos`), inverse trig/hyperbolic.
  - Track one full function with a “special-case -> reduction -> polynomial -> restore status” template; most others follow the same structure.
  - Cross-check every table access against table sizes from `softfloat_fpsp_tables.h`.

### `sources/virtualization-containers/qemu/target/m68k/softfloat.h`
- **Purpose:** Public m68k softfloat interface for extended-precision helper/transcendental functions implemented in `softfloat.c`.
- **Important symbols/configuration:**
  - Declares all exported `floatx80_*` APIs (mantissa/exponent extraction, scaling/move, logs, exps, trig, inverse trig, hyperbolic).
  - Includes `fpu/softfloat.h` for `floatx80` and `float_status` types.
  - Include guard: `TARGET_M68K_SOFTFLOAT_H`.
- **Dependencies:** Pure declaration header; depends on global SoftFloat type definitions.
- **Integration role:** Contract layer between target m68k emulation code and the FPSP-derived math implementation.
- **Risks/maintenance concerns:**
  - API drift risk if `softfloat.c` signatures change without header update.
  - No inline docs per function; behavior expectations (flags/rounding/domain) must be inferred from implementation.
- **Study notes:**
  - Use this as the index of callable m68k-specific floatx80 operations.
  - Map each prototype to implementation sections in `softfloat.c` during review/testing.

### `sources/virtualization-containers/qemu/target/m68k/softfloat_fpsp_tables.h`
- **Purpose:** Stores static lookup tables and correction terms used by FPSP-derived approximations and argument reduction routines.
- **Important symbols/configuration:**
  - `log_tbl[128]`: paired values used by log kernels (`1/F`-related and `log(F)` terms).
  - `exp_tbl[64]` + `exp_tbl2[64]`: split high/low terms for `exp` reconstruction.
  - `exp2_tbl[64]` + `exp2_tbl2[64]`: base-2 exponential reconstruction terms.
  - `pi_tbl[65]` + `pi_tbl2[65]`: angle reduction components around multiples/fractions of π.
  - `atan_tbl[128]`: base atan values for segmented inverse tangent approximation.
  - Include guard: `TARGET_M68K_SOFTFLOAT_FPSP_TABLES_H`.
- **Dependencies:** Requires `floatx80`/`float32` constructors/macros (`make_floatx80_init`, `const_float32`) from SoftFloat headers.
- **Integration role:** Numerical data backbone for `softfloat.c`; approximation quality and range-reduction correctness depend directly on these constants.
- **Risks/maintenance concerns:**
  - Any accidental table edit can silently degrade accuracy or break domain behavior.
  - Indexing assumptions in `softfloat.c` must remain synchronized with table lengths/layout (especially paired entries and 64/65/128 boundaries).
- **Study notes:**
  - Treat as immutable reference data; changes need high-confidence numeric validation.
  - When debugging inaccuracies, verify table index computation first, then coefficient path selection.


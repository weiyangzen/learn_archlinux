### `svml_d_tan2_core_sse4.S` (chunk 1/2) — research notes

**Purpose**
- Implements SSE4 vectorized double-precision tangent for 2 lanes: `ENTRY(_ZGVbN2v_tan_sse4)`.
- Uses a fast main path (range reduction + rational approximation) and slower auxiliary/special-input paths for large or exceptional values.

**Important symbols/configuration**
- Entry point: `_ZGVbN2v_tan_sse4` (vector ABI symbol for 2x `double`).
- Data table offsets into `__svml_dtan_data_internal`:
  - Masks/range: `_dAbsMask`, `_dRangeVal`, `_dRShift`, `_dReductionRangeVal`.
  - Reduction constants: `_dInvPi`, `_dPI1`, `_dPI2`, `_dPI3`.
  - Polynomial coeffs: `_dP1.._dP3`, `_dQ0.._dQ3`.
  - Large-path segmented coeff table: `_dCoeffs` (indexed by reduced sector).
- Secondary table: `__svml_dtan_reduction_data_internal` (`_dPtable[2048][3][2]`) used by large-argument reduction.
- Control labels:
  - Main fast path in function body.
  - `L(AUX_BRANCH)` for out-of-main-range arguments.
  - `L(SPECIAL_VALUES_BRANCH)` + per-lane loop + `tan@PLT` fallback.
- Includes `<sysdep.h>` and uses `ENTRY/END`, CFI directives, and explicit stack frame.

**Dependencies**
- ISA: SSE4/XMM path (`mulpd`, `divpd`, `cmp*pd`, `pmuludq`, etc.).
- External scalar fallback: `tan@PLT`.
- Relies on huge static constant tables in `.rodata`.
- Depends on multiarch/vector-math wiring elsewhere for symbol dispatch/invocation.

**Integration role**
- This is a low-level backend kernel in glibc SVML multiarch (`sysdeps/x86_64/fpu/multiarch`).
- Serves as the SSE4 implementation for vector `tan` when this ISA path is selected.
- Handles mixed-lane behavior: fast SIMD for normal ranges, per-lane scalar rescue for special cases.

**Risks / caveats**
- Very high maintenance complexity: hand-written assembly + table-indexed numerics + bit tricks.
- Numerical sensitivity in range reduction and reciprocal compensation.
- Explicit comment notes denormal nuance in auxiliary reduction (“adding integer bit is wrong for denorms”), indicating subtle edge-case handling risk.
- Heavy reliance on magic offsets/constants; table corruption or offset mismatch would be catastrophic.
- Chunk is partial; full validation of table completeness and `.FLT_*` constant definitions requires chunk 2.

**Study notes**
- Main algorithm stages are clearly documented at top and mirrored in code:
  1. Sign handling and octant extraction via `2/pi` + right-shifter trick.
  2. Reduce to `[-pi/4, +pi/4]`.
  3. Evaluate P/Q rational approximation; conditionally swap P/Q by octant parity.
  4. Apply sign and lane masks.
- Lane exception handling pattern:
  - Build lane mask (`movmskpd`), branch if any lane needs auxiliary/special handling.
  - Per-lane bit test loop (`btl`) and scalar `tan@PLT` call only for flagged lanes.
- Large-argument path uses multiword integer-style products (`pmuludq`) plus compensated floating reconstruction before polynomial evaluation.

### `svml_d_tan4_core_avx2.S` (chunk `1/2`) — Research Notes

**Purpose**
- Implements the AVX2 4-lane double-precision vector tangent kernel: `_ZGVdN4v_tan_avx2`.
- Part of glibc SVML/libmvec multiarch path for high-throughput `tan()` on x86_64.

**Core flow in this chunk**
- Main fast path:
  - Extract sign, absolute value, range-reduce using `InvPi` + right-shift trick.
  - Build octant/parity bits and select tan vs cot-like rational form by swapping `P/Q`.
  - Evaluate rational approximation (`P/Q`) with FMA-heavy Horner-style chains.
  - Reapply final sign and return for normal-range inputs.
- Out-of-main-path handling:
  - `L(AUX_BRANCH)` handles large arguments via high-precision reduction using a large reduction table and multiword integer-style arithmetic (`vpmuludq` carry chains).
  - `L(SPECIAL_VALUES_BRANCH)` processes flagged lanes (NaN/Inf/etc.) by scalar fallback `call tan@PLT` lane-by-lane.
- Final blending:
  - Large-path results are blended with main-path results via mask before returning.

**Important symbols / configuration**
- Entry symbol: `_ZGVdN4v_tan_avx2`.
- Key labels: `L(AUX_BRANCH)`, `L(AUX_BRANCH_RETURN)`, `L(SPECIAL_VALUES_BRANCH)`, `L(SCALAR_MATH_CALL)`.
- Main constant block: `__svml_dtan_data_internal`.
  - Includes masks, range constants, PI splits (`_dPI1/_dPI2/_dPI3` and FMA variants), small-path polynomial coefficients (`_dP*`, `_dQ*`), and `_dCoeffs` table.
- Large reduction table: `__svml_dtan_reduction_data_internal` (`_dPtable[2048][3][2]`).
- `.FLT_17`..`.FLT_34`: bit masks, thresholds, and reconstruction constants used in auxiliary reduction/polynomial stages.

**Dependencies**
- `#include <sysdep.h>` for assembler entry/CFI macros.
- Relies on AVX2 + FMA instructions (`vfmadd*`, `vfnmadd*`, `vpmuludq`, etc.).
- External scalar fallback dependency: `tan@PLT`.

**Integration role**
- Backend kernel selected by glibc/libmvec multiarch dispatch for vector tangent on supported CPUs.
- Symbol naming follows GNU vector ABI convention (`_ZGVdN4v_*`).

**Risks / caveats**
- Very high sensitivity to table integrity and exact constants; small corruption causes large ULP regressions.
- Denormal-related comment in aux reduction path notes a potential correctness caveat (“adding integer bit is wrong for denorms”), worth verifying in surrounding logic/tests.
- Uses scalar fallback for exceptional lanes; correctness-safe but throughput drops on mixed exceptional inputs.
- AVX2 file uses FMA ops; dispatch must guarantee FMA-capable target.

**Study notes**
- Track masks carefully: octant/cot selection mask, large-argument mask, special-value lane mask.
- `imull $104` index stride corresponds to 13 doubles per `_dCoeffs` entry.
- This chunk includes full kernel logic but only part of the huge reduction table; remaining table/data continue in chunk `2/2`.

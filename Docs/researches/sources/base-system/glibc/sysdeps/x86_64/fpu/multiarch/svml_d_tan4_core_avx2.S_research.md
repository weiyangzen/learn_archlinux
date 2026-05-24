# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan4_core_avx2.S

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan4_core_avx2.S`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan4_core_avx2.S/chunk-19cdd236c24e-00001-of-00002_research.md` |
| 2 | 262144-321630 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan4_core_avx2.S/chunk-19cdd236c24e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-19cdd236c24e-00001-of-00002`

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

### Chunk 2: `chunk-19cdd236c24e-00002-of-00002`

### CHUNK Notes — [svml_d_tan4_core_avx2.S](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan4_core_avx2.S)

- **What this chunk is**
  - This chunk is a **data-only tail section**: thousands of `.quad` constants plus final object metadata directives.
  - It ends the symbol `__svml_dtan_reduction_data_internal` with:
    - `.align 32`
    - `.type __svml_dtan_reduction_data_internal, @object`
    - `.size __svml_dtan_reduction_data_internal, .-__svml_dtan_reduction_data_internal`

- **Purpose (from visible evidence)**
  - The constants are part of a large internal lookup/reduction table for AVX2 SVML double-precision tangent (`dtan`) core logic.
  - Based on file name and symbol name, this table is used for **argument reduction support** (likely high-precision bit tables used by tan range reduction).

- **Important symbols/configuration**
  - `__svml_dtan_reduction_data_internal`: the only named symbol visible in this chunk.
  - 32-byte alignment implies intended efficient SIMD/AVX2 memory access alignment.
  - Commented indices (`/* 1277 */` ... `/* 2047 */`) show this is a late slice of a larger indexed dataset.

- **Dependencies**
  - GNU assembler syntax/directives (`.quad`, `.align`, `.type`, `.size`).
  - Upstream dependencies are in other parts of the same `.S` file (or nearby SVML tan kernel files) that reference this object symbol.

- **Integration role**
  - This object is a static data backend for math kernel code in the same compilation unit.
  - Kernel routines likely load chunks of this table during tan argument reduction/polynomial setup.

- **Risks / maintenance concerns**
  - **High fragility**: any changed hex literal or ordering can silently break numerical correctness.
  - **Layout sensitivity**: alignment/size directives are part of ABI/perf expectations; accidental formatting/tool rewrites are risky.
  - **Review difficulty**: constants are non-self-describing; regressions are hard to spot without generated-source provenance or test vectors.
  - **Portability caution**: byte-level expectations assume assembler/object semantics; avoid “cleanup” edits.

- **Study notes**
  - Treat as **generated/reference data**, not hand-edited logic.
  - To understand it fully, inspect earlier in-file usage sites (loads/offset math) and generation provenance (if documented elsewhere).
  - Practical reverse-engineering path:
    1. Locate code references to `__svml_dtan_reduction_data_internal`.
    2. Map index comments to access offsets.
    3. Decode constants into mathematical meaning (e.g., fixed-point pieces, split constants) via small scripts/tests.

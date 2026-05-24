# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan2_core_sse4.S

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan2_core_sse4.S`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan2_core_sse4.S/chunk-e1cec1bc2ff7-00001-of-00002_research.md` |
| 2 | 262144-317435 | `Docs/researches/chunks/sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan2_core_sse4.S/chunk-e1cec1bc2ff7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-e1cec1bc2ff7-00001-of-00002`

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

### Chunk 2: `chunk-e1cec1bc2ff7-00002-of-00002`

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tan2_core_sse4.S` (chunk `e1cec1bc2ff7-00002-of-00002`)

- **Purpose in this chunk**: this is the data tail of the SSE4 double-precision tangent core, not executable instructions. It defines large precomputed reduction tables plus small bit-mask/scalar constants used by the tan argument-reduction path.
- **Primary symbol**: `__svml_dtan_reduction_data_internal` (ended in this chunk), followed by `.space 512` padding and many `.FLT_*` constant vectors.
- **Table characteristics**: the long `.quad` sequence (indices ~1362–2047 shown in comments) is highly structured and shift-like, consistent with generated high-precision limbs used in Payne–Hanek-style range reduction (expected for `tan` on large inputs).
- **Important constants (`.FLT_17`–`.FLT_36`)**:
  - `FLT_17`: `+Inf` bit pattern replicated in two lanes (`0x7ff00000` high word).
  - `FLT_18`: mantissa mask (`0x000fffffffffffff` pattern split into words).
  - `FLT_19`: implicit significand bit (`0x0010000000000000`).
  - `FLT_21`: sign-bit mask (`0x8000000000000000`).
  - `FLT_22`/`FLT_36`: `1.0` duplicated.
  - `FLT_28`: full `2π` (`0x401921fb54442d18`).
  - `FLT_29` + `FLT_30`: split/truncated `2π` + correction term pair.
  - `FLT_23`, `FLT_24`, `FLT_26`, `FLT_33`: threshold/epsilon-like doubles used for branch/precision control in reduction.
  - `FLT_25`, `FLT_27`, `FLT_34`, `FLT_35`, `FLT_31`, `FLT_32`: integer/bit masks for chunk extraction, sign clearing, and bit slicing.
- **Dependencies**:
  - Consumed by SSE4 tan kernel code in the same source file (likely via RIP-relative loads into XMM registers).
  - Relies on x86-64 little-endian word layout and 16-byte alignment for vector loads.
- **Integration role**:
  - Acts as the read-only numerical backbone for deterministic, high-accuracy argument reduction before polynomial/core tan evaluation.
  - Duplicated lane layout matches 128-bit SSE processing of two packed doubles.
- **Risks**:
  - Manual edits are high risk; one-bit changes can silently break accuracy in edge ranges.
  - Misalignment or section-layout changes could hurt performance or correctness if load assumptions break.
  - Constant meaning is mostly implicit by naming and bit pattern; maintainability depends on external generation logic/docs.
- **Study notes**:
  - Treat this region as generated data; verify by tracing where `__svml_dtan_reduction_data_internal` and `.FLT_*` labels are loaded in the instruction part of the file.
  - For validation work, focus on large-magnitude inputs, near-`π/2 + kπ` singular neighborhoods, and NaN/Inf/sign-bit handling paths tied to these masks.

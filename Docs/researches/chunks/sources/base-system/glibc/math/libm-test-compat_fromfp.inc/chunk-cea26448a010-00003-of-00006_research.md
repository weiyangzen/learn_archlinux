### `sources/base-system/glibc/math/libm-test-compat_fromfp.inc` (chunk `cea26448a010-00003-of-00006`)

**Purpose**
- This chunk is a dense compatibility test matrix for `fromfp`, focused on rounding behavior, domain validity, and error/errno signaling.
- It validates many numeric boundary inputs (decimal and hex floating literals), including ties and `±1 ulp` neighbors.

**Important symbols / configuration**
- `TEST_fiu_M(...)`: core test macro used repeatedly (function, input, rounding mode, width/precision-like arg, expected result, expected flags).
- Rounding mode constants: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Expected status flags: `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Special expected token: `IGNORE` for result when call is expected to be invalid.
- Width/extreme argument coverage includes small values (`0..5` etc.), `64`, and `UINT_MAX`.
- Precision-gated sections:
  - `#if MANT_DIG >= 53`
  - `#if MANT_DIG >= 64`
  These add higher-precision boundary vectors.

**Dependencies**
- Depends on libm test harness macros and flag semantics (exception/errno checking).
- Depends on FP environment constants (`FP_INT_*`) and compile-time floating-type precision (`MANT_DIG`).
- Uses standard integer limits (`UINT_MAX`) and errno-domain behavior (`EDOM`).

**Integration role**
- Acts as data-driven conformance coverage for `fromfp` in glibc math tests, especially cross-type/precision compatibility.
- This chunk is one segment of a larger include file; it contributes exhaustive edge-case validation rather than implementation logic.

**Risks / maintenance concerns**
- Extremely repetitive, hand-maintenance risk is high (copy/paste mismatches, wrong expected value/flag).
- Semantics are encoded positionally in macro args; easy to break during refactors.
- Precision-gated branches (`MANT_DIG`) can hide gaps if not built/tested across multiple FP formats.
- Chunk is partial (starts/ends mid-sequence), so full scenario completeness can’t be confirmed from this slice alone.

**Study notes**
- Main pattern: for the same input, compare all five rounding modes and multiple width arguments.
- Strong sign-symmetry coverage (`x` and `-x`) plus half/quarter boundaries (`.25/.5/.75`) and ulp-adjacent hex literals.
- Invalid-domain cases are intentionally explicit: expect `INVALID_EXCEPTION | ERRNO_EDOM` with result `IGNORE`.
- Useful approach when reviewing: verify invariants first (sign symmetry, rounding-direction consistency), then spot-check per-`MANT_DIG` expansions.

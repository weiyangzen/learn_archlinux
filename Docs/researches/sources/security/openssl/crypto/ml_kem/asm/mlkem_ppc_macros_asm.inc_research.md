# Research: sources/security/openssl/crypto/ml_kem/asm/mlkem_ppc_macros_asm.inc

Source group: `group-026891-aa56e3b6e19e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/ml_kem/asm/mlkem_intt_ppc64le.S`

**Purpose**
- PPC64LE VSX/Altivec assembly implementation of ML-KEM inverse NTT (`mlkem_inverse_ntt_ppc`) over 256 `int16` coefficients mod `q=3329`.
- Executes 7 INTT layers (len 2→128) plus final multiply by `kInverseDegree=3303`.

**Important symbols/config**
- Entry point: `mlkem_inverse_ntt_ppc`.
- Register save/restore: `SAVE_REGS`, `RESTORE_REGS` (stack frame `336` bytes; preserves GPR14-18 and VSR20-31).
- Core layer macros: `INTT_Layer{1..7}_4x`, `_intt_layer_reduce_4x`, `_intt_scalar_reduce_4x`.
- Data-layout conversion macros for small strides:
  - len=2 path: `_load_transpose_layer1` + `vmrgew/vmrgow`.
  - len=4 path: `_load_transpose_layer2` + `xxpermdi`.
- Final scaling: `scalar_mul_const_8x`, `_mul_const_reduce_2x`.
- Constants in `.rodata`: `ntt_consts`, `mlkem_intt_zetas` (pre-reordered/permuted zeta vectors for len=2/4 and broadcast layout for len>=8).

**Dependencies**
- Includes `mlkem_ppc_macros_asm.inc` for modular arithmetic primitives:
  - `zeta_scalar_mul`, `Barrett_reduce_delayed(_2x)`, `reduce_once(_4x)`.
- Depends on TOC-relative symbols (`ntt_consts`, `mlkem_intt_zetas`) and PPC64LE ELFv2 ABI conventions.

**Integration role**
- Architecture-specific acceleration backend for OpenSSL ML-KEM polynomial arithmetic.
- Pairs with forward transform (`mlkem_ntt_ppc`) and shared macro include; likely selected via platform dispatch in ML-KEM code.

**Risks / review points**
- High sensitivity to lane ordering and transpose correctness in len=2/4 paths; subtle permutation bugs would break KEM correctness.
- Manual offset reconfiguration between layers (`r10..r18`) is error-prone.
- Constant-time intent comes from vectorized fixed-flow arithmetic/macros; any future branching/memory-dependent edits would be risky.
- Minor quality issue: comment says “Layer 22. len = 4” (likely typo for Layer 2).

**Study notes**
- Trace one 128-byte block through `INTT_Layer1_4x` and `INTT_Layer2_4x` to verify curr/peer mapping.
- Cross-check zeta table ordering comments against transpose macros.
- Validate final normalization path (post-layer-7 multiply by inverse degree) against scalar reference implementation.

---

## `sources/security/openssl/crypto/ml_kem/asm/mlkem_ntt_ppc64le.S`

**Purpose**
- PPC64LE VSX/Altivec assembly implementation of forward NTT (`mlkem_ntt_ppc`) for ML-KEM.
- Executes 7 layers in forward order (len 128→2), with specialized handling for len=4 and len=2 layouts.

**Important symbols/config**
- Entry point: `mlkem_ntt_ppc`.
- Prologue/epilogue: `SAVE_REGS`, `RESTORE_REGS` identical preservation strategy to INTT file.
- Core arithmetic pipeline: `_ntt_scalar_reduce_4x`, `ntt_reduce_delayed_write`.
- Layer macros: `NTT_Layer{1..7}_4x`.
- Layout transforms:
  - len=4: `_load_transpose_layer6` + `xxpermdi` round-trip.
  - len=2: `_load_transpose_layer7` + `vmrgew/vmrgow` round-trip.
- Constants/tables: `ntt_consts`, `mlkem_ntt_zetas` (broadcast + pre-arranged patterns for small-len layers).

**Dependencies**
- Uses `mlkem_ppc_macros_asm.inc` for reduction/multiplication primitives and constants register definitions.
- TOC-relative addressing for constants/zeta tables; assumes PPC64LE ABI and VSX instruction availability.

**Integration role**
- Forward transform counterpart to inverse transform in ML-KEM polynomial pipeline.
- Shared constant-time arithmetic style and macro infrastructure with INTT implementation.

**Risks / review points**
- Correctness tightly coupled to zeta ordering and stride-specific transposes; any mismatch with table layout can silently corrupt outputs.
- Register pressure is high; scratch-vector reuse must remain consistent with include-macro assumptions.
- Constant-time properties depend on preserving branchless, data-independent control flow and memory-access pattern.

**Study notes**
- Compare `_ntt_scalar_reduce_4x` and `_intt_scalar_reduce_4x` to understand butterfly sign/order differences.
- Verify layer-by-layer offset setup (`r10..r18`) matches intended stride transitions.
- Pairwise test NTT->INTT roundtrip against known-good C reference vectors.

---

## `sources/security/openssl/crypto/ml_kem/asm/mlkem_ppc_macros_asm.inc`

**Purpose**
- Shared macro library for PPC64LE ML-KEM NTT/INTT assembly.
- Defines arithmetic constants, vector register assignments, and constant-time modular reduction/multiplication primitives.

**Important symbols/config**
- Vector constant register bindings:
  - `V_kPrime16=1`, `V_kPrime32=2`, `V_kBarrettMultiplier=3`, `V_kBarrettShift=4`, `V_kInverseDegree=5`.
- Numeric params:
  - `kPrime=3329`, `kBarrettShift=24`, `kBarrettMultiplier=5039`, `kInverseDegree=3303`.
- Core macros:
  - `reduce_once`, `reduce_once_4x` (constant-time conditional subtraction).
  - `zeta_scalar_mul` (16-bit lane multiply -> widened/interleaved 32-bit vectors).
  - `Barrett_reduce_delayed`, `Barrett_reduce`, `Barrett_reduce_delayed_2x`.

**Dependencies**
- Consumed by both assembly translation units (`mlkem_ntt_ppc64le.S`, `mlkem_intt_ppc64le.S`).
- Assumes callers preload constant vectors into designated registers and respect scratch register usage (e.g., v6/v7/v10+).

**Integration role**
- Centralizes modular arithmetic semantics so forward/inverse kernels share identical reduction behavior and timing model.
- Reduces duplication and keeps parameter changes (e.g., constants) localized.

**Risks / review points**
- Macro scratch register clobbers are implicit; caller misuse can cause hard-to-debug corruption.
- `Barrett_reduce_delayed` intentionally postpones final `reduce_once`; callers must always complete reduction before storing/next-stage assumptions.
- Any change to constant bindings/register assignments requires synchronized updates in all dependent assembly macros.

**Study notes**
- Treat this include as the arithmetic contract: verify every call site satisfies input-range assumptions documented in Barrett comments.
- Map each macro’s clobber set while reading layer code to ensure no accidental live-value overlap.


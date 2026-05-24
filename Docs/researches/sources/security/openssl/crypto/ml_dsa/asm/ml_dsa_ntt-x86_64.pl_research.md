# Research: sources/security/openssl/crypto/ml_dsa/asm/ml_dsa_ntt-x86_64.pl

Source group: `group-026889-3381cdc483db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/ml_dsa/asm/ml_dsa_ntt-x86_64.pl`

### Purpose
Perl perlasm generator for x86_64 ML-DSA AVX2 routines. It emits assembly for:
- AVX2 capability probe (`ml_dsa_ntt_avx2_capable`)
- NTT-domain pointwise multiply (`ml_dsa_poly_ntt_mult_avx2`)
- Forward NTT (`ml_dsa_poly_ntt_avx2`)
- Inverse NTT (`ml_dsa_poly_ntt_inverse_avx2`)
- Windows SEH/unwind metadata on Win64
- Non-AVX2 fallback stubs (capability returns 0; ops `ud2` trap)

### Important Symbols / Configuration
- Constants:
  - `ML_DSA_Q = 8380417`
  - `ML_DSA_Q_NEG_INV = 4236238847` (`-Q^{-1} mod 2^32`)
  - `inverse_degree_montgomery = 41978` (final INTT scaling factor)
- AVX2 detection gates:
  - GNU as version check (`>= 2.22`)
  - NASM check on Win64 (`>= 2.10`)
  - clang/LLVM check (`>= 3.3`)
- Core codegen helpers:
  - `multiply_mod_Q(...)`: vector Montgomery multiplication + final reduction
  - `ntt_butterfly(...)`, `intt_butterfly(...)`
  - Stage blocks: `ntt_levels0to2`, `ntt_levels3to7`, `intt_levels0to4`, `intt_levels5to7`
- Data tables:
  - `zetas_inverse` (reordered inverse twiddles for INTT)
  - `idx_even`, `idx_odd` shuffle indices
  - read-only constants `ml_dsa_q`, `ml_dsa_q_neg_inv`, `ml_dsa_inverse_degree_montgomery`

### Dependencies
- Build-time:
  - Perl + OpenSSL perlasm translator (`x86_64-xlate.pl`)
  - Toolchain executables via `$ENV{CC}` and optionally `nasm`
- Runtime/generated assembly:
  - `OPENSSL_ia32cap_P` capability bitmap
  - AVX2 ISA availability on target CPU/ABI compliance

### Integration Role
Performance backend for ML-DSA polynomial arithmetic, intended to stay mathematically aligned with `ml_dsa_ntt.c` while accelerating NTT/INTT and pointwise multiply. It is a drop-in optimized path selected through capability checks; fallback path exists for unsupported assemblers/targets.

### Risks
- **Correctness coupling risk:** zeta ordering and stage mapping must exactly match C reference and table semantics.
- **Reduction edge risk:** Montgomery + final subtraction logic assumes bounded intermediates; any lane-layout bug can silently corrupt coefficients.
- **Portability/build risk:** toolchain-version heuristics may mis-detect AVX2 assembler capability.
- **ABI risk on Win64:** manual register save/restore + custom SEH metadata is fragile if prologue/epilogue layout changes.
- **Fallback behavior risk:** non-AVX2 op entry points intentionally trap (`ud2`), so dispatch must be airtight.

### Study Notes
- Read this as a **code generator**, not static asm; inspect emitted output to debug final instruction layout.
- Follow data-lane transforms across levels (especially levels 5–7) to understand shuffle/permutation strategy.
- INTT uses a **separate reordered zeta table** to reduce permutation overhead; this is a key optimization choice.
- Validate against scalar/C path with randomized vectors and boundary coefficients (`0`, `Q-1`, near `2Q`).


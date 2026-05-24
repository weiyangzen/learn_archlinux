## `sources/security/openssl/crypto/modes/asm/aes-gcm-armv8_64.pl` (CHUNK `chunk-0e46938b27ab-00001-of-00002`)

**Purpose**
- Perl-based code generator that emits highly optimized AArch64 assembly for AES-GCM.
- Implements encrypt/decrypt kernel entry points for AES-128/192/256, combining CTR-mode AES and GHASH in a pipelined 4-block loop.
- Targets ARMv8 Crypto extensions (`AESE/AESMC/PMULL`) with explicit scheduling for throughput and register pressure.

**Important symbols and structure**
- Generator/bootstrap: `$xlate` resolution to `arm-xlate.pl`, `open OUT | "$^X" $xlate ...`.
- ABI argument aliases:
  - `x0` input ptr, `x1` bit length, `x2` output ptr, `x3` Xi/current tag, `x16` counter ptr, `x8` key schedule ptr.
- Exported kernels visible in this chunk:
  - `aes_gcm_enc_128_kernel`, `aes_gcm_dec_128_kernel`
  - `aes_gcm_enc_192_kernel`, `aes_gcm_dec_192_kernel`
  - `aes_gcm_enc_256_kernel`
  - `aes_gcm_dec_256_kernel` starts but is truncated by chunk boundary.
- Core dataflow blocks are explicitly documented and reflected in labels:
  - `*_main_loop`, `*_prepretail`, `*_tail`, `*_blocks_more_than_*`, `*_blocks_less_than_1`.
- GHASH math:
  - Karatsuba-style PMULL decomposition (`acc_h/acc_m/acc_l`) plus modulo reduction with constant derived from `0xc2<<56`.
- Endianness handling:
  - Many `#ifdef __AARCH64EB__` paths with `rev/ror` differences.
- Defensive entry behavior:
  - `cbz x1, ..._ret` early returns for empty input.

**Dependencies / required environment**
- Build-time translator script: `arm-xlate.pl` (OpenSSL perlasm pipeline).
- Header: `arch/arm_arch.h` and `AARCH64_VALID_CALL_TARGET`.
- CPU features: ARMv8 + Crypto (AES + PMULL).
- Correctly prepared key schedule and GHASH precomputed powers in `current_tag` region (e.g., loads at offsets `#32/#64/#80/#112`).

**Integration role**
- This is a low-level hot path under OpenSSL modes for GCM on ARM64.
- Consumed by higher-level EVP/cipher plumbing; these kernels update ciphertext/plaintext, GHASH state (`Xi`), and counter state in place.
- Enc/dec symmetry is preserved while GHASH input differs appropriately (ciphertext-path hashing in decrypt path).

**Risks and maintenance concerns**
- Extremely high complexity and heavy register reuse; small edits can silently break correctness.
- Tail/partial-block logic is branchy and fragile (masking + merge with existing output bytes).
- Endianness-specific code paths are easy to regress.
- Security-sensitive arithmetic/state updates rely on exact instruction ordering and bit layout; review burden is high.
- Chunk is incomplete (cuts inside `aes_gcm_dec_256_kernel`), so full control-flow/correctness cannot be concluded from this chunk alone.

**Study notes**
- Treat this as generated-assembly source, not ordinary Perl business logic.
- Read by function family (128/192/256), then compare enc vs dec tail handling.
- Verify invariants while studying:
  - Counter increment/write-back correctness (`[$counter,#12]` updates).
  - GHASH accumulator lifecycle (`acc_*`) across main loop → tail.
  - Final partial-block mask/merge behavior.
- Next step: inspect chunk `00002-of-00002` to complete `aes_gcm_dec_256_kernel` and confirm file epilogue/output emission.

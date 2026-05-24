# Research: sources/security/openssl/crypto/modes/asm/aes-gcm-armv8_64.pl

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/crypto/modes/asm/aes-gcm-armv8_64.pl`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/crypto/modes/asm/aes-gcm-armv8_64.pl/chunk-0e46938b27ab-00001-of-00002_research.md` |
| 2 | 262144-287819 | `Docs/researches/chunks/sources/security/openssl/crypto/modes/asm/aes-gcm-armv8_64.pl/chunk-0e46938b27ab-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0e46938b27ab-00001-of-00002`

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

### Chunk 2: `chunk-0e46938b27ab-00002-of-00002`

## CHUNK Notes — `sources/security/openssl/crypto/modes/asm/aes-gcm-armv8_64.pl` (chunk-0e46938b27ab-00002-of-00002)

### Purpose
This chunk contains the end of the generated ARMv8 AES-GCM decrypt kernel (`aes_gcm_dec_256_kernel`) plus the Perl-side emission logic that rewrites `$code` for 64-bit vs 32-bit assembler syntaxes.  
It finalizes:
- AES-CTR decryption rounds for trailing blocks
- GHASH accumulation/reduction (`pmull/pmull2`, Karatsuba-style combine)
- Partial-block masking and safe tail writeback
- Tag state update and counter persistence

### Important symbols / configuration
- Labels: `.L256_dec_prepretail`, `.L256_dec_tail`, `.L256_dec_blocks_more_than_{1,2,3}`, `.L256_dec_blocks_less_than_1`, `.L256_dec_ret`.
- Core state vectors: `$acc_l/$acc_m/$acc_h` and byte aliases (`$acc_lb/$acc_mb/$acc_hb`) for GHASH.
- Hash subkeys/powers: `$h1..$h4`, `$h12k`, `$h34k`.
- Counter handling: `$rctr32w`, `$ctr32w`, `$ctr96_*`, storeback to `[$counter,#12]`.
- Endianness guards: `#ifdef __AARCH64EB__` with `rev`.
- Reduction constant: `0xc2` shifted into polynomial reduction lane.
- Perl backend helpers:
  - `unvmov` for AArch64 lane insert form
  - `unvdup32`/`unvpmullp64` for ARMv7-compatible lowering
  - text rewrites for register naming, comments, branch/return mnemonics, endian macro names

### Dependencies
- ARMv8 crypto/PMULL instruction support in assembled output.
- OpenSSL perlasm pipeline (`$code`, `$flavour`) and assembler compatibility shims.
- Calling context provides key schedule (`$rk*`), GHASH tables (`$h*`), pointers/counters/tag buffers.

### Integration role
This is the kernel epilogue and codegen tail:
- Completes decrypt+GHASH for full and partial final blocks.
- Writes plaintext while preserving untouched bytes in last partial block.
- Emits updated GHASH/tag state and counter for higher-level GCM flow.
- Ends by printing converted assembly text depending on target flavour.

### Risks / review hotspots
- Tail-path correctness is fragile: block-count branching and mask logic must match byte-exact semantics.
- Endianness conversions are scattered; EB/LE mismatches could silently corrupt output/tag.
- Perl rewrite rules are regex-heavy; assembler syntax drift can break generated code unexpectedly.
- High optimization/hand-tuned interleaving raises maintenance and audit difficulty.

### Study notes
- Trace only tail labels first (`.L256_dec_tail` onward) to understand partial-block behavior.
- Verify GHASH finalize sequence: accumulate (`acc_*`) -> Karatsuba tidy (`acc_l ^ acc_h`) -> modular fold with `0xc2`.
- For portability, inspect how 64-bit output differs from 32-bit rewrite path (`unvpmullp64` in particular).

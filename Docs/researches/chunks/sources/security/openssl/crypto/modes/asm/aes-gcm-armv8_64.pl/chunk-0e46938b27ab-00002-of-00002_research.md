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

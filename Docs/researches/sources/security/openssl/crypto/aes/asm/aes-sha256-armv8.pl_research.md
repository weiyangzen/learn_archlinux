# Research: sources/security/openssl/crypto/aes/asm/aes-sha256-armv8.pl

Source group: `group-026811-5a9799b6dec0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/aes/asm/aes-sha256-armv8.pl`

**Purpose**
- Perl code-generator that emits AArch64 assembly for combined IPsec-oriented primitives:
  - `asm_aescbc_sha256_hmac` (AES-CBC encrypt + HMAC-SHA256)
  - `asm_sha256_hmac_aescbc_dec` (HMAC-SHA256 + AES-CBC decrypt)
- Focuses on instruction-level interleaving of AES and SHA work for throughput.

**Important symbols/config**
- Struct offsets: `CIPHER_KEY`, `CIPHER_KEY_ROUNDS`, `CIPHER_IV`, `HMAC_IKEYPAD`, `HMAC_OKEYPAD`.
- Helper emitters: `aes192_aes256_handle`, `aes192_aes256_dec_handle` for AES-128/192/256 round-tail handling.
- Constants: `.Lrcon` (SHA-256 K table), `.Linit_sha_state`.
- Path split by size:
  - Encrypt short path for `<12` AES blocks.
  - Decrypt short path for `<16` AES blocks.

**Dependencies & integration role**
- Depends on `arm-xlate.pl` and `arch/arm_arch.h`.
- Uses `AARCH64_VALID_CALL_TARGET` and ARMv8 crypto instructions (`aese/aesd`, `sha256*`).
- Integrated as architecture-specific OpenSSL backend for ARMv8 + crypto extensions.

**Risks**
- Extremely large, duplicated hand-scheduled blocks are hard to review/modify safely.
- Strict input assumptions are documented (`clen` multiple of 16, `dlen` constraints) but enforcement is external.
- Correctness is sensitive to register lifetimes and pointer rewind logic in 192/256-bit key branches.

**Study notes**
- Read helper emitters first, then trace one “main loop” and one “short case” end-to-end.
- Verify how `dlen - clen` tail hashing/padding is constructed (several labels around `post_*` paths).

---

## `sources/security/openssl/crypto/aes/asm/aes-sha512-armv8.pl`

**Purpose**
- Perl generator for AArch64 combined AES-CBC + HMAC-SHA512 primitives:
  - `asm_aescbc_sha512_hmac`
  - `asm_sha512_hmac_aescbc_dec`
- Optimizes by interleaving AES rounds and SHA-512 rounds.

**Important symbols/config**
- Same `CIPH_DIGEST` offset macros as SHA-256 file.
- AES emit helpers: `aes_block_9_rounds`, `aes_block_last_rounds`, and decrypt variants.
- SHA helper: `sha512_block()` emits full SHA-512 compression rounds with message schedule updates.
- `.LK512` contains all SHA-512 round constants.
- Custom opcode lowering: `unsha512()` converts `sha512*` mnemonics into `.inst` encodings.

**Dependencies & integration role**
- Depends on `arm-xlate.pl`, `arch/arm_arch.h`.
- Uses ARMv8 AES/SHA instructions and raw instruction encoding fallback for assembler compatibility.
- Provides ARMv8 SHA-512 path in OpenSSL when supported by toolchain/CPU.

**Risks**
- Very high complexity from manually interleaved AES/SHA pipeline and many branch variants.
- Raw `.inst` opcode path is powerful but increases portability/debug burden if encodings or assembler expectations drift.
- Multiple short/partial tail paths increase edge-case risk around final block padding and length encoding.

**Study notes**
- Start from `sha512_block()` to understand state/register rotation, then inspect one encrypt loop iteration.
- Compare encrypt/decrypt tail handling to ensure padding/length semantics stay aligned.

---

## `sources/security/openssl/crypto/aes/asm/aes-sparcv9.pl`

**Purpose**
- Perl-generated SPARCv9 assembly for AES block encrypt/decrypt (`AES_encrypt`, `AES_decrypt`) with alignment-aware wrappers.
- Table-based implementation tuned for UltraSPARC-era cores.

**Important symbols/config**
- Large static tables: `AES_Te`, `AES_Td` plus appended S-box byte tables.
- Core routines: `_sparcv9_AES_encrypt`, `_sparcv9_AES_decrypt`; public wrappers handle aligned vs unaligned I/O.
- Register alias map (`$acc*`, `$t*`, `$s*`) and stack frame constants (`STACK_FRAME`, `STACK_BIAS`).
- Final post-pass removes `fmovs` “FP nop” scheduling instructions for Niagara behavior.

**Dependencies & integration role**
- Depends on `arch/sparc_arch.h` and SPARC assembler conventions.
- Provides SPARC-specific AES backend for OpenSSL builds targeting sparcv9.

**Risks**
- Table-based AES is not strictly constant-time; comments mention mitigations, but cache-timing exposure remains a concern.
- Microarchitecture-specific scheduling assumptions can age poorly across SPARC variants.
- Regex-based deletion of `fmovs` nops is simple but broad; maintainers must ensure no functional FP moves are ever introduced.

**Study notes**
- Use comments at top as design intent: cache-timing mitigation and L2-oriented scheduling.
- Trace wrapper flow (`AES_encrypt/decrypt`) to understand alignment handling before diving into core loops.


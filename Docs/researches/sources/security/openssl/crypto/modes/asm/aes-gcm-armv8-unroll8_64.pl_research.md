# Research: sources/security/openssl/crypto/modes/asm/aes-gcm-armv8-unroll8_64.pl

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/crypto/modes/asm/aes-gcm-armv8-unroll8_64.pl`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/crypto/modes/asm/aes-gcm-armv8-unroll8_64.pl/chunk-ca2142646a10-00001-of-00002_research.md` |
| 2 | 262144-325261 | `Docs/researches/chunks/sources/security/openssl/crypto/modes/asm/aes-gcm-armv8-unroll8_64.pl/chunk-ca2142646a10-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ca2142646a10-00001-of-00002`

## `sources/security/openssl/crypto/modes/asm/aes-gcm-armv8-unroll8_64.pl` (Chunk `00001/00002`)  

- **Purpose**
  - Perl perlasm generator for highly optimized AArch64 AES-GCM kernels using 8-block unrolling and interleaved AES-CTR + GHASH.
  - Emits assembly only for 64-bit Arm with crypto instructions (`die "only for 64 bit"`; `.arch armv8-a+crypto` under `__ARM_MAX_ARCH__>=8`).

- **What this chunk contains**
  - File prologue with algorithm/scheduling rationale (PRE/CTR/AES/GHASH/MODULO pipeline).
  - Full/near-full codegen for `enc/dec` kernels for AES-128 and AES-192.
  - Start of AES-256 kernel codegen (chunk ends mid-function).

- **Important symbols/configuration**
  - Build plumbing: `$xlate` (`arm-xlate.pl`) and `open OUT, "| $^X $xlate ..."` for assembler emission.
  - Exported function names observed:
    - `unroll8_eor3_aes_gcm_enc_128_kernel`
    - `unroll8_eor3_aes_gcm_dec_128_kernel`
    - `unroll8_eor3_aes_gcm_enc_192_kernel`
    - `unroll8_eor3_aes_gcm_dec_192_kernel`
    - `unroll8_eor3_aes_gcm_enc_256_kernel` (partial in this chunk)
  - ABI pattern (in comments and register aliases): input ptr, bit length, output ptr, GHASH state/tag ptr (`Xi/current_tag`), counter (`ivec`), AES key schedule ptr.
  - GHASH reduction constant loaded from stack: `0xc200000000000000` (reflected-domain reduction flow).
  - Heavy use of `AESE/AESMC`, `PMULL/PMULL2`, `EOR3`, `REV32/REV64`, `TRN`, `EXT`, `BIF`.

- **Dependencies**
  - Perl + OpenSSL perlasm translator (`arm-xlate.pl`).
  - Armv8 crypto ISA support for AES/PMULL; code also uses `EOR3`, so runtime dispatch must ensure CPU support.
  - `arch/arm_arch.h` for `AARCH64_VALID_CALL_TARGET` and arch guards.

- **Integration role**
  - Backend implementation file in OpenSSL’s asm path for fast AES-GCM on Arm64.
  - Kernels update ciphertext/plaintext, GHASH accumulator (`Xi`), and increment/store counter (`ivec`) in-place.
  - Returns processed byte length (`x0`) and handles zero-length fast return.

- **Risks / review focus**
  - Extremely high complexity and register pressure; correctness is sensitive to instruction ordering and alias reuse.
  - Tail/partial-block logic is branchy and subtle (mask generation + `BIF` merge); high-value area for regression tests.
  - GHASH uses precomputed powers loaded from fixed offsets off `current_tag`; caller layout contract must stay exact.
  - Portability risk on assemblers/CPUs lacking `EOR3` handling unless gated by higher-level capability checks.

- **Study notes**
  - The top comment is a useful mental model: each loop overlaps counter generation, AES rounds, GHASH multiply-accumulate, then modulo reduction.
  - 128/192/256 variants are structurally similar but differ in AES round/key-load schedule (`rk10..rk14` usage grows with key size).
  - This is generated code; safest edits are in perlasm source with side-by-side disassembly/perf/correctness validation across all key sizes and tail lengths.

### Chunk 2: `chunk-ca2142646a10-00002-of-00002`

### CHUNK Notes — `sources/security/openssl/crypto/modes/asm/aes-gcm-armv8-unroll8_64.pl` (chunk-ca2142646a10-00002-of-00002)

**Purpose**
- This chunk covers:
  - The end of `unroll8_eor3_aes_gcm_enc_256_kernel` (final block/tail GHASH + reduction + state writeback).
  - Most of `unroll8_eor3_aes_gcm_dec_256_kernel` (setup, 8-block pipelined main loop, pre-tail/tail paths, partial-block handling, GHASH finalize).
  - The Perl codegen epilogue that rewrites mnemonics (`eor3`/`rax1`/`xar`/`bcax`) into `.inst` encodings and normalizes syntax.

**Important symbols / configuration**
- Exported kernels:
  - `unroll8_eor3_aes_gcm_enc_256_kernel`
  - `unroll8_eor3_aes_gcm_dec_256_kernel`
- Key control-flow labels (decrypt): `.L256_dec_main_loop`, `.L256_dec_prepretail`, `.L256_dec_tail`, `.L256_dec_blocks_more_than_N`, `.L256_dec_blocks_less_than_1`, `.L256_dec_ret`.
- GHASH state registers: `acc_lb`, `acc_mb`, `acc_hb` (Karatsuba split); reduction uses modulo constant `0xc200000000000000`.
- Precomputed hash key table loads via `current_tag` offsets (`h1..h8`, `h12k`, `h34k`, `h56k`, `h78k`).
- Counter pipeline: `ctr0..ctr7`, `rtmp_ctr`, increment vector `rctr_inc` (`0x0000000100000000` lane pattern after byte-order handling).
- Tail masking for partial final block uses computed bit mask (`temp0_x..temp3_x`) + `bif` merge with existing output bytes.

**Dependencies**
- Requires ARMv8 crypto/PMULL path: heavy use of `aese`, `aesmc`, `pmull`, `pmull2`, `eor3`, lane ops (`ext`, `trn1`, `trn2`, `rev32`, `rev64`).
- Assumes AES-256 expanded round keys at fixed offsets (`rk0..rk14` from `$cc`).
- Depends on Perl emitter pipeline (`$code` assembly template + regex transforms) for assembler compatibility.

**Integration role**
- This is the hot-path backend for AES-GCM-256 on AArch64 in OpenSSL-like mode code.
- It performs CTR-mode AES and GHASH in an interleaved 8-way unrolled schedule, updates:
  - plaintext/ciphertext buffers,
  - running GHASH tag (`Xi` / `current_tag`),
  - updated IV/counter block.
- Returns processed byte length (`x0`) or zero for empty input.

**Risks / review focus**
- Tail logic is very branch-dense; high risk of off-by-one mistakes around thresholds (`>112`, `>96`, ... `>16`) and `bit_length % 128` handling.
- Partial-block path writes merged output via `bif`; correctness depends on mask polarity and endianness transforms (`rev32`/`rev64`).
- GHASH reduction sequencing (`acc_h/m/l` fold) is performance-tuned and brittle; small reorder errors would silently corrupt tags.
- Inline `.inst` generation for `eor3` family can hide assembler portability issues if opcode mapping or register parsing changes.

**Study notes**
- To understand quickly, trace one iteration in this order: counter generation → AES rounds → XOR with input/output → GHASH accumulate (`h8..h1`) → modular reduction.
- Map table offsets once (`hN`/`hNk`) and keep a register-role cheat sheet; otherwise flow is hard to follow.
- Validate tail paths with targeted vectors: lengths around 1..16 bytes and boundaries near 16, 32, …, 128 bytes.

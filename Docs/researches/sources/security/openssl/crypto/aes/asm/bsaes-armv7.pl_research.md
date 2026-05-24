# Research: sources/security/openssl/crypto/aes/asm/bsaes-armv7.pl

Source group: `group-026815-b392e5da1ee3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/aes/asm/aesv8-armx.pl`

**Purpose**  
Generates ARM AES/NEON assembly for both AArch64 and AArch32 (ARMv7 syntax path), covering key schedule plus ECB/CBC/CTR/XTS data paths with heavy unrolling/interleaving tuned for ARMv8 crypto instructions.

**Important symbols/configuration**  
- Perl front-end args: `$flavour`, `$output`; pipes through `arm-xlate.pl`.
- Guard: `#if __ARM_MAX_ARCH__>=7`.
- Exported routines include:  
  `aes_v8_set_encrypt_key`, `aes_v8_set_decrypt_key`, `aes_v8_encrypt`, `aes_v8_decrypt`, `aes_v8_ecb_encrypt`, `aes_v8_cbc_encrypt`, `aes_v8_ctr32_encrypt_blocks`, `aes_v8_ctr32_encrypt_blocks_unroll12_eor3`, `aes_v8_xts_encrypt`, `aes_v8_xts_decrypt`.
- Local constants: `.Lrcon` (RCON/mask table for key expansion).
- AArch64 post-pass rewrites mnemonics and emits `.inst` for ops like `eor3`; AArch32 path byte-encodes AES opcodes for old assemblers.

**Dependencies**  
- `arch/arm_arch.h` macros (`AARCH64_VALID_CALL_TARGET`, LR signing/validation helpers).
- `arm-xlate.pl` perlasm translator.
- Relies on AES key structure layout (`rounds` read at offset `#240`).

**Integration role**  
Primary accelerated AES backend when ARMv8 crypto extensions are available; provides high-throughput mode implementations and key expansion used by EVP/cipher layer dispatch.

**Risks / maintenance hotspots**  
- Very high control-flow complexity (many tail paths, 3x/5x/12x loops, mixed 32/64 handling).
- ABI/security correctness is fragile around prologue/epilogue, pointer-auth/link-register handling, and endianness branches.
- Small changes can silently break one flavour only (AArch32 translator path especially).

**Study notes**  
Trace in this order: `set_encrypt_key`/`set_decrypt_key` -> `*_crypt` single-block -> `ecb/cbc/ctr/xts` multi-block unrolled paths -> final 32/64 translation loops.


## FILE: `sources/security/openssl/crypto/aes/asm/bsaes-armv7.pl`

**Purpose**  
Perl-generated bit-sliced AES (software AES using NEON logic) for ARMv7, plus CBC/CTR/XTS wrappers. Used where hardware AES instructions are unavailable or for specific mode implementations.

**Important symbols/configuration**  
- Internal primitives: `_bsaes_encrypt8`, `_bsaes_decrypt8`, `_bsaes_key_convert`.
- Public entry points:  
  `ossl_bsaes_cbc_encrypt`, `ossl_bsaes_ctr32_encrypt_blocks`, `ossl_bsaes_xts_encrypt`, `ossl_bsaes_xts_decrypt`.
- Core math helpers: `Sbox`, `InvSbox`, `Inv_GF256`, `MixColumns`, `InvMixColumns`, `bitslice`, `swapmove`.
- Build switches: `__KERNEL__`, `BSAES_ASM_EXTENDED_KEY`, `XTS_CHAIN_TWEAK`, Thumb/ARM mode handling.
- Constant table `_bsaes_const` holds ShiftRows/InvShiftRows permutations and related masks.

**Dependencies**  
- `arm-xlate.pl` when flavour is set.
- `arch/arm_arch.h` in non-kernel build.
- External C/asm symbols: `AES_cbc_encrypt`, `AES_encrypt`, `AES_decrypt`.

**Integration role**  
Alternative AES implementation for ARMv7 NEON, with mode-specific batching (8-block core) and fallback to scalar AES for short inputs.

**Risks / maintenance hotspots**  
- Macro-generated algebraic bit-slice code is difficult to verify; high risk of regression from small edits.
- Multiple ABI paths (kernel/user, thumb/arm, extended-key caching) increase test matrix.
- Sensitive stack/key-schedule zeroization and temporary buffer handling paths.

**Study notes**  
Start from `_bsaes_encrypt8/_decrypt8` dataflow, then `_bsaes_key_convert`, then mode wrappers to see batching/tail/fallback behavior and key-schedule lifecycle.


## FILE: `sources/security/openssl/crypto/aes/asm/bsaes-armv8.pl`

**Purpose**  
AArch64 bit-sliced AES backend; Perl file is a thin wrapper that emits a large hand-scheduled assembly blob from `__DATA__`. It is a translation of the ARMv7 bsaes design.

**Important symbols/configuration**  
- Perl layer only: parse args, locate `arm-xlate.pl`, print `data()`.
- Assembly exports:  
  `_bsaes_encrypt8`, `_bsaes_decrypt8`, `_bsaes_key_convert`,  
  `ossl_bsaes_cbc_encrypt`, `ossl_bsaes_ctr32_encrypt_blocks`, `ossl_bsaes_xts_encrypt`, `ossl_bsaes_xts_decrypt`.
- Constants object `_bsaes_consts` (ShiftRows/InvShiftRows/tweak helpers).
- Uses `AARCH64_VALID_CALL_TARGET`; includes short-input fallbacks to `AES_*`.

**Dependencies**  
- `arch/arm_arch.h`.
- `arm-xlate.pl`.
- External `AES_cbc_encrypt`, `AES_encrypt`, `AES_decrypt`.

**Integration role**  
AArch64 software/bit-sliced AES path for CBC/CTR/XTS with block batching, key conversion, and key-schedule zeroization, complementing hardware-AES paths.

**Risks / maintenance hotspots**  
- Hand-scheduled monolithic assembly: performance-tuned but hard to safely modify.
- Many tail-case branches for short/partial block handling (especially XTS steal logic).
- Requires careful ABI/state preservation across calls to `AES_encrypt/decrypt`.

**Study notes**  
Because Perl is just a carrier, focus directly on assembly sections: constants -> `_bsaes_key_convert` -> 8-block cores -> mode wrappers and fallback/steal paths.


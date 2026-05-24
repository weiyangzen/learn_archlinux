# Research: sources/security/gnutls/lib/accelerated/aarch64/elf/ghash-aarch64.s

Source group: `group-026635-02099fc56ce8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/lib/accelerated/aarch64/elf/aes-aarch64.s`
- Purpose: ARMv8 Crypto Extension AES implementation set for key setup and block/mode operations (ECB, CBC, CTR32, XTS), including encrypt/decrypt and expanded-key generation.
- Important symbols/config:
- `aes_v8_set_encrypt_key`, `aes_v8_set_decrypt_key`, `aes_v8_encrypt`, `aes_v8_decrypt`
- `aes_v8_ecb_encrypt`, `aes_v8_cbc_encrypt`, `aes_v8_ctr32_encrypt_blocks`, `aes_v8_xts_encrypt`, `aes_v8_xts_decrypt`
- `.Lrcon` constant table for key schedule; round count is stored in key schedule at offset `#240`.
- `.arch armv8-a+crypto`; relies on `aese/aesd/aesmc/aesimc`.
- Dependencies: AArch64 + AES instructions, ABI-consistent key-schedule layout expected by callers, and mode-specific IV/tweak/counter buffers.
- Integration role: Core accelerated AES backend used by higher-level GnuTLS cipher/mode code; this file provides most block-mode “hot paths” on AArch64.
- Risks:
- Very high control-flow complexity (especially ECB/CBC multi-block and XTS ciphertext-stealing tails) makes regression risk high.
- Tight coupling to key schedule format (`rounds @ +240`) can break if struct layout changes.
- `ctr32` uses 32-bit counter lane logic; overflow/nonce policy is external and must be enforced by caller.
- Study notes: Validate per-mode tail handling and in-place buffer semantics with focused vector tests (single-block, odd block counts, partial XTS tail, near-counter-wrap).

## `sources/security/gnutls/lib/accelerated/aarch64/elf/ghash-aarch64.s`
- Purpose: GHASH/GCM finite-field multiply implementation using PMULL, including table precompute (`gcm_init_v8`) and runtime update paths (`gcm_gmult_v8`, `gcm_ghash_v8`, `gcm_ghash_v8_4x`).
- Important symbols/config:
- `gcm_init_v8` precomputes multiples/powers of `H` into a table.
- `gcm_gmult_v8` multiplies current GHASH state by `H`.
- `gcm_ghash_v8` generic hash update; `gcm_ghash_v8_4x` optimized 4-way path for larger inputs.
- Uses `movi ... #0xe1` reduction constant for GF(2^128) polynomial reduction.
- Dependencies: ARMv8 polynomial multiply (`pmull/pmull2`), table layout contract between init and hash routines, and GHASH state endianness conversions (`rev64`, `ext` patterns).
- Integration role: Authentication primitive for AES-GCM acceleration on AArch64.
- Risks:
- Endianness handling is subtle and easy to break if caller/state/table conventions change.
- Multiple paths (1x vs 4x, tail handling) require strict equivalence testing.
- Assumes block-oriented input usage; boundary/length correctness is caller-sensitive.
- Study notes: Cross-check against known GHASH vectors and verify identical tags across `gcm_ghash_v8` and `gcm_ghash_v8_4x` for mixed-size inputs.

## `sources/security/gnutls/lib/accelerated/aarch64/elf/sha1-armv8.s`
- Purpose: SHA-1 compression function backend with runtime dispatch between scalar fallback and ARMv8 SHA1-extension path.
- Important symbols/config:
- Public entry `sha1_block_data_order`; checks `_gnutls_arm_cpuid_s` bit `1<<3` and branches to `.Lv8_entry` (`sha1_block_armv8`) if available.
- Scalar path is heavily unrolled integer implementation of 80 SHA-1 rounds.
- `.Lconst` contains SHA-1 round constants (`5a827999`, `6ed9eba1`, `8f1bbcdc`, `ca62c1d6`).
- Hardware path uses vector state and `.inst` encodings for SHA1-specific instructions.
- Dependencies: Hidden global `_gnutls_arm_cpuid_s` from GnuTLS CPU detection; ARMv8 SHA extension support for fast path.
- Integration role: Digest block transform used by GnuTLS SHA-1 hash/HMAC code on AArch64.
- Risks:
- Dispatch-bit mismatch can cause illegal instruction on unsupported CPUs.
- `.inst` opcodes reduce readability and increase maintenance burden.
- Dual-path correctness drift risk (scalar vs hw).
- Study notes: Ensure both paths produce identical intermediate state for multi-block inputs; test cpuid-forced path selection.

## `sources/security/gnutls/lib/accelerated/aarch64/elf/sha256-armv8.s`
- Purpose: SHA-256 compression backend with three execution paths: ARMv8 SHA2 instructions, NEON-assisted fallback, and scalar fallback.
- Important symbols/config:
- Entry `sha256_block_data_order` checks `_gnutls_arm_cpuid_s` bits:
- `1<<4` → `sha256_block_armv8` (SHA2 hw instructions).
- else `1<<0` → `sha256_block_neon`.
- else scalar unrolled path.
- `.LK256` table holds 64 SHA-256 round constants (+ terminal zero used by loop logic in NEON path).
- Hardware path uses `.inst` opcodes for SHA2 round/message instructions.
- Dependencies: CPU feature detection, NEON availability for middle path, shared constant/table conventions across paths.
- Integration role: Primary SHA-256 block transform for hash/HMAC/TLS transcript operations on AArch64.
- Risks:
- Three independent implementations increase divergence/regression surface.
- Complex stack/message-schedule handling in NEON path is bug-prone.
- Feature probing must remain synchronized with actual instruction usage.
- Study notes: Differential-test all three paths with forced cpuid masks; pay attention to long-message multi-block chaining and unaligned input pointers.

## `sources/security/gnutls/lib/accelerated/aarch64/elf/sha512-armv8.s`
- Purpose: SHA-512 compression backend with runtime dispatch to ARMv8 SHA-512 extension path or scalar fallback.
- Important symbols/config:
- Entry `sha512_block_data_order` checks `_gnutls_arm_cpuid_s` bit `1<<6`; hw path is `sha512_block_armv8`.
- Scalar fallback is fully unrolled 64-bit round logic with `.LK512` constants.
- `.LK512` contains full 80 round constants (+ terminal zero sentinel).
- Hardware path processes vectorized schedule/state and uses `.inst`-encoded SHA-512 instructions.
- Dependencies: CPU feature detection global, ARMv8 SHA-512 extension for fast path, strict state layout compatibility with caller.
- Integration role: Accelerated SHA-512/SHA-384 core transform for GnuTLS digest operations on AArch64.
- Risks:
- 64-bit arithmetic + deep unrolling makes manual auditing difficult.
- Dispatch errors can either lose performance or trigger illegal instructions.
- Maintaining equivalence between scalar and hw paths is non-trivial.
- Study notes: Prioritize known-answer tests across block counts and forced path selection; verify SHA-384 reuse semantics (same compressor, different IV/output truncation handled upstream).


# Research: sources/security/gnutls/lib/accelerated/aarch64/macosx/ghash-aarch64.s

Source group: `group-026636-49ef6968d8bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/accelerated/aarch64/macosx/aes-aarch64.s`
- **Purpose**: ARMv8 Crypto Extension AES implementation for macOS/AArch64, covering key schedule plus block/mode routines.
- **Important symbols/config**
  - Exported entry points: `_aes_v8_set_encrypt_key`, `_aes_v8_set_decrypt_key`, `_aes_v8_encrypt`, `_aes_v8_decrypt`, `_aes_v8_ecb_encrypt`, `_aes_v8_cbc_encrypt`, `_aes_v8_ctr32_encrypt_blocks`, `_aes_v8_xts_encrypt`, `_aes_v8_xts_decrypt`.
  - `Lrcon` holds key-expansion constants.
  - Key schedule stores round count at key schedule offset `#240`; many routines read `ldr w?, [key,#240]`.
  - Input validation in key setup: null checks and key size checks for 128/192/256.
- **Dependencies**
  - ARMv8 AES instructions (`aese/aesd/aesmc/aesimc`) and NEON data movement.
  - Generated from `*.tmp.S` plus `aarch64-common.h`.
  - macOS symbol ABI style (leading `_`).
- **Integration role**: hot-path backend used by higher-level GnuTLS cipher code when ARMv8 crypto is available.
- **Risks**
  - Very complex tail/parallel loops (ECB/CBC/CTR/XTS); high maintenance risk for boundary bugs.
  - XTS ciphertext-stealing and tweak update logic is subtle and easy to regress.
  - Table/layout coupling (`rounds` at fixed offset) is implicit and fragile.
- **Study notes**
  - Start from single-block `_aes_v8_encrypt/_decrypt`, then key schedule, then mode wrappers.
  - Track tweak evolution in XTS (`0x87` reduction) and counter endianness handling in CTR32 (`rev` on low 32-bit counter).

---

### `sources/security/gnutls/lib/accelerated/aarch64/macosx/ghash-aarch64.s`
- **Purpose**: GHASH/GCM finite-field multiply and hash update accelerated with PMULL.
- **Important symbols/config**
  - `_gcm_init_v8`: builds precomputed hash subkey table from `H`.
  - `_gcm_gmult_v8`: multiplies current GHASH state by hash key material.
  - `_gcm_ghash_v8`: bulk GHASH update; includes 1x/2x and 4x paths (`Lgcm_ghash_v8_4x`) with tail handlers.
  - Uses reduction constant derived from `0xe1` (`movi/shl`).
- **Dependencies**
  - ARMv8 polynomial multiply (`pmull/pmull2`) and NEON ops.
  - Big-endian/bit-order normalization via `rev64` + `ext` patterns.
- **Integration role**: authentication half of AES-GCM acceleration; paired with AES-CTR path elsewhere.
- **Risks**
  - Endianness transforms are dense and non-obvious; easy source of correctness bugs.
  - Precompute-table layout contract must match callers exactly.
  - Multiple specialized tail paths increase regression surface.
- **Study notes**
  - Validate table layout first (`_gcm_init_v8` output sequence), then map `_gcm_gmult_v8` against that layout.
  - For `_gcm_ghash_v8`, follow the 4x pipeline first, then tail dispatch (`Lthree/Ltwo/Lone`).

---

### `sources/security/gnutls/lib/accelerated/aarch64/macosx/sha1-armv8.s`
- **Purpose**: SHA-1 compression function implementation with runtime dispatch between scalar and ARMv8 SHA instructions.
- **Important symbols/config**
  - Exported `_sha1_block_data_order`.
  - Dispatch checks `__gnutls_arm_cpuid_s` bit 3; branches to `Lv8_entry` on support.
  - Scalar fallback: fully unrolled integer rounds and message schedule.
  - HW path (`sha1_block_armv8`): uses constants `Lconst` and raw `.long` opcodes for SHA instructions.
- **Dependencies**
  - Global CPUID state symbol `__gnutls_arm_cpuid_s`.
  - ARMv8 SHA1 extension for fast path; general AArch64 ALU for fallback.
- **Integration role**: SHA-1 block transform used by higher-level SHA/HMAC code paths (legacy algorithms still present).
- **Risks**
  - Two separate implementations (scalar + HW) can diverge behavior if patched unevenly.
  - Raw opcode use reduces readability/auditability.
  - SHA-1 is legacy; misuse risk depends on upper-layer policy.
- **Study notes**
  - Confirm CPUID bit semantics in surrounding codebase.
  - When auditing correctness, compare state update order between fallback and HW paths.

---

### `sources/security/gnutls/lib/accelerated/aarch64/macosx/sha256-armv8.s`
- **Purpose**: SHA-256 compression with three runtime-selected paths: scalar, NEON-assisted, and ARMv8 SHA2-extension path.
- **Important symbols/config**
  - Exported `_sha256_block_data_order`.
  - Dispatch: CPUID bit 4 => `Lv8_entry` (SHA2 HW); else bit 0 => `Lneon_entry`; else scalar fallback.
  - Round constants in `LK256` with trailing zero sentinel used in one loop structure.
  - HW path uses `.long` opcode encodings for SHA2 instructions.
- **Dependencies**
  - `__gnutls_arm_cpuid_s` runtime flags.
  - NEON for middle path; SHA2 extension for fastest path.
- **Integration role**: core SHA-256 transform for hash/HMAC and protocol internals.
- **Risks**
  - Triple-path implementation increases testing matrix.
  - Sentinel-driven constant-loop control is compact but brittle to table changes.
  - Large hand-unrolled code is hard to modify safely.
- **Study notes**
  - Audit dispatch first, then verify each path preserves identical digest state transitions.
  - The NEON path uses stack-resident schedule blocks; check stack bounds/alignment assumptions.

---

### `sources/security/gnutls/lib/accelerated/aarch64/macosx/sha512-armv8.s`
- **Purpose**: SHA-512 compression with scalar fallback and ARMv8 SHA-512-extension accelerated path.
- **Important symbols/config**
  - Exported `_sha512_block_data_order`.
  - Dispatch checks `__gnutls_arm_cpuid_s` bit 6 for HW entry (`Lv8_entry`).
  - `LK512` holds 80 SHA-512 round constants plus sentinel.
  - HW path processes vectorized schedule/state; scalar path is heavily unrolled 64-bit rounds.
- **Dependencies**
  - CPUID global, AArch64 integer ops, and SHA-512 ARMv8 instructions (via encoded ops in HW path).
- **Integration role**: backend compression routine for SHA-512 family hashes/HMAC operations.
- **Risks**
  - Extremely long manual scalar code is high-risk for maintenance/regression.
  - Correctness depends on strict endian handling (`rev`) and exact round ordering.
  - Hardware/non-hardware path parity must be continuously validated.
- **Study notes**
  - Treat this as two independent implementations sharing constants and state layout.
  - Focus review on dispatch correctness, round constant indexing, and final state accumulation.


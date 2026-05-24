# Research: sources/security/gnutls/lib/accelerated/x86/elf/aesni-gcm-x86_64.s

Source group: `group-026642-15f1e14c282f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/lib/accelerated/x86/elf/aes-ssse3-x86.s`

**Purpose**
- 32-bit SSSE3 “vector permutation AES” (vpaes) implementation: AES block ops, key schedule, and CBC mode.
- Constant-time table/permutation style core (per header/comments), auto-generated.

**Important symbols/configuration**
- Core internals: `_vpaes_preheat`, `_vpaes_encrypt_core`, `_vpaes_decrypt_core`, `_vpaes_schedule_core`.
- Schedule helpers: `_vpaes_schedule_round`, `_vpaes_schedule_transform`, `_vpaes_schedule_mangle`, `_vpaes_schedule_192_smear`.
- Public entry points: `vpaes_set_encrypt_key`, `vpaes_set_decrypt_key`, `vpaes_encrypt`, `vpaes_decrypt`, `vpaes_cbc_encrypt`.
- Large `.L_vpaes_consts` table drives S-box/InvS-box/mix transforms via `pshufb`-style byte shuffles (many raw `.byte` opcodes).

**Dependencies**
- Requires x86 + SSSE3 SIMD instructions.
- Expects AES key schedule layout with round count at offset `240` in key structure.
- Uses SysV i386 calling convention and stack alignment tricks.

**Integration role**
- Software fallback/alternative AES fast path for CPUs with SSSE3, handling ECB-like single block + CBC and key expansion.

**Risks**
- Raw opcode encoding and auto-generated control flow are hard to audit manually.
- Any ABI/layout mismatch (especially key struct offsets) breaks correctness.
- Legacy 32-bit path may be under-tested versus x86_64.

**Study notes**
- Map each public API to its core routine first.
- Track `%edx` as round-key pointer and offset `240(%edx)` as round count.
- Compare with x86_64 vpaes file to understand algorithmic parity.

---

## `sources/security/gnutls/lib/accelerated/x86/elf/aes-ssse3-x86_64.s`

**Purpose**
- 64-bit SSSE3 vpaes implementation of AES encrypt/decrypt, key schedule, and CBC.

**Important symbols/configuration**
- Public: `vpaes_set_encrypt_key`, `vpaes_set_decrypt_key`, `vpaes_encrypt`, `vpaes_decrypt`, `vpaes_cbc_encrypt`.
- Core: `_vpaes_encrypt_core`, `_vpaes_decrypt_core`, `_vpaes_schedule_core`, `_vpaes_preheat`.
- Constant object `_vpaes_consts` with labeled sub-tables (`.Lk_ipt`, `.Lk_sb1`, `.Lk_mc_forward`, `.Lk_dipt`, etc.) used by shuffle-based transforms.

**Dependencies**
- x86_64 + SSSE3.
- RIP-relative constant addressing; assumes key schedule metadata at `240(%rdx)`.

**Integration role**
- Main 64-bit constant-time software AES path when SSSE3 is available and AES-NI may be absent/unwanted.

**Risks**
- Tight register choreography (`xmm9..xmm15`) is brittle.
- Key-schedule direction toggling (`encrypt` vs `decrypt`) is easy to regress.
- Performance/security assumptions rely on constant table access pattern and CPU behavior.

**Study notes**
- `_vpaes_preheat` seeds lane masks/tables into fixed XMM regs.
- Follow `_vpaes_schedule_core` branches by key size (`128/192/256`).
- Use constant labels as semantic anchors; don’t start from raw `.byte` opcodes.

---

## `sources/security/gnutls/lib/accelerated/x86/elf/aesni-gcm-x86_64.s`

**Purpose**
- AES-GCM accelerated x86_64 path using AES-NI + PCLMULQDQ, with wide parallel pipelines.

**Important symbols/configuration**
- Main exports: `aesni_gcm_encrypt`, `aesni_gcm_decrypt`.
- Internal kernels: `_aesni_ctr32_ghash_6x` (combined CTR + GHASH), `_aesni_ctr32_6x`.
- Uses constants `.Lbswap_mask`, `.Lpoly`, `.Lone_msb`, etc.
- Handles minimum-length thresholds (`encrypt` checks 288 bytes, `decrypt` checks 0x60 bytes) before fast path.

**Dependencies**
- Requires AES-NI, PCLMULQDQ, AVX-encoded instructions (`v*` forms).
- Expects precomputed round keys and GHASH subkeys in caller-provided structures.

**Integration role**
- High-throughput AEAD backend for GCM in TLS record processing.

**Risks**
- Extremely complex interleaving of CTR and GHASH math; easy to introduce silent auth failures.
- Counter carry/byte-order handling (`movbe`, shuffle masks) is correctness-critical.
- Stack/key aliasing mitigation logic must remain intact to avoid clobbering.

**Study notes**
- First understand dataflow: keystream generation, XOR with payload, GHASH accumulation.
- Validate tail/threshold branches carefully.
- Treat `_aesni_ctr32_ghash_6x` as primary hotspot for both performance and correctness.

---

## `sources/security/gnutls/lib/accelerated/x86/elf/aesni-x86.s`

**Purpose**
- 32-bit AES-NI implementation covering block operations plus multiple modes (ECB/CBC/CTR/XTS/CCM/OCB) and key expansion.

**Important symbols/configuration**
- Block APIs: `aesni_encrypt`, `aesni_decrypt`.
- Mode APIs: `aesni_ecb_encrypt`, `aesni_cbc_encrypt`, `aesni_ctr32_encrypt_blocks`, `aesni_xts_encrypt/decrypt`, `aesni_ccm64_*`, `aesni_ocb_*`.
- Key schedule: `_aesni_set_encrypt_key`, wrappers `aesni_set_encrypt_key`, `aesni_set_decrypt_key`.
- Parallel helpers: `_aesni_encrypt2/3/4/6` and decrypt variants.
- Uses global CPU capability state: `.comm GNUTLS_x86_cpuid_s`.

**Dependencies**
- Requires AES-NI; some alternative key-schedule paths keyed off CPUID bits in `GNUTLS_x86_cpuid_s`.
- Assumes fixed key structure layout (round count/metadata offsets).

**Integration role**
- Broad 32-bit accelerated AES provider for many cipher modes used by higher-level GnuTLS/OpenSSL-compatible glue.

**Risks**
- Very large surface area (many modes) in one assembly unit.
- Partial-block handling (XTS ciphertext stealing, CBC/CTR tails) is bug-prone.
- OCB/CCM paths are cryptographically sensitive and less commonly exercised.

**Study notes**
- Start with `aesni_encrypt/decrypt` and key schedule, then mode wrappers.
- For mode debugging, trace helper selection by block count (1/2/3/4/6 paths).
- Verify CPUID-dependent branches in key expansion against runtime feature detection.

---

## `sources/security/gnutls/lib/accelerated/x86/elf/aesni-x86_64.s`

**Purpose**
- 64-bit AES-NI backend with extensive mode support and parallelized block pipelines (up to 8 blocks).

**Important symbols/configuration**
- Core block APIs: `aesni_encrypt`, `aesni_decrypt`.
- Mode APIs: `aesni_ecb_encrypt`, `aesni_cbc_encrypt`, `aesni_ctr32_encrypt_blocks`, `aesni_xts_encrypt/decrypt`, `aesni_ccm64_*`, `aesni_ocb_*`.
- Key APIs: `aesni_set_encrypt_key` / `__aesni_set_encrypt_key`, `aesni_set_decrypt_key`.
- Internal helpers: `_aesni_encrypt2/3/4/6/8` and decrypt peers; `__ocb_encrypt*` / `__ocb_decrypt*`.
- Constant tables: `.Lbswap_mask`, `.Lincrement32/64`, `.Lxts_magic`, key schedule constants.

**Dependencies**
- AES-NI; some paths consult `GNUTLS_x86_cpuid_s+4` for tuning/alternative loops.
- SysV x86_64 ABI with CFI metadata for unwinding.

**Integration role**
- Primary high-performance AES engine on modern x86_64, serving many TLS-relevant modes.

**Risks**
- Complex mode logic + multi-block kernels raise maintenance risk.
- CTR/XTS carry and endianness transitions are subtle.
- Assembly-level zeroization may be optimized around by toolchains less likely here but still worth regression checks.

**Study notes**
- Study by mode, not by file order.
- For each mode, identify: preload, bulk loop, tail, state update.
- Compare decrypt-key inversion routine with encrypt-key schedule expectations.

---

## `sources/security/gnutls/lib/accelerated/x86/elf/e_padlock-x86.s`

**Purpose**
- 32-bit VIA PadLock hardware acceleration wrappers for AES modes, RNG (`xstore`), and SHA instructions.

**Important symbols/configuration**
- Capability/probing: `padlock_capability`, `padlock_verify_context`, `padlock_reload_key`, `_padlock_verify_ctx`.
- AES paths: `padlock_aes_block`, `padlock_ecb_encrypt`, `padlock_cbc_encrypt`, `padlock_cfb_encrypt`, `padlock_ofb_encrypt`, `padlock_ctr32_encrypt`.
- Utility/hash: `padlock_key_bswap`, `padlock_xstore`, `padlock_sha1_*`, `padlock_sha256_*`, `padlock_sha512_blocks`.
- Uses global saved context `.Lpadlock_saved_context`.

**Dependencies**
- VIA PadLock instruction set (`xcrypt*`, `xstore`, hash opcodes via raw bytes).
- CPUID vendor checks for Centaur/VIA and feature leaves.

**Integration role**
- Optional hardware offload path on legacy VIA CPUs; includes context synchronization needed by PadLock engine.

**Risks**
- Niche hardware path likely rarely tested.
- Alignment/copy fallback code is intricate and repetitive.
- Feature detection mistakes can cause illegal instructions on unsupported CPUs.

**Study notes**
- Understand `padlock_capability` first; it gates everything.
- `_padlock_verify_ctx` semantics are central to safe reuse of hardware context.
- Focus testing on misalignment/tail handling and context save/restore behavior.

---

## `sources/security/gnutls/lib/accelerated/x86/elf/e_padlock-x86_64.s`

**Purpose**
- 64-bit PadLock backend (AES modes, RNG, SHA), mirroring x86 functionality for x86_64 ABI.

**Important symbols/configuration**
- Capability/context: `padlock_capability`, `padlock_verify_context`, `_padlock_verify_ctx`, `padlock_reload_key`.
- AES: `padlock_aes_block`, `padlock_ecb_encrypt`, `padlock_cbc_encrypt`, `padlock_cfb_encrypt`, `padlock_ofb_encrypt`, `padlock_ctr32_encrypt`.
- RNG/hash: `padlock_xstore`, `padlock_sha1_*`, `padlock_sha256_*`, `padlock_sha512_blocks`.
- Shared context slot `.Lpadlock_saved_context` in `.data`.

**Dependencies**
- VIA PadLock CPU features and vendor ID detection.
- Raw opcode usage for PadLock crypto/hash instructions.

**Integration role**
- x86_64 optional offload module for supported VIA platforms; parallel to the 32-bit PadLock backend.

**Risks**
- Same rarity/testing concern as x86 variant.
- Manual stack/temporary buffer handling in aligned/unaligned loops can hide edge-case bugs.
- Mixed use of flags/context verification requires careful calling discipline.

**Study notes**
- Compare against x86 file to spot semantic parity and ABI differences.
- Validate ctr32 chunking/carry rules and tail logic.
- If auditing security posture, prioritize capability checks and abort paths for unsupported CPUs.


# Research: sources/security/gnutls/lib/accelerated/x86/macosx/aes-ssse3-x86_64.s

Source group: `group-026646-ef9bf6e93ea5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/lib/accelerated/x86/macosx/aes-ssse3-x86.s`
- **Purpose:** 32-bit SSSE3 “vpaes” AES implementation (constant-time core + key schedule + CBC wrapper), auto-generated from Mike Hamburg’s vector-permutation AES code.
- **Important symbols/config:** `L_vpaes_consts` (large lookup/permutation tables), `__vpaes_encrypt_core`, `__vpaes_decrypt_core`, `__vpaes_schedule_core`, public `_vpaes_set_encrypt_key`, `_vpaes_set_decrypt_key`, `_vpaes_encrypt`, `_vpaes_decrypt`, `_vpaes_cbc_encrypt`. Round count is stored at key offset `240`.
- **Dependencies:** SSSE3/SSE XMM ops (many encoded as raw `.byte` opcodes), x86 PIC-style constant base via `%ebp`, 16-byte block/key schedule conventions.
- **Integration role:** Software constant-time fallback path when AES-NI is unavailable but SSSE3 exists; provides single-block and CBC primitives used by higher GnuTLS cipher layers.
- **Risks:** Hand-optimized/generated asm is hard to audit; many control-flow/tail paths; correctness depends on exact key schedule layout and calling convention.
- **Study notes:** Track flow via wrappers (`_vpaes_*`) into `*_core`; decode repeated `.byte 102,15,56,...` as SSSE3 shuffle/mix instructions when reverse-engineering.

## `sources/security/gnutls/lib/accelerated/x86/macosx/aes-ssse3-x86_64.s`
- **Purpose:** 64-bit vpaes equivalent of the previous file (constant-time AES encrypt/decrypt, key expansion, CBC).
- **Important symbols/config:** `_vpaes_encrypt_core`, `_vpaes_decrypt_core`, `_vpaes_schedule_core`, `_vpaes_schedule_round`, `_vpaes_schedule_mangle`, public `_vpaes_set_*`, `_vpaes_encrypt/_decrypt`, `_vpaes_cbc_encrypt`; constants grouped under `_vpaes_consts` (`L$k_*` tables).
- **Dependencies:** SSSE3/SSE, RIP-relative constant loads, SysV x86_64 calling convention, same key schedule convention (`240`-byte offset for rounds).
- **Integration role:** Constant-time software AES backend for x86_64 on systems lacking/avoiding AES-NI.
- **Risks:** Dense macro-generated control flow and table choreography; difficult manual patching; subtle register-state assumptions across helpers.
- **Study notes:** Start from `_vpaes_preheat` (loads working tables into xmm9–xmm15), then follow encrypt/decrypt core loops.

## `sources/security/gnutls/lib/accelerated/x86/macosx/aesni-gcm-x86_64.s`
- **Purpose:** High-throughput AES-GCM implementation using AES-NI + PCLMULQDQ (plus AVX VEX encodings), with CTR and GHASH fused/pipelined.
- **Important symbols/config:** `_aesni_gcm_encrypt`, `_aesni_gcm_decrypt`, helpers `_aesni_ctr32_ghash_6x` and `_aesni_ctr32_6x`; constants `L$bswap_mask`, `L$poly`, `L$one_msb`, etc.
- **Dependencies:** AES-NI (`vaesenc/vaesenclast`), carry-less multiply (`vpclmulqdq`), vector integer ops, endian swaps (`movbeq`), `vzeroupper`.
- **Integration role:** Fast AEAD path for GCM on x86_64; processes multi-block batches (6-way pipeline) and updates GHASH state.
- **Risks:** Very complex interleaving of CTR, encryption rounds, and GHASH; strict assumptions on minimum lengths/entry conditions; fragile if key/context layout changes.
- **Study notes:** Read in three layers: block pipeline setup, CTR encryption rounds, GHASH reduction/finalization.

## `sources/security/gnutls/lib/accelerated/x86/macosx/aesni-x86.s`
- **Purpose:** 32-bit AES-NI backend covering raw AES block ops, key expansion, and many modes (ECB/CBC/CTR/XTS/CCM/OCB).
- **Important symbols/config:** `_aesni_encrypt/_decrypt`, `_aesni_ecb_encrypt`, `_aesni_cbc_encrypt`, `_aesni_ctr32_encrypt_blocks`, `_aesni_xts_encrypt/_decrypt`, `_aesni_ccm64_*`, `_aesni_ocb_*`, `_aesni_set_encrypt_key`, `_aesni_set_decrypt_key`, internal `__aesni_encrypt{2,3,4,6}` helpers. Uses `_GNUTLS_x86_cpuid_s` and round-count-at-`240`.
- **Dependencies:** AES-NI opcodes (often raw `.byte`), SSE/XMM, 32-bit stack realignment and manual tail handling.
- **Integration role:** Primary hardware-accelerated AES implementation for i386 builds, including block and authenticated/sector modes.
- **Risks:** Large surface area with many specialized tails and block-count variants; high regression risk when modifying; CPUID-path divergence complicates testing.
- **Study notes:** Treat as families: block kernels (`encryptN/decryptN`), mode drivers, then key schedule logic.

## `sources/security/gnutls/lib/accelerated/x86/macosx/aesni-x86_64.s`
- **Purpose:** 64-bit AES-NI backend with broader pipelining (including 8-block kernels) and multi-mode support (ECB/CBC/CTR/XTS/OCB/CCM).
- **Important symbols/config:** `_aesni_encrypt/_decrypt`, `_aesni_encrypt{2,3,4,6,8}` and decrypt analogs, `_aesni_ecb_encrypt`, `_aesni_cbc_encrypt`, `_aesni_ctr32_encrypt_blocks`, `_aesni_xts_*`, `_aesni_ocb_*`, `_aesni_set_encrypt_key/_set_decrypt_key`. Round count at key offset `240`; constants at file end (`L$bswap_mask`, `L$xts_magic`, key-rcon tables).
- **Dependencies:** AES-NI + SSE, optional CPUID-gated path choices via `_GNUTLS_x86_cpuid_s`.
- **Integration role:** Main x86_64 accelerated AES engine across classic and authenticated modes.
- **Risks:** Extensive hand-tuned branching/pipelines; subtle state cleanup and stack handling; difficult to safely refactor.
- **Study notes:** Follow call graph from public mode entrypoints to `encryptN/decryptN` kernels and then key schedule helpers.

## `sources/security/gnutls/lib/accelerated/x86/macosx/e_padlock-x86.s`
- **Purpose:** 32-bit VIA PadLock hardware acceleration module (AES engine modes + SHA engine + RNG/xstore helpers).
- **Important symbols/config:** `_padlock_capability`, `_padlock_key_bswap`, `_padlock_verify_context`, `_padlock_reload_key`, `_padlock_aes_block`, `_padlock_{ecb,cbc,cfb,ofb,ctr32}_encrypt`, `_padlock_xstore`, `_padlock_sha{1,256,512}_*`; static `Lpadlock_saved_context`.
- **Dependencies:** VIA/Centaur-specific CPUID leaves and PadLock instructions (`xcrypt*`, `xsha*`, `xstore`) encoded via `.byte`.
- **Integration role:** Legacy hardware-offload path selected only when PadLock capability bits are present.
- **Risks:** Rarely exercised on modern systems; global saved-context coordination; complex alignment/page-boundary copy logic.
- **Study notes:** Capability probe gates everything; mode functions are mostly marshaling/alignment around one hardware instruction loop.

## `sources/security/gnutls/lib/accelerated/x86/macosx/e_padlock-x86_64.s`
- **Purpose:** 64-bit PadLock counterpart for capability detection, AES mode offload, SHA offload, and RNG.
- **Important symbols/config:** `_padlock_capability`, `_padlock_key_bswap`, `_padlock_verify_context`/`_padlock_verify_ctx`, `_padlock_reload_key`, `_padlock_aes_block`, `_padlock_xstore`, `_padlock_sha*`, `_padlock_{ecb,cbc,cfb,ofb,ctr32}_encrypt`; `L$padlock_saved_context` global.
- **Dependencies:** Same VIA-specific instruction set and CPUID vendor checks (`CentaurHauls`), plus x86_64 calling/stack conventions.
- **Integration role:** Legacy x86_64 offload backend, parallel to AES-NI/vpaes backends but only for VIA PadLock CPUs.
- **Risks:** Niche hardware path, significant complexity in fallback alignment buffering, and shared context bookkeeping assumptions.
- **Study notes:** Compare with x86 version to understand invariant logic; most differences are ABI/register management, not algorithmic behavior.


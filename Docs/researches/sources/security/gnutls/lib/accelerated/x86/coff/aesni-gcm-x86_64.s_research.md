# Research: sources/security/gnutls/lib/accelerated/x86/coff/aesni-gcm-x86_64.s

Source group: `group-026638-798c87ca83d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/lib/accelerated/x86/coff/aes-ssse3-x86.s`
- **Purpose:** 32-bit COFF VPAES (SSSE3, non-AESNI) constant-time AES core plus key schedule and CBC wrapper.
- **Important symbols/config:** `.L_vpaes_consts` table block; internal cores `__vpaes_encrypt_core`, `__vpaes_decrypt_core`, `__vpaes_schedule_core`; public entry points `_vpaes_set_encrypt_key`, `_vpaes_set_decrypt_key`, `_vpaes_encrypt`, `_vpaes_decrypt`, `_vpaes_cbc_encrypt`. Round count is stored at key offset `240`.
- **Dependencies:** Requires SSSE3-style byte-shuffle path (many opcodes emitted as `.byte`), x87/MMX not used, 16-byte block semantics.
- **Integration role:** Backend used when CPU has SSSE3 but AESNI path is not selected; provides block + CBC and key expansion in Windows x86 object format.
- **Risks:** Handwritten/generated asm is hard to audit; stack pivot/alignment tricks (`xchgl %esp,%ebx`) are fragile; correctness depends on exact key-structure layout.
- **Study notes:** Track call chain `_vpaes_* -> __vpaes_*`; map constants by label offsets used from `%ebp`; confirm decrypt-key schedule reversal logic in `__vpaes_schedule_mangle`.

## `sources/security/gnutls/lib/accelerated/x86/coff/aes-ssse3-x86_64.s`
- **Purpose:** Win64 COFF VPAES SSSE3 implementation for AES encrypt/decrypt, key setup, and CBC.
- **Important symbols/config:** `_vpaes_encrypt_core`, `_vpaes_decrypt_core`, `_vpaes_schedule_core`, `_vpaes_preheat`; public `vpaes_*` APIs; constant tables `.Lk_*` (`ipt`, `sb*`, `mc_*`, `rcon`, `dks*`, etc.).
- **Dependencies:** SSSE3 shuffle-heavy implementation; Win64 ABI and unwind metadata (`.pdata/.xdata`), custom `se_handler`.
- **Integration role:** 64-bit SSSE3 fallback/alternative to AESNI in accelerated AES dispatch.
- **Risks:** Correctness tied to register preheat contract (`xmm9..xmm15`); SEH metadata/handler must stay synchronized with prologue/epilogue boundaries.
- **Study notes:** Start from `_vpaes_preheat` and `_vpaes_schedule_core`; then inspect how `r8/r10` index the shift-row/mix-column tables during schedule mangling.

## `sources/security/gnutls/lib/accelerated/x86/coff/aesni-gcm-x86_64.s`
- **Purpose:** Win64 AES-GCM fast path using AESNI + PCLMUL, including fused CTR encryption and GHASH.
- **Important symbols/config:** Helpers `_aesni_ctr32_ghash_6x`, `_aesni_ctr32_6x`; public `aesni_gcm_encrypt`, `aesni_gcm_decrypt`; constants `.Lbswap_mask`, `.Lpoly`, `.Lone_msb`, `.Ltwo_lsb`.
- **Dependencies:** Requires AVX/AESNI/PCLMUL instruction set (`vaesenc`, `vpclmulqdq`, `vpshufb`), `vzeroupper` discipline, Win64 SEH (`gcm_se_handler`).
- **Integration role:** High-throughput AEAD backend for GCM mode in x86_64 builds.
- **Risks:** Complex counter-carry handling and interleaved GHASH math are bug-prone; alias-avoidance stack adjustment logic must remain correct for all key/data overlaps.
- **Study notes:** Follow `aesni_gcm_encrypt` flow: setup -> two `_aesni_ctr32_6x` passes -> `_aesni_ctr32_ghash_6x`; then compare with decrypt path’s reversed data/ghash ordering.

## `sources/security/gnutls/lib/accelerated/x86/coff/aesni-x86.s`
- **Purpose:** 32-bit AESNI implementation covering block AES plus ECB/CBC/CTR/CCM/XTS/OCB and key expansion.
- **Important symbols/config:** Public `_aesni_*` functions, internal parallel kernels `__aesni_encrypt{2,3,4,6}` / decrypt counterparts, key setup `__aesni_set_encrypt_key`; global `_GNUTLS_x86_cpuid_s` influences alternative key schedule paths.
- **Dependencies:** AESNI instructions (often emitted as raw bytes), x86 calling convention, 16-byte block alignment assumptions in many loops.
- **Integration role:** Main accelerated AES backend for Windows x86 with broad mode coverage.
- **Risks:** Very large multi-mode asm surface; many tail/partial-block paths (notably XTS ciphertext-stealing, CBC tails, CTR batching) increase regression risk.
- **Study notes:** Validate mode-by-mode rather than function-by-function; key schedule writes round count into structure tail and decrypt schedule inverts middle round keys via `aesimc`.

## `sources/security/gnutls/lib/accelerated/x86/coff/aesni-x86_64.s`
- **Purpose:** Win64 AESNI multi-mode engine (ECB/CCM/CTR/XTS/OCB/CBC + key setup) with wide parallel kernels up to 8 blocks.
- **Important symbols/config:** `aesni_encrypt/decrypt`, `aesni_ecb_encrypt`, `aesni_ctr32_encrypt_blocks`, `aesni_xts_*`, `aesni_ocb_*`, `aesni_cbc_encrypt`, `aesni_set_{encrypt,decrypt}_key`; constants `.Lbswap_mask`, `.Lincrement*`, `.Lxts_magic`, key-rotation/rcon tables.
- **Dependencies:** AESNI, Win64 SEH (`ecb_ccm64_se_handler`, `ctr_xts_se_handler`, `ocb_se_handler`, `cbc_se_handler`), global `GNUTLS_x86_cpuid_s` for feature-conditioned paths.
- **Integration role:** Primary 64-bit high-performance AES implementation across block/stream/AEAD-like modes in this build target.
- **Risks:** Exception-unwind correctness is critical; many specialized fast paths keyed by length thresholds and CPU flags can diverge behavior if touched.
- **Study notes:** First map the shared kernels (`_aesni_encrypt{2..8}`), then inspect each mode wrapper’s batching/tail policy and how it restores nonvolatile XMM/GPR state.

## `sources/security/gnutls/lib/accelerated/x86/coff/e_padlock-x86.s`
- **Purpose:** VIA PadLock hardware acceleration backend (AES modes, RNG `xstore`, SHA1/SHA256/SHA512 block ops) for 32-bit x86.
- **Important symbols/config:** `_padlock_capability`, `_padlock_verify_context`, `_padlock_aes_block`, `_padlock_{ecb,cbc,cfb,ofb,ctr32}_encrypt`, `_padlock_xstore`, `_padlock_sha*`; global saved context `.Lpadlock_saved_context`.
- **Dependencies:** Centaur/VIA CPUID leaves, PadLock-specific instructions (`xcrypt*`/`xsha*`/`xstore` via raw opcodes), alignment + block-size constraints, Win32 SEH helper `__win32_segv_handler` for fault containment in some SHA paths.
- **Integration role:** Optional vendor-specific acceleration path used only when capability probe succeeds.
- **Risks:** Hardware-specific and legacy; heavy alignment/page-boundary buffering logic is subtle; context-verification and lazy reload behavior can fail on unusual OS/hypervisor setups.
- **Study notes:** Start from `_padlock_capability` feature bits, then inspect per-mode wrappers for alignment handling and the repeated temp-buffer copy/encrypt/copy-back pattern.


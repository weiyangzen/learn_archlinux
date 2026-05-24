# Research: sources/security/openssl/providers/implementations/ciphers/cipher_aes_cbc_hmac_sha512_etm_hw.c

Source group: `group-027042-8e1b6f17791b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/providers/implementations/ciphers/build.info`
- **Purpose & integration:** Build map for provider cipher objects, routing algorithms into `libdefault.a`, `libfips.a`, or `liblegacy.a` (notably split TDES goals for future migration flexibility).
- **Key symbols/config/deps:** `$*_GOAL` variables, conditional `IF[{- !$disabled{...} -}]` blocks, arch-tuned `GHASHDEF`/`AESXTSDEF`, and `SOURCE[]`/`DEFINE[]` assignments.
- **Risks/study notes:** High policy sensitivity (FIPS/default/legacy boundaries); arch macro resolution is complex and easy to misroute if target/feature flags change.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes.c`
- **Purpose & integration:** Registers provider dispatch tables for classic AES modes (ECB/CBC/OFB/CFB/CTR) and includes CTS registrations via `cipher_aes_cts.inc`.
- **Key symbols/config/deps:** `aes_freectx`, `aes_dupctx`, `IMPLEMENT_generic_cipher(...)`; depends on `cipher_aes.h`, provider generic cipher framework.
- **Risks/study notes:** Mostly macro wiring; correctness depends on lower HW backends and `copyctx` behavior.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes.h`
- **Purpose & integration:** Core AES provider context/type definitions shared by non-AEAD AES modes.
- **Key symbols/config/deps:** `PROV_AES_CTX` (`PROV_CIPHER_CTX` first), `AES_KEY` storage, s390x platform union, `ossl_prov_cipher_hw_aes_*` declarations.
- **Risks/study notes:** Struct layout is ABI-sensitive inside provider internals; “base first” invariant must hold.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cbc_hmac_sha.c`
- **Purpose & integration:** Dispatch and context-param plumbing for AES-CBC-HMAC-SHA1/SHA256 TLS ciphers.
- **Key symbols/config/deps:** `AES_CBC_HMAC_SHA_CAPABLE` gating, `aes_set_ctx_params`/`aes_get_ctx_params`, multiblock controls, FIPS deferred self-tests, `IMPLEMENT_CIPHER`.
- **Risks/study notes:** TLS-version/multiblock parameter handling is subtle; security properties depend on HW file constant-time paths.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cbc_hmac_sha.h`
- **Purpose & integration:** Shared types/vtables for CBC-HMAC-SHA implementations.
- **Key symbols/config/deps:** `PROV_CIPHER_HW_AES_HMAC_SHA` function pointers (MAC key init, TLS AAD, multiblock ops), `PROV_AES_HMAC_SHA*_CTX`.
- **Risks/study notes:** Compile-time capability guards strongly shape available symbols; context fields are tightly coupled to HW implementations.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cbc_hmac_sha.inc.in`
- **Purpose & integration:** Template generating OSSL_PARAM decoder code for CBC-HMAC-SHA ctx params.
- **Key symbols/config/deps:** `produce_param_decoder(...)` for set/get lists (TLS AAD, multiblock fields, keylen, TLS version).
- **Risks/study notes:** Generated code must stay synchronized with callers; stale generated artifacts can cause runtime param mismatches.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cbc_hmac_sha1_etm_hw.c`
- **Purpose & integration:** ETM (encrypt-then-MAC) SHA1 hardware path (primarily arm64 asm-capable builds).
- **Key symbols/config/deps:** `HWAES*_SHA1_ETM` asm hooks, `aes_cbc_hmac_sha1_set_mac_key`, tag compare via `CRYPTO_memcmp`.
- **Risks/study notes:** Block-size and tag-state checks are critical; correctness/security depends on asm routine contract.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cbc_hmac_sha1_hw.c`
- **Purpose & integration:** AESNI CBC-HMAC-SHA1 implementation for TLS record processing, including multiblock fast paths.
- **Key symbols/config/deps:** `aesni_cbc_hmac_sha1_cipher`, lucky13 mitigations, constant-time padding/MAC checks, multiblock APIs.
- **Risks/study notes:** Most security-sensitive logic in this set; constant-time math and boundary handling are regression-prone.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cbc_hmac_sha256_etm_hw.c`
- **Purpose & integration:** ETM SHA256 hardware path equivalent to SHA1 ETM variant.
- **Key symbols/config/deps:** arm64 asm hooks, `aes_cbc_hmac_sha256_set_mac_key`, tag verification.
- **Risks/study notes:** Same ETM caveats as SHA1 file; digest-size differences propagate through buffer/tag logic.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cbc_hmac_sha256_hw.c`
- **Purpose & integration:** AESNI CBC-HMAC-SHA256 TLS implementation with multiblock and constant-time decrypt/MAC checks.
- **Key symbols/config/deps:** `aesni_cbc_sha256_enc`, AVX/XOP/SHAEXT gating heuristics, lucky13-style constant-time flow.
- **Risks/study notes:** Complex CPU-feature conditionals can alter side-channel/perf behavior across platforms.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cbc_hmac_sha512_etm_hw.c`
- **Purpose & integration:** ETM SHA512 hardware implementation (capability-gated, arm64 asm hooks).
- **Key symbols/config/deps:** `HWAES_ENC/DEC_CBC_SHA512_ETM`, HMAC pad setup with 128-byte key block.
- **Risks/study notes:** Tag lifecycle and asm interface correctness are key; SHA512 state handling differs from SHA1/256 variants.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cbc_hmac_sha_etm.c`
- **Purpose & integration:** Provider-level ETM dispatch for SHA1/SHA256/SHA512 variants, including ctx param set/get.
- **Key symbols/config/deps:** `aes_set_ctx_params` (`AEAD_MAC_KEY`, `HMAC_PARAM_MAC`), `aes_get_ctx_params`, `IMPLEMENT_CIPHER`.
- **Risks/study notes:** MAC/tag state validation is strict and easy to break during refactors.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cbc_hmac_sha_etm.h`
- **Purpose & integration:** Type layer for ETM cipher contexts and HW vtables.
- **Key symbols/config/deps:** `PROV_CIPHER_HW_AES_HMAC_SHA_ETM`, `AES_CBC_MAX_HMAC_SIZE`, `PROV_AES_HMAC_SHA*_ETM_CTX`, `CIPH_DIGEST`.
- **Risks/study notes:** Shared struct layout must match asm consumers.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cbc_hmac_sha_etm.inc.in`
- **Purpose & integration:** Template generating ETM set/get OSSL_PARAM decoders.
- **Key symbols/config/deps:** params for MAC key, keylen, and explicit MAC tag I/O.
- **Risks/study notes:** Decoder schema changes require regeneration.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_ccm.c`
- **Purpose & integration:** Provider registrations for AES-CCM (128/192/256), including context lifecycle.
- **Key symbols/config/deps:** `ossl_ccm_initctx`, `ossl_prov_aes_hw_ccm`, dupctx pointer fix for `ccm_ctx.key`.
- **Risks/study notes:** Duplication fix is essential; missed pointer rebasing would corrupt key references.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_ccm.h`
- **Purpose & integration:** AES-CCM context definition with portable and s390x-specific storage layout.
- **Key symbols/config/deps:** `PROV_AES_CCM_CTX`, `PROV_CCM_CTX` base-first, s390x overlap/padding rationale comments.
- **Risks/study notes:** Offset assumptions are explicit and fragile if struct is modified.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_ccm_hw.c`
- **Purpose & integration:** Generic CCM HW init + arch include switchboard for specialized implementations.
- **Key symbols/config/deps:** `AES_HW_CCM_SET_KEY_FN`, `ccm_generic_aes_initkey`, `ossl_prov_aes_hw_ccm` fallback.
- **Risks/study notes:** Preprocessor selection tree is central; wrong include path can silently degrade behavior/perf.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_ccm_hw_aesni.inc`
- **Purpose & integration:** AESNI CCM backend with `aesni_ccm64_*` block helpers.
- **Key symbols/config/deps:** `ccm_aesni_initkey`, `aesni_ccm` dispatch table, capability selection.
- **Risks/study notes:** Straightforward, mostly backend binding.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_ccm_hw_rv32i.inc`
- **Purpose & integration:** RISC-V32 CCM backend selection for ZK extension sets.
- **Key symbols/config/deps:** `RISCV_HAS_ZBKB_AND_ZKND_AND_ZKNE`/`RISCV_HAS_ZKND_AND_ZKNE`, per-extension initkey.
- **Risks/study notes:** Feature probes determine crypto path; extension detection reliability matters.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_ccm_hw_rv64i.inc`
- **Purpose & integration:** RISC-V64 CCM backends (ZKND/ZKNE and ZVKNED).
- **Key symbols/config/deps:** `ccm_rv64i_zvkned_initkey` fallback for AES-192 schedule, `riscv_vlen()` gate.
- **Risks/study notes:** Mixed fallback logic for key sizes is a key review point.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_ccm_hw_s390x.inc`
- **Purpose & integration:** Full s390x CCM implementation using `s390x_km/kmac` primitives.
- **Key symbols/config/deps:** custom IV/AAD formatting, length reconstruction, auth enc/dec flow, tag verify.
- **Risks/study notes:** Endianness/type-punning and block-count limits are sensitive; high-value area for differential tests.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_ccm_hw_t4.inc`
- **Purpose & integration:** SPARC T4 CCM backend wrapper.
- **Key symbols/config/deps:** `ccm_t4_aes_initkey`, capability selector.
- **Risks/study notes:** Minimal glue; mostly backend routing.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cfb.h`
- **Purpose & integration:** Public-internal declarations for AES CFB HW selectors.
- **Key symbols/config/deps:** `ossl_prov_cipher_hw_aes_cfb128/cfb1/cfb8`, alias macro for default CFB.
- **Risks/study notes:** Low risk; interface header.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cfb_hw.c`
- **Purpose & integration:** Core CFB backend setup and mode dispatch objects.
- **Key symbols/config/deps:** `cipher_hw_aes_initkey` (encrypt key schedule), arch include switch, `PROV_CIPHER_HW_aes_mode`.
- **Risks/study notes:** CFB intentionally uses encrypt primitive for both directions; reviewers should confirm this invariant stays explicit.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cfb_hw_aesni.inc`
- **Purpose & integration:** AESNI/VAES CFB backend definitions, with x86_64-only VAES wrapper for CFB128.
- **Key symbols/config/deps:** `ossl_aes_*_vaes_eligible`, `aes_cfb128_vaes_encdec_wrapper`, dispatch macros choosing VAES vs AESNI.
- **Risks/study notes:** Eligibility and `dat->num` semantics are subtle; 32-bit targets intentionally disable VAES path.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cfb_hw_s390x.inc`
- **Purpose & integration:** s390x CFB backend for CFB128/CFB8 with KMF/KM primitives.
- **Key symbols/config/deps:** per-mode initkey sets FC feedback size, custom remainder/state handling.
- **Risks/study notes:** IV/cipher-feedback state maintenance is delicate; CFB1 intentionally falls back generic.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_cts.inc`
- **Purpose & integration:** Adds AES-CBC-CTS provider ciphers and CTS-mode parameter plumbing.
- **Key symbols/config/deps:** `OSSL_CIPHER_PARAM_CTS_MODE`, `ossl_cipher_cbc_cts_mode_name2id/id2name`, `IMPLEMENT_cts_cipher`.
- **Risks/study notes:** Invalid CTS mode strings map to hard errors; compatibility depends on accepted names.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm.c`
- **Purpose & integration:** Provider registrations for AES-GCM AEAD variants.
- **Key symbols/config/deps:** `ossl_gcm_initctx`, `ossl_prov_aes_hw_gcm`, dupctx key-pointer rebasing.
- **Risks/study notes:** Similar duplication pointer fix concern as CCM.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm.h`
- **Purpose & integration:** AES-GCM provider context structures.
- **Key symbols/config/deps:** `PROV_AES_GCM_CTX` with `PROV_GCM_CTX` base and s390x KMA bookkeeping fields.
- **Risks/study notes:** Platform-specific residual fields can drift from HW code expectations.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_hw.c`
- **Purpose & integration:** Generic GCM backend and arch dispatch hub.
- **Key symbols/config/deps:** `aes_gcm_initkey`, `generic_aes_gcm_cipher_update`, optional asm bulk (`AES_GCM_ASM`) fast paths.
- **Risks/study notes:** Length/counter bookkeeping and partial-block transitions are central correctness points.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_hw_aesni.inc`
- **Purpose & integration:** AESNI GCM backend with optional VAES+VPCLMUL upgrade path.
- **Key symbols/config/deps:** `aesni_gcm_initkey`, `cipher_aes_gcm_hw_vaes_avx512.inc`, capability selector.
- **Risks/study notes:** Runtime backend switch can affect perf and side-channel surface.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_hw_armv8.inc`
- **Purpose & integration:** ARMv8 PMULL/AES GCM optimized kernels and key setup.
- **Key symbols/config/deps:** round-dependent kernel calls, `AES_UNROLL12_EOR3_CAPABLE` branch.
- **Risks/study notes:** Specialized asm API uses bit-length style arguments; integration correctness is kernel-contract dependent.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_hw_ppc.inc`
- **Purpose & integration:** PPC GCM backend with custom counter-wrap aware bulk encrypt/decrypt path.
- **Key symbols/config/deps:** `ppc_aes_gcm_crypt`, `add32TOU`, `AES_GCM_ASM_PPC` fast-path gating.
- **Risks/study notes:** Counter rollover logic is nontrivial and security-critical.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_hw_rv32i.inc`
- **Purpose & integration:** RISC-V32 GCM backend selection by ZK extension sets.
- **Key symbols/config/deps:** per-extension initkey and selector.
- **Risks/study notes:** Mostly routing logic; verify feature probes on target toolchains.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_hw_rv64i.inc`
- **Purpose & integration:** RISC-V64 GCM backends including vector-crypto variants.
- **Key symbols/config/deps:** `rv64i_zvkned_*`, optional `zvkb+zvkg` CTR acceleration, fallback for AES-192 key schedule.
- **Risks/study notes:** Rich feature matrix; easy place for capability bugs.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_hw_s390x.inc`
- **Purpose & integration:** Full s390x KMA-driven GCM implementation (setiv/aad/update/final/oneshot).
- **Key symbols/config/deps:** `S390X_gcm_fc`, non-96-bit IV GHASH derivation, buffered AAD/message remainder handling.
- **Risks/study notes:** Very stateful; boundary/error paths deserve focused fuzz and interop tests.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_hw_t4.inc`
- **Purpose & integration:** SPARC T4 GCM backend choosing CTR primitive by key size.
- **Key symbols/config/deps:** `t4_aes_gcm_initkey`, `GCM_HW_SET_KEY_CTR_FN`, capability selector.
- **Risks/study notes:** Key-size switch must stay exhaustive.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_hw_vaes_avx512.inc`
- **Purpose & integration:** Dedicated x86_64 AVX512 VAES+VPCLMUL GCM implementation.
- **Key symbols/config/deps:** custom `setkey/setiv/aad/cipher/final` ops and avx512 GHASH helpers.
- **Risks/study notes:** Highly optimized path with strict CPU gating and length limits; divergence from generic semantics is a review hotspot.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_siv.c`
- **Purpose & integration:** Provider dispatch layer for AES-GCM-SIV (newctx/init/update/final/get/set params).
- **Key symbols/config/deps:** `PROV_AES_GCM_SIV_CTX`, `ossl_aes_gcm_siv_*` APIs, generated param decoders, `speed` toggle.
- **Risks/study notes:** API permits stateful reuse only under `speed`; misuse can break nonce-misuse-resistant assumptions.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_siv.h`
- **Purpose & integration:** AES-GCM-SIV constants, context/vtable types, and endian helpers.
- **Key symbols/config/deps:** `NONCE_SIZE=12`, `TAG_SIZE=16`, `PROV_CIPHER_HW_AES_GCM_SIV`, `GSWAP4/GSWAP8`.
- **Risks/study notes:** Fixed-size buffers and bitfields require careful maintenance when extending features.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_siv.inc.in`
- **Purpose & integration:** Template for GCM-SIV OSSL_PARAM decoders.
- **Key symbols/config/deps:** get: `KEYLEN/TAGLEN/TAG`; set: `KEYLEN/SPEED/TAG`.
- **Risks/study notes:** Parameter schema drift risk if template and call sites diverge.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_siv_hw.c`
- **Purpose & integration:** Software core of AES-GCM-SIV (key derivation, AAD accumulation, POLYVAL+CTR processing, tag generation/verification).
- **Key symbols/config/deps:** `aes_gcm_siv_initkey`, `aes_gcm_siv_encrypt/decrypt`, `aes_gcm_siv_ctr32`, EVP ECB dependency for derivation and stream blocks.
- **Risks/study notes:** Endianness/counter handling and one-time-use semantics (`used_enc/used_dec`) are critical to safety.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_gcm_siv_polyval.c`
- **Purpose & integration:** POLYVAL implementation built on existing GHASH primitives.
- **Key symbols/config/deps:** `mulx_ghash`, `byte_reverse16`, `ossl_polyval_ghash_init/hash`.
- **Risks/study notes:** Correctness hinges on byte-order transforms; good candidate for cross-implementation test vectors.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_hw.c`
- **Purpose & integration:** Main backend selector for non-AEAD AES modes (ECB/CBC/OFB/CTR), with generic and platform-accelerated paths.
- **Key symbols/config/deps:** `cipher_hw_aes_initkey`, per-mode stream function assignment, arch include switch.
- **Risks/study notes:** Large mode/enc branching tree; ensure decrypt/encrypt path selection remains mode-correct.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_hw_aesni.inc`
- **Purpose & integration:** AESNI specialization for ECB/CBC (custom) and OFB/CTR (generic handlers).
- **Key symbols/config/deps:** `cipher_hw_aesni_initkey`, `cipher_hw_aesni_cbc/ecb`, `AESNI_CAPABLE` selector.
- **Risks/study notes:** CTR uses aesni ctr32 stream pointer only in encrypt-key path; verify behavior parity vs generic.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_hw_armv8.inc`
- **Purpose & integration:** ARMv8 override wrapper that swaps in an optimized CTR function when available.
- **Key symbols/config/deps:** `cipher_hw_aes_arm_initkey`, `HWAES_ctr32_encrypt_blocks_unroll12_eor3`.
- **Risks/study notes:** Narrow-scope optimization; low algorithmic risk but capability check must remain accurate.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_hw_rv32i.inc`
- **Purpose & integration:** RISC-V32 AES backend variants keyed on ZK extension availability.
- **Key symbols/config/deps:** initkey functions for `zknd/zkne` and `zbkb+zknd+zkne`, generic mode handlers, selector macros.
- **Risks/study notes:** Extension-specific key schedule functions are central interoperability point.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_hw_rv64i.inc`
- **Purpose & integration:** RISC-V64 AES backend with scalar and vector-crypto implementations.
- **Key symbols/config/deps:** `cipher_hw_rv64i_zvkned_initkey`, per-mode stream overrides, feature gating by `RISCV_HAS_ZVKNED` and `riscv_vlen()`.
- **Risks/study notes:** Mixed fallback for AES-192 and mode-specific stream assignment is intricate.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_hw_s390x.inc`
- **Purpose & integration:** s390x specialized AES mode handlers (ECB/OFB custom; CBC/CTR generic via base key setup).
- **Key symbols/config/deps:** `s390x_km/kmo`, platform parameter blocks, feature checks by keybits.
- **Risks/study notes:** Stateful OFB byte-remnant path (`dat->num`) needs careful regression testing.

## `sources/security/openssl/providers/implementations/ciphers/cipher_aes_hw_t4.inc`
- **Purpose & integration:** SPARC T4 AES mode backend setup with key-size-specific stream functions.
- **Key symbols/config/deps:** `cipher_hw_aes_t4_initkey`, per-keysize CBC/CTR function selection, capability selector.
- **Risks/study notes:** Switch-driven function mapping is easy to mis-edit; keysize validation is essential.


# Research: sources/security/openssl/providers/implementations/signature/mac_legacy_sig.inc.in

Source group: `group-027057-6754dc992efa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/providers/implementations/signature/build.info`
- **Purpose:** Build wiring for signature implementations in provider libs, with per-algorithm GOAL variables so algorithms can be reassigned between default/fips/legacy targets independently.
- **Important symbols/config:** `$DSA_GOAL`, `$EC_GOAL`, `$RSA_GOAL`, `$MAC_GOAL`, `$LMS_GOAL`, `$ML_DSA_GOAL`, `$SLH_DSA_GOAL`; conditional `IF[{- !$disabled{...} -}]`; `DEPEND[...]` on DER header generators.
- **Dependencies:** Source-to-lib mapping plus explicit object dependencies on `prov/der_*.h` headers.
- **Integration role:** Controls which signature modules are compiled into `libdefault.a` and `libfips.a`, and gates features by configure-time disables.
- **Risks:** `slh_dsa_sig.c` is assigned to `$DSA_GOAL` instead of `$SLH_DSA_GOAL` in the shown file, which looks like a likely target-selection mistake.
- **Study notes:** This file is the quickest place to confirm provider membership and FIPS/default exposure of each signature implementation.

## FILE: `sources/security/openssl/providers/implementations/signature/dsa_sig.c`
- **Purpose:** Provider-side DSA signature implementation supporting raw sign/verify, message sign/verify, digest sign/verify, plus fixed DSA+hash sigalg variants.
- **Important symbols/config:** `PROV_DSA_CTX`; `flag_sigalg` and `flag_allow_md` state controls; `nonce_type`; `aid_buf/aid_len`; FIPS indicator macros; exported dispatch tables `ossl_dsa_signature_functions` and `ossl_dsa_*_signature_functions`.
- **Dependencies:** EVP digest APIs, low-level DSA ops (`ossl_dsa_sign_int`, `DSA_verify`), DER AlgorithmIdentifier writer (`ossl_DER_w_algorithmIdentifier_DSA_with_MD`), generated param decoders via included `dsa_sig.inc`.
- **Integration role:** Bridges EVP/provider signature dispatch to DSA keymgmt objects and parameter plumbing (`OSSL_PARAM`), including FIPS policy checks.
- **Risks:** Stateful API sequencing and mutable digest constraints are easy to misuse; signature buffer handling and message/digest mode separation depend on correct `operation` and flags.
- **Study notes:** Compare `dsa_signverify_init`, `dsa_setup_md`, and sigalg init path to understand digest locking and where runtime digest changes are blocked.

## FILE: `sources/security/openssl/providers/implementations/signature/dsa_sig.inc.in`
- **Purpose:** Template that generates OSSL_PARAM decoder helpers/lists for DSA ctx get/set paths.
- **Important symbols/config:** `produce_param_decoder(...)` for `dsa_get_ctx_params`, `dsa_set_ctx_params`, `dsa_sigalg_set_ctx_params`; includes FIPS fields (`*_CHECK`, approved indicator).
- **Dependencies:** OpenSSL paramname generation tooling (`OpenSSL::paramnames`).
- **Integration role:** Produces the structs/lists consumed by `dsa_sig.c` (`*_decoder`, `*_list`) to avoid manual OSSL_PARAM parsing.
- **Risks:** Parameter schema drift here can silently break runtime set/get behavior.
- **Study notes:** Treat this as the canonical contract for what callers may set/query on DSA signature contexts.

## FILE: `sources/security/openssl/providers/implementations/signature/ecdsa_sig.c`
- **Purpose:** Provider-side ECDSA signature engine with raw/message/digest modes and fixed ECDSA+hash sigalgs.
- **Important symbols/config:** `PROV_ECDSA_CTX`; digest metadata (`md`, `mdctx`, `mdsize`); deterministic nonce option (`nonce_type`); ACVP KAT fields (`kattest`, `kinv`, `r`); FIPS `verify_message` tracking.
- **Dependencies:** EVP digests, low-level ECDSA (`ECDSA_sign_ex`, `ECDSA_verify`), deterministic signer helper (`ossl_ecdsa_deterministic_sign`), DER writer (`ossl_DER_w_algorithmIdentifier_ECDSA_with_MD`), generated decoders from `ecdsa_sig.inc`.
- **Integration role:** Main EC signature provider implementation used for composable and fixed sigalg paths.
- **Risks:** KAT/test-only code paths and nonce behavior add complexity; digest-size checks can reject callers unexpectedly if context state is altered mid-flow.
- **Study notes:** `ecdsa_common_set_ctx_params` is key for shared FIPS/KAT/nonce handling between generic and sigalg contexts.

## FILE: `sources/security/openssl/providers/implementations/signature/ecdsa_sig.inc.in`
- **Purpose:** Parameter-decoder template for ECDSA get/set operations and sigalg-verify signature injection.
- **Important symbols/config:** Digest fields, `DIGEST_SIZE`, `NONCE_TYPE`, optional `KAT`, FIPS key/digest checks, `FIPS_VERIFY_MESSAGE`.
- **Dependencies:** `produce_param_decoder` generator.
- **Integration role:** Defines the externally visible ECDSA signature-context parameter surface.
- **Risks:** Conditional fields (`OPENSSL_NO_ACVP_TESTS`, `fips`) can differ by build and affect interoperability expectations.
- **Study notes:** Useful for auditing what can be changed at runtime versus fixed by operation mode.

## FILE: `sources/security/openssl/providers/implementations/signature/eddsa_sig.c`
- **Purpose:** Provider EdDSA implementation for Ed25519/Ed25519ph/Ed25519ctx/Ed448/Ed448ph, including message and digest wrappers.
- **Important symbols/config:** `PROV_EDDSA_CTX`; instance IDs; `instance_id_preset_flag`; `prehash_by_caller_flag`; context string handling; per-variant dispatch assembly macros.
- **Dependencies:** ECX key internals (`crypto/ecx.h`), Ed25519/Ed448 sign/verify helpers, DER writers (`der_ecx.h`), optional s390x accelerated paths, generated decoder helpers from `eddsa_sig.inc`.
- **Integration role:** Central point mapping EVP signature API variants to RFC 8032 instance semantics and provider dispatch contracts.
- **Risks:** Subtle correctness depends on instance/prehash flag combinations; preset-instance enforcement is strict and can fail unexpected caller mixes.
- **Study notes:** Start with `eddsa_setup_instance` and `eddsa_set_ctx_params_internal`; they encode most variant semantics and restrictions.

## FILE: `sources/security/openssl/providers/implementations/signature/eddsa_sig.inc.in`
- **Purpose:** Generates decoders/lists for EdDSA algorithm-id query and context/instance parameter setting.
- **Important symbols/config:** `OSSL_SIGNATURE_PARAM_INSTANCE`, `OSSL_SIGNATURE_PARAM_CONTEXT_STRING`; separate `set_variant` decoder that omits instance changes.
- **Dependencies:** Param decoder generator.
- **Integration role:** Enforces API split between generic EdDSA contexts and preset variant contexts.
- **Risks:** If callers use wrong setter surface, instance changes are rejected by design.
- **Study notes:** This file explains why variant dispatches expose different settable params than base Ed25519/Ed448 dispatches.

## FILE: `sources/security/openssl/providers/implementations/signature/lms_signature.c`
- **Purpose:** LMS signature provider implementation (verify-focused), including digest-verify wrappers.
- **Important symbols/config:** `PROV_LMS_CTX` with `LMS_KEY *key`, `EVP_MD *md`; `setdigest()` forces digest to key’s OTS digest.
- **Dependencies:** `crypto/lms_sig.h` decode/verify helpers, EVP_MD fetch, provider runtime/FIPS self-test hooks.
- **Integration role:** Integrates stateful hash-based LMS verification into signature dispatch (`VERIFY_MESSAGE_INIT`, `VERIFY`, `DIGEST_VERIFY_*`).
- **Risks:** Context does not own/refcount `key`; lifetime assumptions must be valid externally. Digest choice is constrained by key and will reject explicit mismatches.
- **Study notes:** This implementation is intentionally narrow; no sign path is exposed in this file.

## FILE: `sources/security/openssl/providers/implementations/signature/mac_legacy_sig.c`
- **Purpose:** Adapts MAC algorithms (HMAC/SipHash/Poly1305/CMAC) to signature-style digest-sign provider interface.
- **Important symbols/config:** `PROV_MAC_CTX`; per-MAC `newctx`; shared `mac_digest_sign_*`; FIPS HMAC key-size indicator controls (`hmac_keysize_check`).
- **Dependencies:** EVP_MAC APIs, `prov/macsignature.h` key wrapper (`MAC_KEY`), provider common/FIPS indicator helpers, generated param decoders from `mac_legacy_sig.inc`.
- **Integration role:** Legacy compatibility layer so MAC-backed key types participate in EVP signature workflows.
- **Risks:** Signature semantics differ from asymmetric signatures; misuse can happen if callers assume verify/recover capabilities. FIPS key-size behavior is special-cased only for HMAC.
- **Study notes:** `mac_set_ctx_params` shows where generic MAC params are passed through vs. where FIPS overrides happen.

## FILE: `sources/security/openssl/providers/implementations/signature/mac_legacy_sig.inc.in`
- **Purpose:** Template for minimal MAC-legacy ctx get/set decoders, mainly FIPS indicator and HMAC key check hooks.
- **Important symbols/config:** `OSSL_ALG_PARAM_FIPS_APPROVED_INDICATOR`, `OSSL_MAC_PARAM_KEY`, `OSSL_MAC_PARAM_FIPS_KEY_CHECK`.
- **Dependencies:** Param decoder generation toolchain.
- **Integration role:** Supplies typed decoding for `mac_get_ctx_params` and `mac_set_ctx_params`.
- **Risks:** Small schema, but mismatches directly impact FIPS signaling correctness.
- **Study notes:** This schema is intentionally sparse; most MAC tuning still flows through EVP_MAC native params.

## FILE: `sources/security/openssl/providers/implementations/signature/ml_dsa_sig.c`
- **Purpose:** Provider signature implementation for ML-DSA (44/65/87), supporting message API and digest wrappers.
- **Important symbols/config:** `PROV_ML_DSA_CTX`; context string, test entropy, deterministic mode, message encoding mode, `mu` mode, cached signature for verify-message final.
- **Dependencies:** `crypto/ml_dsa.h` primitives (`ossl_ml_dsa_sign/verify`, `*_mu_*` helpers), DER writer (`der_ml_dsa.h`), RAND, generated param decoders from `ml_dsa_sig.inc`.
- **Integration role:** Exposes PQ signature operations in provider dispatch tables for all parameter sets.
- **Risks:** Multiple operation modes (`mu`, deterministic, external test entropy) can interact in non-obvious ways; key pointer is borrowed (owned by EVP_PKEY), so lifetime assumptions matter.
- **Study notes:** `ml_dsa_set_ctx_params` defines almost all behavioral toggles; read it first when debugging behavior differences.

## FILE: `sources/security/openssl/providers/implementations/signature/ml_dsa_sig.inc.in`
- **Purpose:** Generates decoder/list code for ML-DSA set/get ctx params, with separate verify-message setter including signature input.
- **Important symbols/config:** `CONTEXT_STRING`, `TEST_ENTROPY`, `DETERMINISTIC`, `MESSAGE_ENCODING`, `MU`, and verify-message `SIGNATURE`.
- **Dependencies:** Paramname generator.
- **Integration role:** Encodes caller contract for ML-DSA behavior tuning and verify-message signature staging.
- **Risks:** Misinterpreting `MU` and message-encoding flags can produce verification mismatches.
- **Study notes:** Distinction between `ml_dsa_set_ctx_params` and `ml_dsa_verifymsg_set_ctx_params` is crucial for operation-specific param acceptance.

## FILE: `sources/security/openssl/providers/implementations/signature/rsa_sig.c`
- **Purpose:** Full RSA provider signature implementation: raw, message, digest sign/verify, verify-recover, plus fixed RSA+hash sigalg families.
- **Important symbols/config:** `PROV_RSA_CTX`; digest/mgf1 state; padding mode and PSS salt policy; lifecycle flags (`flag_allow_update/final/oneshot`); FIPS indicators and policy checks; `rsa_generate_signature_aid`.
- **Dependencies:** EVP digests, low-level RSA ops, PSS parameter helpers, DER writer (`der_rsa.h`), generated parameter decoders from `rsa_sig.inc`.
- **Integration role:** Core RSA signature backend for provider framework and all RSA digest-algorithm variants.
- **Risks:** High state-machine and parameter complexity (pad mode, digest, MGF1, saltlen, restricted PSS keys); incorrect call ordering is explicitly rejected and easy to hit.
- **Study notes:** Trace `rsa_signverify_init` → `rsa_set_ctx_params` → operation-specific `*_final` to understand most failures; this file is policy-heavy, not just crypto primitives.

## FILE: `sources/security/openssl/providers/implementations/signature/rsa_sig.inc.in`
- **Purpose:** Template that generates RSA param decoders/lists, including count-aware setters and no-digest variant.
- **Important symbols/config:** Getters for `ALGORITHM_ID`, `PAD_MODE`, `DIGEST`, `MGF1_DIGEST`, `PSS_SALTLEN`, FIPS status; setters for digest/padding/mgf1/saltlen plus FIPS check toggles.
- **Dependencies:** `produce_param_decoder` and `produce_param_decoder_with_count`.
- **Integration role:** Enables robust parsing and “param present count” behavior used in `rsa_set_ctx_params`.
- **Risks:** Duplicated fields with multiple types (`utf8_string` and `int`) increase parsing complexity.
- **Study notes:** This is the canonical shape of RSA signature tunables exposed through provider params.

## FILE: `sources/security/openssl/providers/implementations/signature/slh_dsa_sig.c`
- **Purpose:** Provider signature implementation for SLH-DSA variants (SHA2/SHAKE, 128/192/256, s/f), with sign/verify and digest wrappers.
- **Important symbols/config:** `PROV_SLH_DSA_CTX`; context string, optional per-sign randomizer (`add_random`), deterministic flag, message encoding flag, per-algorithm dispatch generation macro.
- **Dependencies:** `crypto/slh_dsa.h` sign/verify/hash ctx helpers, DER writer (`der_slh_dsa.h`), RAND, FIPS deferred self-test selection by algorithm family.
- **Integration role:** Binds many SLH-DSA parameter sets into provider signature dispatch with shared operational logic.
- **Risks:** `key` is borrowed/not owned; `hash_ctx` reinit/lifetime management must stay aligned with key changes. Randomizer length must match algorithm-specific `n`.
- **Study notes:** `slh_dsa_signverify_msg_init` and `slh_dsa_set_ctx_params` capture most behavior and validation points.

## FILE: `sources/security/openssl/providers/implementations/signature/slh_dsa_sig.inc.in`
- **Purpose:** Generates SLH-DSA set/get ctx param decoders.
- **Important symbols/config:** Setters: `CONTEXT_STRING`, `TEST_ENTROPY`, `DETERMINISTIC`, `MESSAGE_ENCODING`; getter: `ALGORITHM_ID`.
- **Dependencies:** Param decoder generation support.
- **Integration role:** Defines the runtime tuning surface for all SLH-DSA variants implemented in `slh_dsa_sig.c`.
- **Risks:** Incorrect entropy length or message-encoding parameterization will fail in set path and can be hard to diagnose without checking this schema.
- **Study notes:** Keep this side-by-side with `slh_dsa_set_ctx_params` when validating EVP-level parameter usage.


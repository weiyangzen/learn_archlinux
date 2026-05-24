# Research: sources/security/openssl/doc/man3/EVP_PKEY_digestsign_supports_digest.pod

Source group: `group-026990-96d24985d0bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/doc/man3/EVP_PKEY_check.pod`
- **Purpose:** Documents EVP key/parameter validation entry points for provider-backed key types.
- **Important symbols/configuration:** `EVP_PKEY_param_check(_quick)`, `EVP_PKEY_public_check(_quick)`, `EVP_PKEY_private_check`, `EVP_PKEY_pairwise_check`, `EVP_PKEY_check` (alias); `-2` means unsupported.
- **Dependencies/integration role:** Works through `EVP_PKEY_CTX`; behavior depends on keymgmt/provider (default vs FIPS) and key-type manpages (`RSA`, `EC`, `DH`, `DSA` validation sections).
- **Risks:** Quick checks may skip expensive checks; default provider can be less strict than FIPS; private/pairwise checks can be unbounded-time on huge attacker-supplied keys.
- **Study notes:** Use as assurance for third-party keys; often unnecessary after trusted local keygen.

### `sources/security/openssl/doc/man3/EVP_PKEY_copy_parameters.pod`
- **Purpose:** Covers parameter presence/copy and key/parameter equality checks.
- **Important symbols/configuration:** `EVP_PKEY_missing_parameters`, `EVP_PKEY_copy_parameters`, `EVP_PKEY_parameters_eq`, `EVP_PKEY_eq`; deprecated aliases `EVP_PKEY_cmp(_parameters)`.
- **Dependencies/integration role:** Key import/cert flows where parameters may be inherited from issuer/CA.
- **Risks:** Return semantics differ from many `_cmp()` APIs; provider decides exact comparison behavior; mismatched parameter assumptions can break key agreement/verification flows.
- **Study notes:** Prefer `*_eq` APIs in OpenSSL 3+; treat `-1/-2` distinctly from mismatch (`0`).

### `sources/security/openssl/doc/man3/EVP_PKEY_decapsulate.pod`
- **Purpose:** Documents KEM decapsulation with private keys.
- **Important symbols/configuration:** `EVP_PKEY_decapsulate_init`, `EVP_PKEY_auth_decapsulate_init`, `EVP_PKEY_decapsulate`; buffer-size probe via `unwrapped=NULL`; `-2` unsupported.
- **Dependencies/integration role:** Uses `EVP_PKEY_CTX` from `EVP_PKEY_CTX_new_from_pkey`; algorithm params via `OSSL_PARAM`; interoperates with `EVP_PKEY_encapsulate`.
- **Risks:** Success does not guarantee peer-equal shared secret until authenticated key confirmation; buffer length must be initialized; variable output length by algorithm.
- **Study notes:** Added auth-decapsulation in 3.2 and ML-KEM support in 3.5.

### `sources/security/openssl/doc/man3/EVP_PKEY_decrypt.pod`
- **Purpose:** Public-key decrypt API reference.
- **Important symbols/configuration:** `EVP_PKEY_decrypt_init(_ex)`, `EVP_PKEY_decrypt`; outlen two-pass pattern; provider params via `OSSL_PARAM`.
- **Dependencies/integration role:** Works with algorithm-specific ctx controls (e.g., RSA padding/digest options).
- **Risks:** PKCS#1 v1.5 Bleichenbacher side-channel handling differs before/after 3.2.0 and by provider implicit-rejection support.
- **Study notes:** For old/non-implicit-reject providers, keep constant-time error handling and error-stack handling.

### `sources/security/openssl/doc/man3/EVP_PKEY_derive.pod`
- **Purpose:** Key exchange shared-secret derivation API.
- **Important symbols/configuration:** `EVP_PKEY_derive_init(_ex)`, `EVP_PKEY_derive_set_peer(_ex)`, `EVP_PKEY_derive`, `EVP_PKEY_derive_SKEY`.
- **Dependencies/integration role:** Implicitly fetches `EVP_KEYEXCH`; provider-backed key types; optional peer validation.
- **Risks:** Skipping peer validation (`validate_peer=0`) weakens trust boundary; size probing required for dynamic output.
- **Study notes:** `EVP_PKEY_derive_SKEY` (3.6) bridges key exchange output to opaque symmetric-key APIs.

### `sources/security/openssl/doc/man3/EVP_PKEY_digestsign_supports_digest.pod`
- **Purpose:** Query whether a digest is supported for key-associated signature ops.
- **Important symbols/configuration:** `EVP_PKEY_digestsign_supports_digest(pkey, libctx, name, propq)`.
- **Dependencies/integration role:** Pre-flight capability check before `EVP_DigestSign*` setup.
- **Risks:** Digest support is provider/property dependent; negative return indicates operational failure, not “unsupported”.
- **Study notes:** Useful for adaptive algorithm negotiation and policy enforcement.

### `sources/security/openssl/doc/man3/EVP_PKEY_encapsulate.pod`
- **Purpose:** KEM encapsulation with public keys.
- **Important symbols/configuration:** `EVP_PKEY_encapsulate_init`, `EVP_PKEY_auth_encapsulate_init`, `EVP_PKEY_encapsulate`; dual outputs (`wrappedkey`, `genkey`) with two-pass sizing.
- **Dependencies/integration role:** Pairs with decapsulation API; params via `OSSL_PARAM`; mode selection via ctx controls (example `RSASVE`).
- **Risks:** Caller must manage both ciphertext and secret lengths carefully; doc text includes a small variable-name inconsistency (`wrappedlen`/`unwrapped`) that can confuse implementers.
- **Study notes:** Auth encapsulation added in 3.2; ML-KEM support in 3.5.

### `sources/security/openssl/doc/man3/EVP_PKEY_encrypt.pod`
- **Purpose:** Public-key encryption API reference.
- **Important symbols/configuration:** `EVP_PKEY_encrypt_init(_ex)`, `EVP_PKEY_encrypt`; output sizing via NULL output call.
- **Dependencies/integration role:** Requires algorithm-specific controls (e.g., RSA OAEP settings) on ctx.
- **Risks:** Misconfigured padding/digest parameters cause interop/security issues.
- **Study notes:** Can reuse one initialized ctx for multiple encrypt operations with same parameters.

### `sources/security/openssl/doc/man3/EVP_PKEY_fromdata.pod`
- **Purpose:** Constructs `EVP_PKEY` objects from caller-supplied `OSSL_PARAM` key material.
- **Important symbols/configuration:** `EVP_PKEY_fromdata_init`, `EVP_PKEY_fromdata`, `EVP_PKEY_fromdata_settable`; selections: `KEY_PARAMETERS`, `PUBLIC_KEY`, `KEYPAIR`.
- **Dependencies/integration role:** Provider-keymgmt path; per-algorithm common parameter sets in key-type manpages.
- **Risks:** Unknown params are ignored (silent misconfiguration risk); must match selection to provided fields.
- **Study notes:** Mirror of `EVP_PKEY_todata`; includes post-quantum and LMS availability/version notes.

### `sources/security/openssl/doc/man3/EVP_PKEY_get_attr.pod`
- **Purpose:** Manages `X509_ATTRIBUTE` list attached to `EVP_PKEY` (PKCS#12-oriented).
- **Important symbols/configuration:** `EVP_PKEY_get_attr_*`, `EVP_PKEY_add1_attr_*`, `EVP_PKEY_delete_attr`; duplicate attribute add is error.
- **Dependencies/integration role:** Uses X.509 attribute types and object identifiers/NIDs.
- **Risks:** Initial attribute list is NULL; many operations fail unless attrs exist; index handling errors can occur.
- **Study notes:** Primarily for legacy attribute-bearing key containers.

### `sources/security/openssl/doc/man3/EVP_PKEY_get_default_digest_nid.pod`
- **Purpose:** Retrieves default signature digest by name or NID.
- **Important symbols/configuration:** `EVP_PKEY_get_default_digest_name`, `EVP_PKEY_get_default_digest_nid`; return `1` advisory vs `2` mandatory; `NID_undef` possible.
- **Dependencies/integration role:** Signature setup helper; linked with digest-sign capability checks.
- **Risks:** NID function is documented as reliable mainly for legacy keys.
- **Study notes:** For provider-era code, prefer name/capability-based logic over legacy NID assumptions.

### `sources/security/openssl/doc/man3/EVP_PKEY_get_field_type.pod`
- **Purpose:** Returns EC/SM2 field type and point conversion form.
- **Important symbols/configuration:** `EVP_PKEY_get_field_type`, `EVP_PKEY_get_ec_point_conv_form`; NIDs for prime/binary fields.
- **Dependencies/integration role:** EC-group/encoding behavior introspection.
- **Risks:** Unsupported key types return `0`, easy to misread as valid enum.
- **Study notes:** Scope is narrow (EC/SM2 in standard providers).

### `sources/security/openssl/doc/man3/EVP_PKEY_get_group_name.pod`
- **Purpose:** Retrieves named group (curve/domain) for supported keys.
- **Important symbols/configuration:** `EVP_PKEY_get_group_name(pkey, gname, gname_sz, gname_len)`.
- **Dependencies/integration role:** Used in policy checks, diagnostics, and key-agreement compatibility.
- **Risks:** Optional outputs can be NULL; unsupported types return 0.
- **Study notes:** Standard support covers DH/EC/SM2.

### `sources/security/openssl/doc/man3/EVP_PKEY_get_size.pod`
- **Purpose:** Key metadata: max op output size, key bits, security bits, PQ security category.
- **Important symbols/configuration:** `EVP_PKEY_get_size/bits/security_bits/security_category`; aliases kept for old names.
- **Dependencies/integration role:** Buffer planning for sign/encrypt/decrypt/derive; maps to keymgmt params.
- **Risks:** `get_size()` is upper-bound/preliminary for many ops; not correct for all APIs (explicit warning for `EVP_DigestSignFinal`).
- **Study notes:** Security category API is new (3.6), classical algorithms return category 0.

### `sources/security/openssl/doc/man3/EVP_PKEY_gettable_params.pod`
- **Purpose:** Reads provider-side key parameters generically and with typed helpers.
- **Important symbols/configuration:** `EVP_PKEY_gettable_params`, `EVP_PKEY_get_params`, typed getters for int/size_t/BN/UTF8/octet.
- **Dependencies/integration role:** Key introspection across provider keymgmt implementations.
- **Risks:** Integer truncation/fit failures; buffer sizing pitfalls for string/octet getters.
- **Study notes:** Use “probe with NULL buffer + out_len” pattern for safe allocations.

### `sources/security/openssl/doc/man3/EVP_PKEY_is_a.pod`
- **Purpose:** Key type/capability discovery.
- **Important symbols/configuration:** `EVP_PKEY_is_a`, `EVP_PKEY_can_sign`, `EVP_PKEY_type_names_do_all`, `EVP_PKEY_get0_*`.
- **Dependencies/integration role:** Provider naming/synonym model and keymgmt/provider introspection.
- **Risks:** `can_sign` checks key type capability only, not private-key presence.
- **Study notes:** Prefer this over legacy NID checks in provider-first code.

### `sources/security/openssl/doc/man3/EVP_PKEY_keygen.pod`
- **Purpose:** Key/domain-parameter generation APIs, including callback progress hooks and quick helper.
- **Important symbols/configuration:** `EVP_PKEY_keygen_init`, `EVP_PKEY_paramgen_init`, `EVP_PKEY_generate`, `EVP_PKEY_Q_keygen`, callback/data accessors.
- **Dependencies/integration role:** Provider-backed generation with ctx params/ctrls; ties to algorithm-specific keygen controls.
- **Risks:** Varargs `Q_keygen` is convenient but limited/fragile across key types; callback semantics are algorithm-specific.
- **Study notes:** `EVP_PKEY_generate` is modern unified call; older `keygen/paramgen` retained for compatibility.

### `sources/security/openssl/doc/man3/EVP_PKEY_new.pod`
- **Purpose:** Core `EVP_PKEY` lifecycle plus raw key import/export helpers.
- **Important symbols/configuration:** allocation/refcount APIs, raw private/public constructors (`*_raw_*_key(_ex)`), raw getters, deprecated `EVP_PKEY_new_CMAC_key`.
- **Dependencies/integration role:** Bridges legacy and provider key models; interacts with libctx/property query/provider availability.
- **Risks:** `EVP_PKEY_dup` fails for raw keys; MAC-via-`EVP_PKEY` path is legacy; cross-libctx key sharing requires provider import/export support.
- **Study notes:** Prefer provider-native construction (`fromdata`, decoder, encoded public key APIs) for modern code.

### `sources/security/openssl/doc/man3/EVP_PKEY_print_private.pod`
- **Purpose:** Human-readable printing of public/private/parameter key components.
- **Important symbols/configuration:** BIO and FILE variants; `indent`; optional `ASN1_PCTX`.
- **Dependencies/integration role:** Diagnostics/CLI-like output paths.
- **Risks:** Sensitive output leakage if private printing is used in logs.
- **Study notes:** Function prints only components present in key object.

### `sources/security/openssl/doc/man3/EVP_PKEY_set1_RSA.pod`
- **Purpose:** Legacy key assignment/getter APIs and key type/NID helpers.
- **Important symbols/configuration:** `EVP_PKEY_get_id/base_id/type`; many `set1/get1/get0/assign_*` APIs deprecated since 3.0.
- **Dependencies/integration role:** Compatibility bridge for legacy internal key representations.
- **Risks:** Cached legacy copies can diverge from provider-managed keys; type/NID APIs unreliable for provider-only keys.
- **Study notes:** Prefer `EVP_PKEY_is_a`, `EVP_PKEY_get_params`, OSSL_DECODER/ENCODER, and `EVP_PKEY_fromdata`.

### `sources/security/openssl/doc/man3/EVP_PKEY_set1_encoded_public_key.pod`
- **Purpose:** Set/get encoded public key bytes inside an `EVP_PKEY`.
- **Important symbols/configuration:** `EVP_PKEY_set1_encoded_public_key`, `EVP_PKEY_get1_encoded_public_key`; deprecated TLS encodedpoint aliases.
- **Dependencies/integration role:** Peer-key provisioning for derive/KEM without full key parsing stack.
- **Risks:** Algorithm-specific encoding requirements are strict; parameters are not set by this call.
- **Study notes:** Typical flow: create key object, copy/set params, then set encoded pubkey.

### `sources/security/openssl/doc/man3/EVP_PKEY_set_type.pod`
- **Purpose:** Re-typing/resetting an `EVP_PKEY` to legacy or provider keymgmt type.
- **Important symbols/configuration:** `EVP_PKEY_set_type`, `EVP_PKEY_set_type_str`, `EVP_PKEY_set_type_by_keymgmt`.
- **Dependencies/integration role:** Internal object mutation API used when constructing/managing key containers.
- **Risks:** Clears previous key data/methods; provider-keymgmt path yields numeric ID `EVP_PKEY_NONE`.
- **Study notes:** Prefer higher-level constructors unless explicit type reset is required.

### `sources/security/openssl/doc/man3/EVP_PKEY_settable_params.pod`
- **Purpose:** Generic setters for provider-side key parameters.
- **Important symbols/configuration:** `EVP_PKEY_settable_params`, `EVP_PKEY_set_params`, typed setters for int/size_t/BN/string/octet.
- **Dependencies/integration role:** Complements gettable/getters and algorithm-specific parameter policies.
- **Risks:** Works only with provider-side keys; unsupported key names silently fail via return code only.
- **Study notes:** Inspect settable schema first to avoid provider-specific mismatch.

### `sources/security/openssl/doc/man3/EVP_PKEY_sign.pod`
- **Purpose:** Modern signature APIs for pre-hashed and message-signing workflows.
- **Important symbols/configuration:** init variants (`init`, `_ex`, `_ex2`), message mode (`sign_message_init/update/final`), one-shot `EVP_PKEY_sign`.
- **Dependencies/integration role:** `EVP_SIGNATURE` fetch model, ctx params, provider-defined algorithm behavior.
- **Risks:** Easy confusion between “digest input” and “message input” modes; cannot combine arbitrary sign+hash by params (must use `EVP_DigestSign*` for that).
- **Study notes:** `*_ex2` and message APIs (3.4) are key to composite algorithms like `RSA-SHA256`.

### `sources/security/openssl/doc/man3/EVP_PKEY_todata.pod`
- **Purpose:** Exports key components as `OSSL_PARAM` (persistent array or callback stream).
- **Important symbols/configuration:** `EVP_PKEY_todata`, `EVP_PKEY_export`, selection flags shared with `fromdata`.
- **Dependencies/integration role:** Provider-keymgmt serialization/introspection; mirror of `EVP_PKEY_fromdata`.
- **Risks:** Callback params in `EVP_PKEY_export` are transient; caller must copy data.
- **Study notes:** Use `OSSL_PARAM_clear_free` for sensitive exported key material.

### `sources/security/openssl/doc/man3/EVP_PKEY_verify.pod`
- **Purpose:** Signature verification APIs (digest-mode and message-mode).
- **Important symbols/configuration:** `verify_init(_ex/_ex2)`, `verify_message_init/update/final`, `EVP_PKEY_CTX_set_signature`, one-shot `EVP_PKEY_verify`.
- **Dependencies/integration role:** `EVP_SIGNATURE` fetch model and provider-specific input treatment.
- **Risks:** Return `0` from verify/final means signature mismatch (not generic fatal error); API mode confusion mirrors sign API risks.
- **Study notes:** Streamed verification requires explicit signature injection via `EVP_PKEY_CTX_set_signature`.

### `sources/security/openssl/doc/man3/EVP_PKEY_verify_recover.pod`
- **Purpose:** Recovers signed payload (where algorithm supports it), not just validity check.
- **Important symbols/configuration:** `verify_recover_init(_ex/_ex2)`, `EVP_PKEY_verify_recover`.
- **Dependencies/integration role:** Typically RSA PKCS#1 style workflows; provider-signature implementations.
- **Risks:** Supported only by specific schemes; easy to misuse where simple verify is sufficient.
- **Study notes:** Keep separate from “verify boolean” mental model; this returns recovered bytes.

### `sources/security/openssl/doc/man3/EVP_RAND.pod`
- **Purpose:** Provider-era high-level random/DRBG framework APIs.
- **Important symbols/configuration:** fetch/free/ref, ctx lifecycle, instantiate/generate/reseed/uninstantiate, locking, params, states (`UNINITIALISED/READY/ERROR`).
- **Dependencies/integration role:** NIST SP 800-90A/C aligned DRBG operation; provider rand implementations; parent-child RNG chains.
- **Risks:** Prediction resistance overuse can heavily impact multithreaded performance; missing locking on shared parent chains risks thread-safety bugs.
- **Study notes:** Use `RAND_bytes` for simple use; drop to EVP_RAND only for advanced control/policy/inspection.

### `sources/security/openssl/doc/man3/EVP_SIGNATURE.pod`
- **Purpose:** Fetch/introspect signature algorithm method objects.
- **Important symbols/configuration:** `EVP_SIGNATURE_fetch/free/up_ref/is_a/get0_*`, names iteration, ctx param schemas, `EVP_SIGNATURE_has_message_update`.
- **Dependencies/integration role:** Feeds `EVP_PKEY_sign/verify*_ex2` and message streaming capability detection.
- **Risks:** Provider/property changes alter what is fetched and capabilities exposed.
- **Study notes:** Good for dynamic capability routing before binding `EVP_PKEY_CTX`.

### `sources/security/openssl/doc/man3/EVP_SKEY.pod`
- **Purpose:** Opaque symmetric key object API (provider-managed secret key lifecycle).
- **Important symbols/configuration:** generate/import/export/raw-getters/type/provider introspection, provider migration `EVP_SKEY_to_provider`, selections.
- **Dependencies/integration role:** Built atop `EVP_SKEYMGMT`; complements newer provider-native symmetric key handling.
- **Risks:** Exportability depends on provider policy; raw key access may fail by design.
- **Study notes:** New API (3.5+), with `import_SKEYMGMT` added in 4.0.

### `sources/security/openssl/doc/man3/EVP_SKEYMGMT.pod`
- **Purpose:** Method-object API for symmetric key management implementations.
- **Important symbols/configuration:** fetch/free/ref, provider/name/description, alias checks, iteration, settable param schemas for generate/import.
- **Dependencies/integration role:** Foundation for `EVP_SKEY` operations and provider-based secret key transport.
- **Risks:** Mostly internal-style object; misuse likely if treated as direct crypto operation API.
- **Study notes:** Enables policy-aware discovery of provider-specific secret-key management capabilities.

### `sources/security/openssl/doc/man3/EVP_SealInit.pod`
- **Purpose:** Legacy envelope encryption helper (random symmetric key + RSA key transport).
- **Important symbols/configuration:** `EVP_SealInit/Update/Final`; per-recipient encrypted key arrays `ek/ekl`.
- **Dependencies/integration role:** Uses symmetric cipher APIs plus RSA public-key transport.
- **Risks:** Public key must be RSA; RNG seeding failure breaks operation; legacy pattern compared with modern KEM/hybrid designs.
- **Study notes:** Useful for compatibility; newer designs typically use explicit KEM + AEAD composition.

### `sources/security/openssl/doc/man3/EVP_SignInit.pod`
- **Purpose:** Legacy digest-then-sign interface.
- **Important symbols/configuration:** `EVP_SignInit_ex/Update/Final(_ex)`; `impl` must be NULL; uses `EVP_PKEY_get_size` for sig buffer.
- **Dependencies/integration role:** Wrapper around digest ctx + key-based signing.
- **Risks:** Limited parameter control; key/digest incompatibility discovered late; continuation depends on provider ctx-dup support.
- **Study notes:** Prefer modern `EVP_DigestSign*` / `EVP_PKEY_sign*` APIs for new code.

### `sources/security/openssl/doc/man3/EVP_VerifyInit.pod`
- **Purpose:** Legacy digest-then-verify interface.
- **Important symbols/configuration:** `EVP_VerifyInit_ex/Update/Final(_ex)`; return tri-state on final (`1` valid, `0` invalid, `<0` error).
- **Dependencies/integration role:** Mirrors legacy sign path.
- **Risks:** Same continuation/provider-dup caveat as signing; docs contain legacy bug-note text inconsistencies.
- **Study notes:** Prefer `EVP_DigestVerify*` / `EVP_PKEY_verify*` in modern code.

### `sources/security/openssl/doc/man3/EVP_aes_128_gcm.pod`
- **Purpose:** Legacy convenience getters for AES cipher variants/modes.
- **Important symbols/configuration:** CBC/CFB/OFB/CTR/ECB, AEAD modes (`CCM/GCM/OCB`), wrap/wrap_pad, XTS, TLS-only `cbc_hmac_sha*`.
- **Dependencies/integration role:** Feed `EVP_CIPHER_CTX`; modern alternative is `EVP_CIPHER_fetch("AES", ...)`.
- **Risks:** TLS-special ciphers are not generic AEAD APIs; XTS non-streaming constraint and doubled key size requirements.
- **Study notes:** Fetch-based APIs preferred for performance/property control.

### `sources/security/openssl/doc/man3/EVP_aria_128_gcm.pod`
- **Purpose:** ARIA cipher convenience getters across standard and AEAD-like modes.
- **Important symbols/configuration:** ARIA CBC/CFB/OFB/CTR/ECB + `CCM/GCM`.
- **Dependencies/integration role:** Used with `EVP_EncryptInit` workflows.
- **Risks:** AEAD modes require extra ctrl/parameter handling.
- **Study notes:** Prefer fetched `EVP_CIPHER-ARIA` for performance/flexibility.

### `sources/security/openssl/doc/man3/EVP_bf_cbc.pod`
- **Purpose:** Blowfish cipher convenience getters.
- **Important symbols/configuration:** `EVP_bf_*` modes; variable key length.
- **Dependencies/integration role:** Legacy symmetric cipher support.
- **Risks:** Blowfish is legacy; keying/mode misuse risk and weaker policy posture in modern systems.
- **Study notes:** Use fetch API when compatibility requires Blowfish.

### `sources/security/openssl/doc/man3/EVP_blake2b512.pod`
- **Purpose:** BLAKE2 digest convenience getters.
- **Important symbols/configuration:** `EVP_blake2s256`, `EVP_blake2b512`; variable-length support only via fetched/provider API.
- **Dependencies/integration role:** `EVP_MD` digest pipeline.
- **Risks:** Convenience functions hide variable-output capabilities.
- **Study notes:** Use `EVP_MD_fetch` + params for customizable digest lengths.

### `sources/security/openssl/doc/man3/EVP_camellia_128_ecb.pod`
- **Purpose:** Camellia cipher convenience getters for common modes.
- **Important symbols/configuration:** 128/192/256-bit Camellia across CBC/CFB*/CTR/ECB/OFB.
- **Dependencies/integration role:** Legacy/compatibility cipher plumbing via EVP.
- **Risks:** Mode misuse risks (ECB/unauthenticated modes).
- **Study notes:** Prefer fetched `EVP_CIPHER-CAMELLIA`.

### `sources/security/openssl/doc/man3/EVP_cast5_cbc.pod`
- **Purpose:** CAST5 cipher convenience getters.
- **Important symbols/configuration:** `EVP_cast5_*`; variable key length.
- **Dependencies/integration role:** Compatibility with old protocols/data.
- **Risks:** Legacy cipher, generally not preferred for new designs.
- **Study notes:** Fetch API recommended when CAST is unavoidable.

### `sources/security/openssl/doc/man3/EVP_chacha20.pod`
- **Purpose:** ChaCha20 and ChaCha20-Poly1305 cipher getters.
- **Important symbols/configuration:** raw `EVP_chacha20` nonce/counter IV encoding note; AEAD `EVP_chacha20_poly1305` with AAD/tag.
- **Dependencies/integration role:** Modern stream/AEAD symmetric encryption paths.
- **Risks:** Counter/nonce formatting confusion for raw ChaCha20 can cause nonce reuse or interop bugs.
- **Study notes:** Prefer AEAD variant for authenticated encryption.

### `sources/security/openssl/doc/man3/EVP_des_cbc.pod`
- **Purpose:** DES/3DES convenience getters including wrap.
- **Important symbols/configuration:** DES, 2-key 3DES, 3-key 3DES modes; `EVP_des_ede3_wrap`.
- **Dependencies/integration role:** Legacy provider or external provider may be required for some DES variants.
- **Risks:** DES-family cryptographic weakness and policy deprecation; provider availability surprises.
- **Study notes:** Use only for legacy compatibility/migration.

### `sources/security/openssl/doc/man3/EVP_desx_cbc.pod`
- **Purpose:** DES-X CBC convenience getter.
- **Important symbols/configuration:** `EVP_desx_cbc`; default provider does not supply it.
- **Dependencies/integration role:** Requires legacy/alternate provider.
- **Risks:** Legacy algorithm and provider-dependency.
- **Study notes:** Migration target should be modern AEAD ciphers.

### `sources/security/openssl/doc/man3/EVP_idea_cbc.pod`
- **Purpose:** IDEA cipher convenience getters.
- **Important symbols/configuration:** CBC/CFB/ECB/OFB variants.
- **Dependencies/integration role:** Compatibility-only cipher path.
- **Risks:** Legacy algorithm/security and deployment constraints.
- **Study notes:** Prefer fetched modern ciphers unless interoperability mandates IDEA.

### `sources/security/openssl/doc/man3/EVP_md2.pod`
- **Purpose:** MD2 digest convenience getter.
- **Important symbols/configuration:** `EVP_md2`; legacy provider only.
- **Dependencies/integration role:** Old-format compatibility hashing.
- **Risks:** Obsolete digest with weak security posture and provider gating.
- **Study notes:** Keep only for parsing/verifying historical artifacts.

### `sources/security/openssl/doc/man3/EVP_md4.pod`
- **Purpose:** MD4 digest convenience getter.
- **Important symbols/configuration:** `EVP_md4`; legacy provider only.
- **Dependencies/integration role:** Legacy protocol/file compatibility.
- **Risks:** Broken/obsolete digest.
- **Study notes:** Prefer SHA-2/3 for all new uses.

### `sources/security/openssl/doc/man3/EVP_md5.pod`
- **Purpose:** MD5 and MD5-SHA1 digest getters.
- **Important symbols/configuration:** `EVP_md5`, `EVP_md5_sha1` (SSLv3 context).
- **Dependencies/integration role:** Legacy TLS/compatibility hashing.
- **Risks:** MD5 is cryptographically compromised; `md5_sha1` not for general-purpose use.
- **Study notes:** Strongly prefer SHA-2/SHA-3 alternatives.

### `sources/security/openssl/doc/man3/EVP_mdc2.pod`
- **Purpose:** MDC2 digest getter.
- **Important symbols/configuration:** `EVP_mdc2`; legacy provider only.
- **Dependencies/integration role:** Standards/legacy environments needing MDC2.
- **Risks:** Legacy algorithm and DES-based construction.
- **Study notes:** Modern systems should avoid new MDC2 dependencies.

### `sources/security/openssl/doc/man3/EVP_rc2_cbc.pod`
- **Purpose:** RC2 cipher getters, including old fixed-key-length helpers.
- **Important symbols/configuration:** `EVP_rc2_*`; effective key bits controls; obsolete `rc2_40/64_cbc`.
- **Dependencies/integration role:** Compatibility cipher support.
- **Risks:** Weak/legacy cipher; obsolete helper APIs encourage brittle defaults.
- **Study notes:** Use generic RC2 + explicit ctx controls if forced to support RC2.

### `sources/security/openssl/doc/man3/EVP_rc4.pod`
- **Purpose:** RC4 cipher getters and RC4-HMAC-MD5.
- **Important symbols/configuration:** `EVP_rc4`, `EVP_rc4_40` (obsolete), `EVP_rc4_hmac_md5` (TLS-special).
- **Dependencies/integration role:** Legacy-only stream cipher compatibility.
- **Risks:** RC4 is insecure and deprecated; TLS-special variant is not general AEAD.
- **Study notes:** Remove from modern cryptographic profiles.

### `sources/security/openssl/doc/man3/EVP_rc5_32_12_16_cbc.pod`
- **Purpose:** RC5 cipher getters with round/key-length controls.
- **Important symbols/configuration:** `EVP_rc5_32_12_16_*`; ctrl ops for RC5 rounds.
- **Dependencies/integration role:** Old compatibility stacks.
- **Risks:** Legacy cipher complexity (round-setting) increases misconfiguration chance.
- **Study notes:** Prefer modern ciphers; keep only when required by legacy data/protocols.

### `sources/security/openssl/doc/man3/EVP_ripemd160.pod`
- **Purpose:** RIPEMD-160 digest getter.
- **Important symbols/configuration:** `EVP_ripemd160`; legacy provider only.
- **Dependencies/integration role:** Compatibility with historical PKI/blockchain/protocol artifacts.
- **Risks:** Legacy provider dependency and weaker modern policy acceptance.
- **Study notes:** Avoid for new security designs.

### `sources/security/openssl/doc/man3/EVP_seed_cbc.pod`
- **Purpose:** SEED cipher convenience getters.
- **Important symbols/configuration:** 128-bit key/block variants in CBC/CFB/ECB/OFB.
- **Dependencies/integration role:** Regional/legacy interoperability.
- **Risks:** Unauthenticated mode misuse risk.
- **Study notes:** Prefer fetched API and AEAD where possible.

### `sources/security/openssl/doc/man3/EVP_set_default_properties.pod`
- **Purpose:** Controls default property query strings for future EVP fetches.
- **Important symbols/configuration:** `EVP_set_default_properties`, `EVP_get1_default_properties`, `EVP_default_properties_enable_fips`, `_is_fips_enabled`.
- **Dependencies/integration role:** Global-per-libctx algorithm selection policy (implicit and explicit fetch).
- **Risks:** Not thread-safe during mutation; incorrect global property policy can silently alter algorithm/provider choice.
- **Study notes:** Set once during libctx initialization; audit property strings carefully.

### `sources/security/openssl/doc/man3/EVP_sha1.pod`
- **Purpose:** SHA-1 digest convenience getter.
- **Important symbols/configuration:** `EVP_sha1`.
- **Dependencies/integration role:** Legacy signature/protocol compatibility.
- **Risks:** SHA-1 collision concerns make it unsuitable for new signature/security contexts.
- **Study notes:** Keep mainly for compatibility verification paths.

### `sources/security/openssl/doc/man3/EVP_sha224.pod`
- **Purpose:** SHA-2 family digest getters.
- **Important symbols/configuration:** `EVP_sha224/256/384/512`, `EVP_sha512_224`, `EVP_sha512_256`.
- **Dependencies/integration role:** Mainstream modern digest selection.
- **Risks:** Confusing truncated SHA-512 variants with SHA-224/256 despite equal output sizes.
- **Study notes:** Use exact algorithm identifiers in protocol specs/interoperability code.

### `sources/security/openssl/doc/man3/EVP_sha3_224.pod`
- **Purpose:** SHA-3 and SHAKE digest/XOF getters.
- **Important symbols/configuration:** `EVP_sha3_*`, `EVP_shake128/256`.
- **Dependencies/integration role:** Modern hash/XOF workflows.
- **Risks:** XOF output length handling differs from fixed-length digests.
- **Study notes:** Fetch-based APIs are best when customizing XOF output length.

### `sources/security/openssl/doc/man3/EVP_sm3.pod`
- **Purpose:** SM3 digest getter.
- **Important symbols/configuration:** `EVP_sm3`.
- **Dependencies/integration role:** Chinese GM/T and GB/T ecosystem compatibility.
- **Risks:** Regional compliance vs global interoperability considerations.
- **Study notes:** Verify policy/provider availability in target deployments.

### `sources/security/openssl/doc/man3/EVP_sm4_cbc.pod`
- **Purpose:** SM4 cipher getters.
- **Important symbols/configuration:** `EVP_sm4_{cbc,ecb,cfb,cfb128,ofb,ctr}`.
- **Dependencies/integration role:** Chinese cryptographic standards interoperability.
- **Risks:** Non-AEAD modes require separate integrity/authentication design.
- **Study notes:** Prefer AEAD constructions when protocol allows.

### `sources/security/openssl/doc/man3/EVP_whirlpool.pod`
- **Purpose:** WHIRLPOOL digest getter.
- **Important symbols/configuration:** `EVP_whirlpool`; legacy provider only.
- **Dependencies/integration role:** Historical compatibility hashing.
- **Risks:** Legacy provider dependency and limited modern adoption.
- **Study notes:** Avoid introducing new WHIRLPOOL usage.

### `sources/security/openssl/doc/man3/GENERAL_NAME.pod`
- **Purpose:** Utility to create `GENERAL_NAME` from `X509_NAME`.
- **Important symbols/configuration:** `GENERAL_NAME_set1_X509_NAME` creates `GEN_DIRNAME`.
- **Dependencies/integration role:** X.509 extension/name handling internals.
- **Risks:** Caller must manage target pointer ownership/lifecycle correctly.
- **Study notes:** Added in 3.4; useful for SAN/general-name construction helpers.

### `sources/security/openssl/doc/man3/HMAC.pod`
- **Purpose:** HMAC one-shot and deprecated context-based APIs.
- **Important symbols/configuration:** one-shot `HMAC()` (still present), deprecated `HMAC_CTX_*`, `HMAC_Init_ex/Update/Final`; recommends `EVP_MAC`.
- **Dependencies/integration role:** Message authentication layer; digest dependency via `EVP_MD`.
- **Risks:** `HMAC(..., md=NULL)` static buffer is not thread-safe; legacy APIs deprecated; no variable-length XOF digest support.
- **Study notes:** Migrate to `EVP_MAC`/`EVP_Q_mac` for provider/libctx-aware code.

### `sources/security/openssl/doc/man3/MD5.pod`
- **Purpose:** Deprecated low-level MD2/MD4/MD5 direct hashing APIs.
- **Important symbols/configuration:** `MD2/MD4/MD5` and `*_Init/Update/Final`; all deprecated in 3.0.
- **Dependencies/integration role:** Legacy compatibility with old codebases.
- **Risks:** Weak algorithms and low-level API use; static-buffer one-shots have thread-safety caveats.
- **Study notes:** Replace with `EVP_Digest*` and stronger hash families.

### `sources/security/openssl/doc/man3/MDC2_Init.pod`
- **Purpose:** Deprecated low-level MDC2 APIs.
- **Important symbols/configuration:** `MDC2`, `MDC2_Init/Update/Final`; deprecated in 3.0.
- **Dependencies/integration role:** Legacy DES-based hash compatibility.
- **Risks:** Obsolete algorithm and API surface.
- **Study notes:** Use `EVP_Digest*` if MDC2 compatibility is unavoidable.

### `sources/security/openssl/doc/man3/NCONF_new_ex.pod`
- **Purpose:** Manual config object creation/loading and section inspection.
- **Important symbols/configuration:** `NCONF_new_ex/new/free/default/load/get0_libctx/get_section/get_section_names`.
- **Dependencies/integration role:** OpenSSL configuration parsing with optional libctx association.
- **Risks:** Returned section/name stacks have ownership/lifetime rules tied to `CONF`; not thread-synchronization primitives.
- **Study notes:** Useful when app needs direct config parsing outside module loader flows.

### `sources/security/openssl/doc/man3/OBJ_nid2obj.pod`
- **Purpose:** ASN.1 OID/NID conversion, lookup, creation, and comparison utilities.
- **Important symbols/configuration:** `OBJ_nid2obj`, `OBJ_obj2nid`, name↔NID helpers, `OBJ_txt2obj/obj2txt`, `OBJ_create`, `OBJ_add_sigid`, deprecated `OBJ_cleanup`.
- **Dependencies/integration role:** Core identity mapping for algorithms, X.509 fields, ASN.1 encoding.
- **Risks:** Mixed static/dynamic object ownership semantics; `NID_undef` handling is critical; historical thread-safety caveat for older versions.
- **Study notes:** Treat returned names/OIDs as constants in app logic; use numeric OID forms for portability where names may vary.


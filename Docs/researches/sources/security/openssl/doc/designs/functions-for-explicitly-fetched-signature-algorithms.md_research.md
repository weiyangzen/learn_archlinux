# Research: sources/security/openssl/doc/designs/functions-for-explicitly-fetched-signature-algorithms.md

Source group: `group-026970-8ab19d58b7a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/designs/ML-KEM.md`
- **Purpose:** OpenSSL-specific design for FIPS 203 ML-KEM (512/768/1024), including key formats, EVP exposure, and constant-time behavior expectations.
- **Important symbols/config:** `ML-KEM-512/768/1024`, TLS groups `MLKEM512/768/1024`, `OSSL_PKEY_PARAM_ML_KEM_SEED`, `OSSL_KEM_PARAM_IKME`, EVP KEM APIs.
- **Dependencies:** FIPS 203; SHA3-256/SHA3-512/SHAKE128/SHAKE256 prefetch in key objects; EVP keymgmt/KEM provider layers.
- **Integration role:** Bridges provider-facing ML-KEM internals with public EVP APIs; normalizes buffer-size validation and key/ciphertext/shared-secret handling.
- **Risks:** Memory/perf tradeoff from eager matrix materialization; private-key format split (extended vs seed-based) still evolving; decapsulation must preserve success-path behavior to avoid CCA leaks.
- **Study notes:** Trace where synthetic shared secret is produced on decap failure and where SHA3 failure is treated as exceptional.

## `sources/security/openssl/doc/designs/ech-api.md`
- **Purpose:** API and design notes for RFC 9849 ECH in OpenSSL 4.0.
- **Important symbols/config:** `OSSL_ECHSTORE`, `SSL_set1_echstore`, `SSL_set1_ech_config_list`, `SSL_ech_get1_status`, `SSL_OP_ECH_*`, `OPENSSL_NO_ECH`.
- **Dependencies:** HPKE (RFC 9180), ECH PEM format (RFC 9934), TLS stack integration, DNS-delivered ECHConfigList parsing.
- **Integration role:** Adds client/server ECH config lifecycle, retry-config handling, GREASE controls, and status/callback observability.
- **Risks:** Custom extensions currently exposed via outer CH compression path; split-mode not implemented (only backend compatibility); operational complexity around hourly key rotation and retry configs.
- **Study notes:** Map `OSSL_ECHSTORE` entry lifecycle (`read/new/downselect/flush`) to real server reload workflows.

## `sources/security/openssl/doc/designs/evp-cipher-pipeline.md`
- **Purpose:** Restore/modernize cipher pipelining for provider ciphers (post-ENGINE world).
- **Important symbols/config:** `EVP_CIPHER_can_pipeline`, `EVP_CipherPipeline{EncryptInit,DecryptInit,Update,Final}`, `OSSL_CIPHER_PARAM_PIPELINE_AEAD_TAG`.
- **Dependencies:** Provider dispatch support for pipeline functions; EVP_CIPHER_CTX storage of `numpipes`; AEAD parameter plumbing.
- **Integration role:** Enables multi-buffer parallel encryption/decryption with provider-native acceleration (especially for hardware).
- **Risks:** Dual legacy/provider pipeline API coexistence can confuse callers; strict array-length coupling to `numpipes`; AEAD tag API shape must stay consistent.
- **Study notes:** Verify how libssl pipeline usage maps onto new EVP pipeline functions vs legacy ENGINE ctrl path.

## `sources/security/openssl/doc/designs/evp_skey.md`
- **Purpose:** Introduce opaque symmetric key object (`EVP_SKEY`) for non-exportable/provider-backed keys.
- **Important symbols/config:** `EVP_SKEY_generate/import/import_raw_key/export`, `EVP_CipherInit_SKEY`, `EVP_MAC_init_SKEY`, `EVP_PKEY_derive_SKEY`, `EVP_KDF_derive_SKEY`.
- **Dependencies:** New `EVP_SKEYMGMT` provider-side key management; OSSL_PARAM-based import/export semantics.
- **Integration role:** Decouples symmetric-key use from raw byte buffers, enabling TPM/PKCS#11-like workflows.
- **Risks:** Cross-provider operation depends on successful export/import bridge; typed vs generic secret semantics may fragment usage.
- **Study notes:** Identify expected selection bits/params contracts for exportability and per-algorithm compatibility checks.

## `sources/security/openssl/doc/designs/evp_skey_multi.md`
- **Purpose:** API for simultaneous derivation/retrieval of multiple `EVP_SKEY` objects (+ IVs) from one KDF transaction.
- **Important symbols/config:** `EVP_KDF_derive_SKEYs`, `EVP_KDF_CTX_get0_SKEY/get1_SKEY`, `EVP_KDF_CTX_get0_IV`; provider hooks `kdf_derive_multi`, `kdf_get_skey`, `kdf_get_iv`.
- **Dependencies:** `EVP_KDF_CTX` as container of derived opaque material; provider-defined `purpose` names.
- **Integration role:** Supports TLS-style multi-key derivation without flattening into one raw buffer.
- **Risks:** Purpose-name contract must be documented per KDF; ownership/lifetime from `get0` vs `get1` must be precise.
- **Study notes:** Check how existing TLS KDF code would label purposes and expose defaults when params omitted.

## `sources/security/openssl/doc/designs/fast-param-find.md`
- **Purpose:** Proposal for generating fast, structured OSSL_PARAM get/set handlers from declarative metadata.
- **Important symbols/config:** Perl generator `produce_param_handlers`, per-param attrs (`type`, `ctype`, `access`, `field`, `sanitycheck`, `setaction`, `getaction`, flags like `readonly`, `unpublished`).
- **Dependencies:** `util/perl/OpenSSL/paramnames.pm`; OSSL_PARAM accessor/setter APIs.
- **Integration role:** Reduces boilerplate and improves param decode speed via generated lookup/switch code.
- **Risks:** Generated-code correctness and maintainability; mismatch between declared types and actual provider expectations.
- **Study notes:** Compare proposal output against current hand-written param handlers in major KDF/cipher providers.

## `sources/security/openssl/doc/designs/fetching-composite-algorithms.md`
- **Purpose:** Fill missing support for *using* explicitly fetched composite asymmetric algorithms.
- **Important symbols/config:** New init APIs: `EVP_PKEY_{sign,verify,verify_recover}_init_ex2`, `EVP_PKEY_{encrypt,decrypt}_init_ex2`, `EVP_PKEY_derive_init_ex2`.
- **Dependencies:** Provider-declared composite algorithms (`OSSL_ALGORITHM`) and operation-specific design follow-ons.
- **Integration role:** Aligns asymmetric operations with explicit-fetch model already available in other EVP domains.
- **Risks:** Partial provider adoption leaves discoverability/use inconsistencies; behavior differences vs implicit fetching.
- **Study notes:** Track companion design docs for asym-cipher/keyexch details to confirm full end-to-end API semantics.

## `sources/security/openssl/doc/designs/fips_deferred_tests.md`
- **Purpose:** Move FIPS algorithm self-tests from eager provider-load execution to first-use deferred execution.
- **Important symbols/config:** `FIPS_deferred_self_tests()`, `FIPS_kat_deferred()`, `FIPS_DEFERRED_TEST` state/dependency/equivalency model.
- **Dependencies:** FIPS 140-3 IG 10.3.A; global lock + thread-local recursion guard; provider algorithm init paths.
- **Integration role:** Lowers startup latency while preserving mandatory pre-use KAT execution guarantees.
- **Risks:** Global serialization can add contention; error-state strategy currently process-fatal in practice; dependency/equivalency misconfiguration can create certification or coverage gaps.
- **Study notes:** Validate transition points (`newctx/init`) per algorithm and confirm DRBG/integrity remain startup-enforced.

## `sources/security/openssl/doc/designs/fips_indicator.md`
- **Purpose:** Define FIPS approved/unapproved operation indicators with configurable strictness and callback reporting.
- **Important symbols/config:** `OSSL_INDICATOR_set_callback/get_callback`, per-ctx settables (e.g. `OSSL_PKEY_PARAM_FIPS_KEY_CHECK`), `OSSL_ALG_PARAM_FIPS_APPROVED_INDICATOR`, `OSSL_FIPS_IND_*` macros.
- **Dependencies:** FIPS 140-3 IG 2.4.C and related SP 800-140x / SP 800-131A constraints; provider context param plumbing.
- **Integration role:** Lets operations continue in non-approved mode (if configured) while explicitly signaling/logging status.
- **Risks:** Policy complexity across many algorithms; easy to mis-handle “strict vs callback” logic; long list of algorithm/digest/key-size edge cases.
- **Study notes:** Build a matrix of each impacted algorithm, check point-of-enforcement, and whether failure is hard or indicator-only.

## `sources/security/openssl/doc/designs/functions-for-explicitly-fetched-signature-algorithms.md`
- **Purpose:** Add explicit-fetch compatible EVP_PKEY signature APIs, including streaming message sign/verify flows.
- **Important symbols/config:** `EVP_PKEY_sign_init_ex2`, `EVP_PKEY_verify_init_ex2`, `EVP_PKEY_verify_recover_init_ex2`; message APIs `*_message_init/update/final`; `EVP_PKEY_CTX_set_signature`.
- **Dependencies:** Provider additions: `signature_query_key_type`, `signature_{sign,verify}_message_*`.
- **Integration role:** Enables direct use of fetched `EVP_SIGNATURE` composites and streaming semantics where supported.
- **Risks:** Ambiguity between digest-input and message-input modes; older providers require fallback heuristics and may still fail.
- **Study notes:** Confirm init-path key-type resolution order and failure behavior when query function is absent.

## `sources/security/openssl/doc/designs/handling-some-max-defines.md`
- **Purpose:** Reassess problematic EVP/HMAC size-limit macros and propose deprecation/retention strategy.
- **Important symbols/config:** `HMAC_MAX_MD_CBLOCK`, `EVP_MAX_MD_SIZE`, `EVP_MAX_KEY_LENGTH`, `EVP_MAX_IV_LENGTH`, `EVP_MAX_BLOCK_LENGTH`, `EVP_MAX_AEAD_TAG_LENGTH`.
- **Dependencies:** Public APIs with fixed-buffer assumptions (`HMAC`, `EVP_Digest`, ticket-key callbacks, etc.).
- **Integration role:** Guides API evolution to reduce hard-coded crypto-size ceilings without abrupt compatibility breaks.
- **Risks:** Third-party fixed-buffer code relies on current constants; deprecating IV/tag limits needs replacement APIs and broad audits.
- **Study notes:** Prioritize finding internal/public APIs that still leak these constants into signatures.

## `sources/security/openssl/doc/designs/ml-dsa.md`
- **Purpose:** OpenSSL implementation design for FIPS 204 ML-DSA variants.
- **Important symbols/config:** Algorithms `ML-DSA-44/65/87`; key internals with param-driven constants; `OSSL_PKEY_PARAM_MANDATORY_DIGEST` empty string behavior.
- **Dependencies:** SHAKE-128/SHAKE-256 prefetch; one-shot EVP_PKEY sign/verify message APIs; BoringSSL-derived core logic adapted to C.
- **Integration role:** Delivers PQ signature support with provider keymgmt/signature paths and OpenSSL CLI compatibility constraints.
- **Risks:** Pre-hash variant intentionally unsupported; hash-failure paths largely ignored; complexity in size-specific packing/unpacking paths.
- **Study notes:** Review key immutability checks and private/public consistency validation during decode/load.

## `sources/security/openssl/doc/designs/ossl-provider-load-ex.md`
- **Purpose:** Introduce provider load-time runtime configuration via `OSSL_PROVIDER_load_ex`.
- **Important symbols/config:** `OSSL_PROVIDER_load_ex(libctx, name, OSSL_PARAM[])`; UTF8-string-only params.
- **Dependencies:** Provider init parsing logic; OpenSSL config file interaction rules; libctx isolation.
- **Integration role:** Enables per-application provider activation without bespoke config-file distribution.
- **Risks:** If provider already active, passed params are ignored; multiple same-provider instances in one libctx can make fetch results ambiguous.
- **Study notes:** Verify precedence rules in mixed config/runtime scenarios and document reload requirements (`unload` then `load_ex`).

## `sources/security/openssl/doc/designs/passing-algorithmidentifier-parameters.md`
- **Purpose:** Generalize passing ASN.1 `AlgorithmIdentifier` (+ parameters) through provider operations.
- **Important symbols/config:** New generic param key `"algorithm-id-params"` (deprecate `"algor_id_param"`); broader use of `"algorithm-id"`; proposed `EVP_*_CTX_{set,get}_algor*` helpers.
- **Dependencies:** OSSL_PARAM plumbing across cipher/digest/mac/kdf/kem/keyexch/signature/asym-cipher domains.
- **Integration role:** Restores capability lost in provider transition, especially for CMS/PKCS#7 style parameterized algorithms.
- **Risks:** No fallback path if provider doesn’t implement support; interop depends on consistent ASN.1 parameter interpretation.
- **Study notes:** Identify which operations urgently need this first (likely asymmetric + CMS-heavy paths).

## `sources/security/openssl/doc/designs/rfc4514.md`
- **Purpose:** Align DN string representation/parsing with RFC 4514 (replacing legacy RFC2253-style/oneline assumptions).
- **Important symbols/config:** Reverse RDN order output, escaping/hex-escaping rules, UTF-8 conversion requirement, dotted OID handling expectations.
- **Dependencies:** X.509 name rendering/parsing (`parse_name()` in apps), object name/OID tables, config-file DN section handling.
- **Integration role:** Improves standards compliance and interoperability for subject/issuer text forms.
- **Risks:** Backward-compat parsing breaks in CLI tools; unknown OID/value encoding corner cases; string-mask interactions remain nuanced.
- **Study notes:** Audit commands using `parse_name()` (`ca`, `cmp`, `req`, `storeutl`, `x509`) for dual-format acceptance.

## `sources/security/openssl/doc/designs/slh-dsa.md`
- **Purpose:** OpenSSL-specific design for FIPS 205 SLH-DSA (12 parameter sets).
- **Important symbols/config:** 12 keymgmt + 12 signature alg names (`SLH-DSA-SHA2-*`, `SLH-DSA-SHAKE-*`); `SLH_DSA_KEY` with params/function tables; `SLH_DSA_HASH_CTX`.
- **Dependencies:** Multiple hash constructions (SHAKE-only vs SHA2+HMAC+MGF1 families); ADRS format differences.
- **Integration role:** Centralizes parameterized function dispatch so shared code can support all parameter sets.
- **Risks:** High implementation complexity; pre-hash variant not supported; correctness depends on many internal function table bindings.
- **Study notes:** Validate key-validity invariants (`pub` required, `has_priv`, key lengths) across load/gen/import paths.

## `sources/security/openssl/doc/designs/thread-api.md`
- **Purpose:** Define public controls for OpenSSL-managed internal thread pool.
- **Important symbols/config:** `OSSL_set_max_threads`, `OSSL_get_max_threads`, `OSSL_get_thread_support_flags`, `OSSL_THREAD_SUPPORT_FLAG_*`.
- **Dependencies:** Per-`OSSL_LIB_CTX` pool state; build options `thread-pool/no-thread-pool`, `default-thread-pool/no-default-thread-pool`.
- **Integration role:** Provides foundation for internal parallel tasks (e.g., Argon2, QUIC/DTLS timer handling).
- **Risks:** Feature may be unavailable by build/platform; only default model exists currently; disabling default model effectively disables usable thread pooling.
- **Study notes:** Track future model additions and interaction with existing app-managed threading assumptions.

## `sources/security/openssl/doc/designs/xof.md`
- **Purpose:** Extend XOF support from one-shot output to multi-squeeze semantics.
- **Important symbols/config:** Proposed `EVP_DigestSqueeze`; existing `EVP_DigestFinalXOF` retained as one-shot; provider capability signaling for multi-squeeze.
- **Dependencies:** EVP digest core; SHA3/SHAKE low-level squeeze implementations (C + asm).
- **Integration role:** Enables standards-aligned absorb/finalize/squeeze workflows needed by modern PQ and XOF-heavy use cases.
- **Risks:** Core/provider mismatch if old provider lacks multi-squeeze support; low-level state-position handling errors can silently corrupt output streams.
- **Study notes:** Focus on chosen low-level approach (modified `SHA3_squeeze` with multi-call-aware flag) and required asm parity across platforms.


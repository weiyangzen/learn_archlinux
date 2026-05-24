# Research: sources/security/openssl/doc/man7/EVP_SIGNATURE-ED25519.pod

Source group: `group-027001-79d892ff0ace`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/doc/man7/EVP_PKEY-RSA.pod`
- **Purpose:** Defines RSA keytype behavior in EVP/KEYMGMT, including key structure, generation, and validation rules.
- **Important symbols/config:** `OSSL_PKEY_PARAM_RSA_*` (`n`, `e`, `d`, factors/exponents/coefficients), keygen params (`bits`, `primes`, `e`, `rsa-derive-from-pq`, `rsa-a`, `rsa-b`), FIPS test-only params (`xp`, `xq`, etc.).
- **Dependencies:** `EVP_PKEY_fromdata(3)`, `EVP_RSA_gen(3)`, `provider-keymgmt(7)`, FIPS 186-5 A.1.6, RFC 8017.
- **Integration role:** Canonical RSA key material contract used by RSA signature/cipher/KEM docs and provider implementations.
- **Risks/study notes:** Default provider switches generator path based on strict conditions (2 primes, `e>=65537` odd, `bits>=2048`); test parameters and derived internals are explicitly non-production.

### FILE: `sources/security/openssl/doc/man7/EVP_PKEY-SLH-DSA.pod`
- **Purpose:** Documents SLH-DSA key types and key material semantics across SHA2/SHAKE and s/f variants.
- **Important symbols/config:** `OSSL_PKEY_PARAM_SLH_DSA_SEED`, `OSSL_PKEY_PARAM_PROPERTIES`, key params `pub`, `priv`, `mandatory-digest=""`.
- **Dependencies:** FIPS 205, `EVP_PKEY_fromdata()`, `EVP_PKEY_CTX_set_params()`, `provider-keymgmt(7)`, `EVP_SIGNATURE-SLH-DSA(7)`.
- **Integration role:** Key-management side for SLH-DSA signing APIs and provider fetch/property routing.
- **Risks/study notes:** Test seed is for deterministic testing only; very large signature sizes are operationally important (bandwidth/storage/perf impact).

### FILE: `sources/security/openssl/doc/man7/EVP_PKEY-SM2.pod`
- **Purpose:** Defines SM2 keytype use for signature, encryption, and curveSM2 ECDH integration.
- **Important symbols/config:** `OSSL_PKEY_PARAM_DIST_ID`, `OSSL_SIGNATURE_PARAM_TLS_VERSION`, default digest `SM3`, default dist-id `1234567812345678`.
- **Dependencies:** RFC 8998, `EVP_PKEY-EC(7)`, `EVP_KEYEXCH-ECDH(7)`, DigestSign/DigestVerify flows.
- **Integration role:** Connects SM2 key semantics with TLS `sm2sig_sm3` and non-TLS signing paths.
- **Risks/study notes:** Distinguishing-ID default changed in OpenSSL 4.0; compatibility may require explicit empty `distid:` for older-signature interoperability.

### FILE: `sources/security/openssl/doc/man7/EVP_PKEY-X25519.pod`
- **Purpose:** Keytype/keygen parameter reference for X25519/X448 and Ed25519/Ed448 key material.
- **Important symbols/config:** `pub`, `priv`, X25519/X448 keygen `dhkem-ikm`, optional `group`, EdDSA `mandatory-digest=""`, FIPS indicator (X25519/X448 returns unapproved).
- **Dependencies:** RFC 7748 (encoded pubkey), RFC 8032/8410, related keyexch/signature manpages.
- **Integration role:** Shared keymgmt contract feeding both key exchange and EdDSA signing layers.
- **Risks/study notes:** `dhkem-ikm` reuse is unsafe; FIPS mode still exposes unapproved curves with indicator `0`.

### FILE: `sources/security/openssl/doc/man7/EVP_RAND-CRNG-TEST.pod`
- **Purpose:** FIPS-only entropy health-test filter RAND.
- **Important symbols/config:** Fetch name `"CRNG-TEST"`, standard RAND params plus `fips-indicator`.
- **Dependencies:** SP 800-90B health tests, parent RAND chaining, provider entropy upcalls.
- **Integration role:** Sits between entropy source and consumers to enforce continuous health testing.
- **Risks/study notes:** Behavior differs with/without parent RAND; implemented only in FIPS provider.

### FILE: `sources/security/openssl/doc/man7/EVP_RAND-CTR-DRBG.pod`
- **Purpose:** CTR-DRBG implementation contract under EVP_RAND.
- **Important symbols/config:** `OSSL_DRBG_PARAM_CIPHER`, `use_derivation_function`, reseed/entropy/nonce limits, properties.
- **Dependencies:** `EVP_RAND(3)` parameter model, SP 800-90A/B.
- **Integration role:** Primary deterministic generator option for RAND subsystem and custom chains.
- **Risks/study notes:** Internal algorithm fetch prefers built-in provider regardless of properties first; property fallback only if missing.

### FILE: `sources/security/openssl/doc/man7/EVP_RAND-HASH-DRBG.pod`
- **Purpose:** HASH-DRBG reference for EVP_RAND.
- **Important symbols/config:** `OSSL_DRBG_PARAM_DIGEST`, `fips-indicator`, `digest-check`.
- **Dependencies:** SP 800-90A/B, FIPS install policy (`-no_drbg_truncated_digests`), provider-rand params.
- **Integration role:** Alternate DRBG backend configurable by digest and property query.
- **Risks/study notes:** In constrained FIPS installs, allowed digest set is narrow; typo “complaint manner” in history text suggests doc polish gaps.

### FILE: `sources/security/openssl/doc/man7/EVP_RAND-HMAC-DRBG.pod`
- **Purpose:** HMAC-DRBG reference for EVP_RAND.
- **Important symbols/config:** `OSSL_DRBG_PARAM_DIGEST`, `fips-indicator`, `digest-check`.
- **Dependencies:** SP 800-90A/B, provider-rand, FIPS IG digest constraints.
- **Integration role:** DRBG variant using HMAC construction, selectable via fetch.
- **Risks/study notes:** FIPS digest restrictions apply; history section has minor formatting/parenthesis inconsistencies.

### FILE: `sources/security/openssl/doc/man7/EVP_RAND-JITTER.pod`
- **Purpose:** CPU-jitter seed source RAND.
- **Important symbols/config:** Fetch name `"JITTER"`, compile options `enable-jitter`, `enable-fips-jitter`.
- **Dependencies:** RAND chaining with DRBGs, build-time flags, FIPS entropy validation programs.
- **Integration role:** Optional seed source for default/base providers; can feed DRBG parent context.
- **Risks/study notes:** `enable-fips-jitter` explicitly creates non-compliant FIPS mode unless additional external entropy validation is completed.

### FILE: `sources/security/openssl/doc/man7/EVP_RAND-SEED-SRC.pod`
- **Purpose:** Default seed-source RAND tied to OS/build seed configuration.
- **Important symbols/config:** Fetch name `"SEED-SRC"`, build option `--with-rand-seed`.
- **Dependencies:** OS entropy sources, DRBG parent-child chaining.
- **Integration role:** Standard entropy parent for DRBG instantiation/reseeding.
- **Risks/study notes:** Security quality depends on platform/build seed-source selection.

### FILE: `sources/security/openssl/doc/man7/EVP_RAND-TEST-RAND.pod`
- **Purpose:** Deterministic test RAND for controlled entropy/nonce injection.
- **Important symbols/config:** `test_entropy`, `test_nonce`, `generate`, plus full DRBG-style tunables.
- **Dependencies:** `EVP_RAND(3)` parameter interface, testing harnesses.
- **Integration role:** Enables reproducible tests for DRBG consumers and error path validation.
- **Risks/study notes:** Not cryptographic randomness; doc shows one probable typo (`max_request` mapped to `RESEED_REQUESTS` macro).

### FILE: `sources/security/openssl/doc/man7/EVP_RAND.pod`
- **Purpose:** Architecture guide for EVP_RAND backend, chaining, reseeding, and shared DRBG model.
- **Important symbols/config:** Shared `<primary>/<public>/<private>` DRBGs, `RAND_get0_*`, reseed intervals, prediction resistance, `-DOPENSSL_DEFAULT_SEED_SRC`.
- **Dependencies:** RAND frontend APIs (`RAND_bytes`, `RAND_add`), SP 800-90A/C concepts.
- **Integration role:** Core conceptual bridge between low-level RAND objects and application-facing randomness.
- **Risks/study notes:** Thread-safety rules are subtle (primary not directly thread-safe via EVP interface); FIPS mode changes `RAND_add` semantics (treated as additional input, not entropy).

### FILE: `sources/security/openssl/doc/man7/EVP_SIGNATURE-DSA.pod`
- **Purpose:** DSA signature algorithm names, parameterization, and FIPS behavior.
- **Important symbols/config:** `digest`, `properties`, `nonce-type`, FIPS checks (`key-check`, `digest-check`, `sign-check`), `fips-indicator`.
- **Dependencies:** `EVP_PKEY-DSA(7)`, `provider-signature(7)`, OID/name mapping.
- **Integration role:** Defines how fetched DSA signature schemes are configured across explicit and implicit EVP flows.
- **Risks/study notes:** In FIPS 140-3, DSA keygen/sign generation are no longer approved; verification remains relevant for legacy.

### FILE: `sources/security/openssl/doc/man7/EVP_SIGNATURE-ECDSA.pod`
- **Purpose:** ECDSA signature algorithm name matrix and context parameters.
- **Important symbols/config:** Digest-bound algorithm names, `nonce-type`, FIPS checks, gettable `algorithm-id`, `fips-indicator`, `verify-message`.
- **Dependencies:** `EVP_PKEY-EC(7)`, `provider-signature(7)`.
- **Integration role:** Standardizes ECDSA selection between generic `"ECDSA"` and digest-bound variants.
- **Risks/study notes:** Generic `digest/properties` cannot be set on digest-bound variants; likely minor doc typo around `verify-message` parenthesis.

### FILE: `sources/security/openssl/doc/man7/EVP_SIGNATURE-ED25519.pod`
- **Purpose:** Ed25519/Ed448 signing semantics, including PureEdDSA vs HashEdDSA instances.
- **Important symbols/config:** `OSSL_SIGNATURE_PARAM_INSTANCE`, `OSSL_SIGNATURE_PARAM_CONTEXT_STRING`, one-shot signing rules, digest must be `NULL`.
- **Dependencies:** RFC 8032, RFC 8410, EVP DigestSign/Verify and explicit signature fetch APIs.
- **Integration role:** Clarifies instance selection and parameter compatibility for EdDSA workflows.
- **Risks/study notes:** Streaming not supported (including HashEdDSA currently); `Ed25519ctx` not in FIPS provider.

### FILE: `sources/security/openssl/doc/man7/EVP_SIGNATURE-HMAC.pod`
- **Purpose:** Legacy bridge for MAC-as-signature usage via EVP_PKEY DigestSign APIs.
- **Important symbols/config:** Delegates params to underlying EVP_MAC contexts.
- **Dependencies:** `EVP_MAC-*` docs, `EVP_PKEY-*` MAC key docs.
- **Integration role:** Backward-compatibility layer for old code paths prior to EVP_MAC adoption.
- **Risks/study notes:** Explicitly non-preferred for new code; modern integrations should use `EVP_MAC_init()` APIs.

### FILE: `sources/security/openssl/doc/man7/EVP_SIGNATURE-LMS.pod`
- **Purpose:** LMS signature support scope and API limits.
- **Important symbols/config:** Verification-only support; `enable-lms` build flag.
- **Dependencies:** RFC 8554/8854-family reference (doc text has mismatch), SP 800-208, provider-signature.
- **Integration role:** Post-quantum hash-based signature verification path, mainly for compatibility/compliance requirements.
- **Risks/study notes:** No signing support; streaming unsupported; docs contain a malformed link token in “new deployments should use … SLH-DSA”.

### FILE: `sources/security/openssl/doc/man7/EVP_SIGNATURE-ML-DSA.pod`
- **Purpose:** ML-DSA one-shot sign/verify model and parameter controls.
- **Important symbols/config:** `context-string`, `message-encoding`, `test-entropy`, `deterministic`, `mu`.
- **Dependencies:** FIPS 204, `EVP_MD-ML-DSA-MU(7)`, explicit `EVP_SIGNATURE_fetch`.
- **Integration role:** PQ signature interface with testing hooks and external-`mu` workflow support.
- **Risks/study notes:** Pre-hash mode not directly exposed (must be externalized); test/deterministic toggles can break production expectations if misused.

### FILE: `sources/security/openssl/doc/man7/EVP_SIGNATURE-RSA.pod`
- **Purpose:** RSA signature algorithm families and parameterized padding/digest behavior.
- **Important symbols/config:** `pad-mode` (`none`, `pkcs1`, `x931`, `pss`), `mgf1-digest`, `saltlen`, FIPS checks including `rsa-pss-saltlen-check`.
- **Dependencies:** `EVP_PKEY-RSA(7)`, `provider-signature(7)`, OID alias list.
- **Integration role:** Central configuration point for PKCS#1 v1.5 and PSS in EVP signature paths.
- **Risks/study notes:** FIPS disallows X9.31 signing (verify-only legacy); disabling PSS saltlen check can force non-approved indicator.

### FILE: `sources/security/openssl/doc/man7/EVP_SIGNATURE-SLH-DSA.pod`
- **Purpose:** SLH-DSA signature operations and parameters for 12 algorithm variants.
- **Important symbols/config:** `context-string`, `message-encoding`, `test-entropy`, `deterministic`.
- **Dependencies:** FIPS 205, `EVP_PKEY-SLH-DSA(7)`, provider-signature.
- **Integration role:** PQ hash-based signature layer paired with SLH-DSA keymgmt.
- **Risks/study notes:** Very large signatures; test paths and no-message-encoding mode are easy to misuse outside conformance testing.

### FILE: `sources/security/openssl/doc/man7/EVP_SIGNATURE-SM2.pod`
- **Purpose:** SM2 signature-specific parameter contract on top of SM2 key type.
- **Important symbols/config:** `digest`/`digest-size` (SM3/32-byte defaults), `distid`, `tls-version`, gettable `algorithm-id`.
- **Dependencies:** `EVP_PKEY-SM2(7)`, DigestSign/DigestVerify APIs, TLS integration behavior.
- **Integration role:** Ensures consistent SM2 ID handling across TLS and non-TLS use.
- **Risks/study notes:** OpenSSL 4.0 default `distid` change can silently alter verification/signature compatibility.

### FILE: `sources/security/openssl/doc/man7/OSSL_PROVIDER-FIPS.pod`
- **Purpose:** Inventory and behavior guide for the FIPS provider boundary and approved usage model.
- **Important symbols/config:** Properties `provider=fips`, `fips=yes`; extensive supported algorithm catalog; self-test callback type/desc constants.
- **Dependencies:** `provider-base(7)`, `fips_config(5)`, `fips_module(7)`, many algorithm manpages.
- **Integration role:** Authoritative map for what is available inside FIPS context and how approval is signaled.
- **Risks/study notes:** “Fetched with `fips=yes`” is necessary but not always sufficient for approval; some listed algorithms are explicitly unapproved or conditionally approved.

### FILE: `sources/security/openssl/doc/man7/OSSL_PROVIDER-base.pod`
- **Purpose:** Describes base provider (non-crypto support, encoders/decoders, seed sources).
- **Important symbols/config:** Property `provider=base`; encoder selection properties `type=*`, `format=*`.
- **Dependencies:** Provider fetch/property system, `EVP_RAND-SEED-SRC(7)`, `EVP_RAND-JITTER(7)`.
- **Integration role:** Companion provider commonly loaded with FIPS for key encode/decode and store support.
- **Risks/study notes:** Does not provide general crypto primitives; misunderstanding this leads to missing-algorithm failures.

### FILE: `sources/security/openssl/doc/man7/OSSL_PROVIDER-default.pod`
- **Purpose:** Default provider behavior, autoload rules, and full algorithm inventory.
- **Important symbols/config:** Property `provider=default`; autoload happens once unless other provider load attempts occur first.
- **Dependencies:** Broadly all EVP/provider subsystems; base provider overlap for encoders/stores/seed.
- **Integration role:** Main fallback provider for most apps unless FIPS or custom config/property selection overrides it.
- **Risks/study notes:** Mixed-provider contexts without explicit property queries can yield unspecified implementation selection.

### FILE: `sources/security/openssl/doc/man7/OSSL_PROVIDER-legacy.pod`
- **Purpose:** Legacy/insecure or retired algorithm provider reference.
- **Important symbols/config:** Property `provider=legacy`; optional build enables (`enable-md2`, `enable-rc5`).
- **Dependencies:** Provider fetch/property mechanism.
- **Integration role:** Compatibility escape hatch for old protocols/data.
- **Risks/study notes:** Algorithms are generally weak/deprecated; enabling can introduce policy/security regressions.

### FILE: `sources/security/openssl/doc/man7/OSSL_PROVIDER-null.pod`
- **Purpose:** Null provider that exposes no algorithms.
- **Important symbols/config:** No properties; no operations.
- **Dependencies:** Provider loading semantics.
- **Integration role:** Defensive control to prevent accidental fallback/default context algorithm use.
- **Risks/study notes:** Useful for hard-fail posture, but accidental load can break cryptographic operations globally in that context.

### FILE: `sources/security/openssl/doc/man7/OSSL_STORE-winstore.pod`
- **Purpose:** Windows ROOT store access via `OSSL_STORE` URI scheme.
- **Important symbols/config:** URI `org.openssl.winstore:`, required name-based search API.
- **Dependencies:** `OSSL_STORE_*`, `OSSL_DECODER`, Windows cert store behavior.
- **Integration role:** Integrates OS trust anchors into OpenSSL certificate workflows.
- **Risks/study notes:** Windows-side extra constraints (EKU override, name constraints, expiry override) are not honored by this store loader.

### FILE: `sources/security/openssl/doc/man7/RAND.pod`
- **Purpose:** High-level RAND usage guidance and security model for application developers.
- **Important symbols/config:** `RAND_bytes`, `RAND_priv_bytes`, `RAND_set1_random_provider`, `random_provider` config.
- **Dependencies:** Underlying EVP_RAND/DRBG architecture, OS entropy.
- **Integration role:** Front-door API contract for secure randomness in application code.
- **Risks/study notes:** Emphasizes mandatory error checking; provider override can bypass default shared DRBG setup.

### FILE: `sources/security/openssl/doc/man7/RSA-PSS.pod`
- **Purpose:** RSA-PSS keytype constraints versus generic RSA.
- **Important symbols/config:** PSS-only padding semantics; optional parameter restrictions (digest, MGF1 digest, saltlen).
- **Dependencies:** RFC 4055, RSA control APIs.
- **Integration role:** Specialized keytype for policy-constrained signing/verification ecosystems.
- **Risks/study notes:** Key restrictions propagate into operation contexts automatically; interop depends on matching restricted params.

### FILE: `sources/security/openssl/doc/man7/X25519.pod`
- **Purpose:** Legacy-style X25519/X448 EVP_PKEY usage overview for keygen and derive.
- **Important symbols/config:** No extra keygen params; peer key required via `EVP_PKEY_derive_set_peer`.
- **Dependencies:** `EVP_PKEY_derive(3)`, RFC 8410-compatible raw key formats.
- **Integration role:** Simpler, algorithm-focused companion to newer provider-keymgmt docs.
- **Risks/study notes:** This page predates newer parameters like DHKEM input material documented elsewhere, so readers must reconcile with newer `EVP_PKEY-X25519(7)` docs.

### FILE: `sources/security/openssl/doc/man7/bio.pod`
- **Purpose:** Conceptual overview of BIO abstraction, chaining model, and I/O flexibility.
- **Important symbols/config:** Source/sink vs filter BIO, `BIO_free_all`, `BIO_s_*`/`BIO_f_*` conventions, TFO support.
- **Dependencies:** Core BIO APIs, OS socket behavior for TFO.
- **Integration role:** Foundation layer for OpenSSL I/O across TLS, files, sockets, memory buffers.
- **Risks/study notes:** Using `BIO_free` on chains leaks; TFO behavior is OS-specific and can differ by kernel/version.

### FILE: `sources/security/openssl/doc/man7/ct.pod`
- **Purpose:** Certificate Transparency verification and SCT parsing/validation library overview.
- **Important symbols/config:** CT checks disabled by default; enabled via `SSL_CTX_enable_ct`/`SSL_enable_ct`.
- **Dependencies:** RFC 6962, SSL APIs, CT log store and SCT APIs.
- **Integration role:** Optional TLS client certificate validation hardening via public log evidence.
- **Risks/study notes:** Not enabled by default, so deployments need explicit opt-in and log-policy management.

### FILE: `sources/security/openssl/doc/man7/des_modes.pod`
- **Purpose:** Educational explanation of block cipher modes (ECB/CBC/CFB/OFB, triple variants).
- **Important symbols/config:** Behavioral properties per mode (error propagation, IV needs, malleability patterns).
- **Dependencies:** Legacy DES/BF APIs and historical SSLeay documentation.
- **Integration role:** Reference material for understanding mode tradeoffs and historical APIs.
- **Risks/study notes:** Security posture of DES-era guidance is mostly historical; modern AEAD recommendations are outside this page.

### FILE: `sources/security/openssl/doc/man7/evp.pod`
- **Purpose:** Top-level EVP high-level API overview for digests, ciphers, signatures, PKEY ops, provider model.
- **Important symbols/config:** EVP_* families, `EVP_PKEY_fromdata`, fetch/provider orientation, deprecation of low-level APIs.
- **Dependencies:** Many EVP manpages, provider(7).
- **Integration role:** Entry map for how OpenSSL wants modern applications to structure cryptographic code.
- **Risks/study notes:** Repeated warning that low-level algorithm APIs bypass provider/FIPS paths and should be avoided.

### FILE: `sources/security/openssl/doc/man7/fips_module.pod`
- **Purpose:** Practical guide for deploying and using OpenSSL FIPS module via config, properties, and library contexts.
- **Important symbols/config:** `fips=yes`, provider loading patterns (`fips`, `base`, `default`, `null`), `OPENSSL_CONF`, `EVP_set_default_properties`.
- **Dependencies:** `fipsmodule.cnf`, provider/property system, libctx APIs, SSL_CTX_new_ex.
- **Integration role:** Operational playbook bridging policy goals to concrete runtime architecture.
- **Risks/study notes:** Mixed-context/provider misuse is a major failure mode; mandatory `fips=yes` for approved operation is explicitly emphasized.

### FILE: `sources/security/openssl/doc/man7/life_cycle-cipher.pod`
- **Purpose:** Formal state machine for EVP cipher context lifecycle.
- **Important symbols/config:** States (`newed`, `initialised`, `updated`, `finaled`, `freed`) and legal function transitions.
- **Dependencies:** `EVP_EncryptInit/Update/Final`, `EVP_Decrypt*`, `EVP_Cipher*`.
- **Integration role:** Behavioral contract for correct API sequencing and future enforcement.
- **Risks/study notes:** Mixing generic/encrypt/decrypt streams is disallowed conceptually; invalid transitions may become enforced later.

### FILE: `sources/security/openssl/doc/man7/life_cycle-digest.pod`
- **Purpose:** Formal digest/XOF lifecycle and transition constraints.
- **Important symbols/config:** XOF-specific `squeezed` state and `EVP_DigestSqueeze` semantics.
- **Dependencies:** `EVP_DigestInit/Update/Final`, `EVP_DigestFinalXOF`, context reset/copy APIs.
- **Integration role:** Clarifies reusable/terminal states for digest contexts, including XOF behavior.
- **Risks/study notes:** XOF adds nontrivial state flow differences; misuse can lead to incorrect output expectations.

### FILE: `sources/security/openssl/doc/man7/life_cycle-kdf.pod`
- **Purpose:** Lifecycle contract for provider KDF/PRF contexts.
- **Important symbols/config:** Minimal states: `newed` -> `deriving` -> `freed`; reset returns to `newed`.
- **Dependencies:** `EVP_KDF_CTX_new`, `EVP_KDF_derive`, parameter getters/setters.
- **Integration role:** Simple sequencing model for KDF operations and context reuse.
- **Risks/study notes:** Stateless-looking APIs still rely on correct context state and params before derive.

### FILE: `sources/security/openssl/doc/man7/life_cycle-mac.pod`
- **Purpose:** Lifecycle/state machine for EVP_MAC contexts.
- **Important symbols/config:** `EVP_MAC_init/update/final/finalXOF` transitions, param access in active states.
- **Dependencies:** Provider MAC interface (`EVP_MAC(3)`, `provider-mac(7)`).
- **Integration role:** Canonical control flow for MAC operations in provider model.
- **Risks/study notes:** Re-init semantics allow reuse; invalid stage usage may be rejected as lifecycle enforcement tightens.


# Research: sources/security/openssl/doc/man7/provider-asym_cipher.pod

Source group: `group-027004-a888086e9b3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/man7/ossl-removed-api.pod`
- **Purpose:** Canonical list of APIs removed from OpenSSL (not just deprecated), centered on OpenSSL 4.0 removals.
- **Important symbols/config:** Large removed-function catalog, especially legacy protocol method constructors (`SSLv3_*`, `TLSv1_*`, `DTLSv1_*`) and legacy method-construction APIs (`EVP_*_meth_*`, `EVP_PKEY_asn1_*`).
- **Dependencies:** Points to `ossl-guide-migration(7)` and prior-major-release docs for replacement paths.
- **Integration role:** Migration checkpoint doc for consumers upgrading to 4.0; ties deprecated-in-X to removed-in-4.0.
- **Risks:** High breakage risk for old codepaths; some removals explicitly “no replacement” or “no-op removed,” so behavior assumptions must be revisited.
- **Study notes:** Treat this as a denylist when auditing code for 4.0 readiness.

## `sources/security/openssl/doc/man7/ossl_store-file.pod`
- **Purpose:** Describes built-in `file:` OSSL_STORE loader behavior and file-handler model.
- **Important symbols/config:** `OSSL_STORE_expect(3)` for explicit symmetric-key interpretation; symmetric key file size cap is 2048 bytes.
- **Dependencies:** `ossl_store(7)`, `passphrase-encoding(7)`, `OSSL_STORE_expect(3)`.
- **Integration role:** Explains decoding flow for PEM vs raw data and passphrase/UI handling at store layer.
- **Risks:** Ambiguous non-PEM raw data interpretation; undefined results for non-UTF-8 passphrases; implicit handler ordering can affect determinism.
- **Study notes:** For raw symmetric keys, always set explicit expected type to avoid accidental misclassification.

## `sources/security/openssl/doc/man7/ossl_store.pod`
- **Purpose:** High-level STORE retrieval model (open/load loop/close) over file paths or URIs.
- **Important symbols/config:** `OSSL_STORE_CTX`, `OSSL_STORE_open/load/eof/close`, `OSSL_STORE_INFO` wrapper.
- **Dependencies:** Built-in `file` loader and optional provider/application loaders.
- **Integration role:** Unified object-retrieval abstraction across repositories and schemes.
- **Risks:** Passphrase encoding is application-enforced (expected UTF-8, not validated).
- **Study notes:** The example demonstrates repository-agnostic streaming semantics; useful baseline for custom loader design.

## `sources/security/openssl/doc/man7/passphrase-encoding.pod`
- **Purpose:** Defines passphrase encoding behavior across OpenSSL subsystems, especially PKCS#12 and OSSL_STORE.
- **Important symbols/config:** PKCS#12 UTF-8→UTF-16 attempt with fallback legacy ISO-8859-1-style widening; `OPENSSL_WIN32_UTF8`.
- **Dependencies:** `ossl_store(7)`, PKCS#12 APIs, EVP/PEM decrypt pathways.
- **Integration role:** Explains cross-version and cross-locale compatibility pitfalls for encrypted artifacts.
- **Risks:** Silent misinterpretation if byte sequences are valid UTF-8 but intended in another encoding; version-dependent outcomes pre/post 1.1.0.
- **Study notes:** Operational recovery strategy is explicitly staged (native encoding, UTF-8 conversion, naive ISO-8859-1→UTF-8 conversion).

## `sources/security/openssl/doc/man7/property.pod`
- **Purpose:** Specifies OpenSSL 3.x property system for algorithm implementation selection.
- **Important symbols/config:** Query operators (`=`, `!=`, `?`, `-`), global vs local query merge/override, predefined names (`provider`, `fips`, `input`, `output`, `structure`), EBNF grammar.
- **Dependencies:** Provider algorithm registration (`OSSL_ALGORITHM`) and fetch mechanisms.
- **Integration role:** Core policy/routing mechanism for provider-backed fetches (e.g., FIPS preference, provider pinning).
- **Risks:** Optional-clause tie outcomes are indeterminate among equal candidates; naming collisions without namespacing can cause surprises.
- **Study notes:** Use namespaced custom properties (`vendor.feature`) and explicit local `-prop` removal when overriding global policies.

## `sources/security/openssl/doc/man7/provider-asym_cipher.pod`
- **Purpose:** Provider-side contract for asymmetric cipher ops (`EVP_PKEY_encrypt/decrypt` mapping).
- **Important symbols/config:** Required dispatch pairs (`*_encrypt_init`+`*_encrypt` and/or decrypt pair), context param APIs, OAEP/MGF/digest/tls-version params, `implicit-rejection`.
- **Dependencies:** `provider-base(7)` dispatch model, `provider-keymgmt(7)` for key objects, `OSSL_PARAM`.
- **Integration role:** Bridge between EVP_PKEY asymmetric encryption APIs and provider implementations.
- **Risks:** Incorrect outlen/outsize handling, padding-param misuse, or missing implicit rejection can create security issues.
- **Study notes:** FIPS-specific `fips-indicator` / `key-check` semantics are compliance-critical and can intentionally downgrade approval state.

## `sources/security/openssl/doc/man7/provider-base.pod`
- **Purpose:** Defines fundamental libcrypto↔provider upcalls/downcalls and provider lifecycle hooks.
- **Important symbols/config:** Core dispatch (`core_get_params`, error APIs, memory/BIO upcalls, entropy/nonce APIs), provider exports (`provider_query_operation`, capabilities, self-test), core/provider param namespaces.
- **Dependencies:** `OSSL_DISPATCH`, `OSSL_PARAM`, provider init contract.
- **Integration role:** Root ABI contract every provider relies on.
- **Risks:** Deadlocks in child-provider callbacks if they call back into OpenSSL; context misuse (`core_get_libctx` caveat for non-built-ins); object registration/thread-safety caveat in notes.
- **Study notes:** Capability sections (`TLS-GROUP`, `TLS-SIGALG`) are key for extending libssl behavior from providers.

## `sources/security/openssl/doc/man7/provider-cipher.pod`
- **Purpose:** Provider-side interface for symmetric cipher implementations.
- **Important symbols/config:** Init/update/final/cipher paths, optional pipeline APIs, raw-key vs opaque-key init (`*_skey_init`), param descriptor/get/set APIs.
- **Dependencies:** EVP cipher APIs, `provider-base(7)`, `OSSL_PARAM`, provider key facilities for opaque keys.
- **Integration role:** EVP cipher engine backend in provider model.
- **Risks:** Buffer aliasing/in-place semantics and block-boundary buffering must be correct; pipeline array handling adds complexity.
- **Study notes:** Mandatory minimum is `newctx/freectx/get_params` plus at least one coherent processing path.
- **Doc-quality note:** Synopsis shows duplicated `OSSL_FUNC_cipher_encrypt_skey_init` signature where decrypt variant is expected.

## `sources/security/openssl/doc/man7/provider-decoder.pod`
- **Purpose:** Provider decoder contract for transforming encoded input into objects/intermediate forms.
- **Important symbols/config:** `decode`, `does_selection`, optional `export_object`, mandatory `input` property (`pem/der/msblob/pvk/raw`), optional `structure`.
- **Dependencies:** BIO upcalls, `OSSL_PARAM`, keymgmt selection semantics for key material.
- **Integration role:** Front half of import pipeline (can chain across formats/providers).
- **Risks:** Return-value semantics are subtle (`1` means continue chain even if this decoder didn’t match); mishandling can suppress alternate decoders.
- **Study notes:** Passphrase callback integration is first-class; decoders can be permissive in matching but strict in fatal-processing errors.

## `sources/security/openssl/doc/man7/provider-digest.pod`
- **Purpose:** Provider digest interface for hash algorithms.
- **Important symbols/config:** Context lifecycle, streaming and oneshot APIs, optional state serialize/deserialize, digest flags (`XOF`, `DIGALGID_*`), get/set ctx params.
- **Dependencies:** EVP digest APIs, `OSSL_PARAM`, provider dispatch.
- **Integration role:** Hash backend for EVP and dependent constructions (HMAC, KDF internals, signatures).
- **Risks:** Size/flag mismatches can break callers; large digest outputs exceed legacy EVP assumptions (`EVP_MAX_MD_SIZE` bug note).
- **Study notes:** `copyctx` exists largely for performance-sensitive copy patterns (e.g., PBKDF2/HMAC workflows).

## `sources/security/openssl/doc/man7/provider-encoder.pod`
- **Purpose:** Provider encoder contract for serializing objects (or abstractions) to output formats.
- **Important symbols/config:** `encode`, optional `import_object/free_object`, mandatory `output` property (`text/pem/der/msblob/pvk`), optional `structure`, encryption params (`cipher`, `properties`, `save-parameters`).
- **Dependencies:** BIO upcalls, `provider-object(7)`, passphrase callback, keymgmt export/import interoperability.
- **Integration role:** Export/serialization half of object pipeline, including cross-provider object conversion via param abstraction.
- **Risks:** Invalid cipher/property handling on encrypted output must fail cleanly; selection-hint misuse can produce non-roundtrippable output.
- **Study notes:** Cross-provider safety hinges on `OSSL_PARAM` object abstraction path, not raw provider-native pointers.

## `sources/security/openssl/doc/man7/provider-kdf.pod`
- **Purpose:** Provider KDF contract for key derivation operations.
- **Important symbols/config:** `derive` and optional `derive_skey`, `set_skey`, rich parameter namespace (`key/secret/pass/digest/mac/iter/scrypt/HKDF/SSHKDF/...`), optional `reset`.
- **Dependencies:** EVP_KDF APIs, `OSSL_PARAM`, optional SKEY management import hooks.
- **Integration role:** Unified KDF backend used by high-level EVP derivation APIs.
- **Risks:** Parameter cross-validation is critical (algorithm name + properties coupling, bounds on derived length/work factors).
- **Study notes:** Newer opaque-key outputs (`derive_skey`, `set_skey`) support key-handle-centric workflows without exposing bytes.

## `sources/security/openssl/doc/man7/provider-kem.pod`
- **Purpose:** Provider interface for key encapsulation mechanisms (encap/decap).
- **Important symbols/config:** Required encap or decap function pairs, optional authenticated init variants, context param APIs, FIPS `fips-indicator`/`key-check`.
- **Dependencies:** EVP_PKEY encapsulation APIs, keymgmt for key loading/import.
- **Integration role:** PQ/modern KEM backend for EVP and TLS/CMS integrations.
- **Risks:** Output sizing and secret handling are security-sensitive; auth-init asymmetry requirements must be satisfied.
- **Study notes:** No common built-in KEM params besides FIPS knobs; most algorithm-specific controls live in provider-defined params.
- **Doc-quality note:** Minor formatting typos in linked text (`see provider-keymgmt(7)>`) suggest careful cross-check with headers.

## `sources/security/openssl/doc/man7/provider-keyexch.pod`
- **Purpose:** Provider key exchange interface (derive shared secret).
- **Important symbols/config:** `init`, `set_peer`, `derive`/`derive_skey`, common KDF-on-exchange params (`kdf-type`, digest, ukm, outlen), FIPS `key-check`/`digest-check`.
- **Dependencies:** EVP_PKEY derive path, keymgmt shared key-object representation, `OSSL_PARAM`.
- **Integration role:** Backend for DH/ECDH-style exchanges and integrated KDF workflows.
- **Risks:** Misordered parameter application (e.g., digest-check before digest) can break compliance semantics; peer-key compatibility checks are provider responsibility.
- **Study notes:** Supports both raw secret output and opaque derived-key object output for modern key workflows.

## `sources/security/openssl/doc/man7/provider-keymgmt.pod`
- **Purpose:** Central provider-side key object lifecycle and metadata contract for asymmetric keys.
- **Important symbols/config:** Constructors (`new/new_ex/load/gen*`), selectors (`PRIVATE/PUBLIC/DOMAIN/OTHER` + combined masks), import/export types (`*_types_ex`), validation/match/query-operation-name, common info params (`bits`, `max-size`, `security-bits`, digest defaults, CMS RI/KEMRI params), FIPS gen params.
- **Dependencies:** All key-using ops (signature, keyexch, asym_cipher, KEM) must share keymgmt/provider.
- **Integration role:** Keystone abstraction binding EVP_PKEY to provider-native key structures across operations.
- **Risks:** Selector semantics can be inconsistently implemented; import/export schema drift breaks cross-provider interoperability.
- **Study notes:** At least one creation path plus `free` and `has` is mandatory; backward-compat guidance for 3.0/3.1 (`*_types`) is explicit.

## `sources/security/openssl/doc/man7/provider-mac.pod`
- **Purpose:** Provider MAC interface for incremental MAC computation.
- **Important symbols/config:** `init` or `init_skey`, `update`, `final`, parameter APIs; mandatory key setter parameter (`OSSL_MAC_PARAM_KEY`), size/block-size queries, FIPS short-MAC/key-check controls.
- **Dependencies:** EVP_MAC APIs, `OSSL_PARAM`, optional opaque key object path.
- **Integration role:** Backend for HMAC/CMAC/KMAC/etc. in EVP provider model.
- **Risks:** Key-size and output-length policy must align with algorithm/FIPS constraints; lifecycle doc reference appears inconsistent.
- **Study notes:** `init_skey` enables key-handle usage; useful where keys should remain provider-internal.
- **Doc-quality note:** NOTES references `life_cycle-rand(7)` though this page is MAC-focused (likely editorial error).

## `sources/security/openssl/doc/man7/provider-object.pod`
- **Purpose:** Defines `OSSL_PARAM` object abstraction for passing provider-native objects by value or by reference.
- **Important symbols/config:** Core params (`data`, `reference`, `type`, `data-type`, `data-structure`, `desc`), object types (`OSSL_OBJECT_NAME/PKEY/CERT/CRL`), DER expectation for by-value binary objects.
- **Dependencies:** Encoder/decoder/store/keymgmt/provider-core interop.
- **Integration role:** Inter-provider and provider↔libcrypto object transfer contract, especially when native pointers cannot cross boundaries.
- **Risks:** By-reference objects are provider-specific; misuse across providers fails unless export/import path exists.
- **Study notes:** For `OSSL_OBJECT_NAME`, `type` is mandatory and data must be UTF-8 text.

## `sources/security/openssl/doc/man7/provider-rand.pod`
- **Purpose:** Provider RNG/DRBG interface, including NIST SP800-90 style lifecycle plus ancillary seed/nonce APIs.
- **Important symbols/config:** `instantiate/uninstantiate/generate/reseed`, seed/nonce helpers, locking hooks, RAND/DRBG param families (state/strength/reseed policy/digest-cipher/properties), FIPS digest-check + indicator.
- **Dependencies:** EVP_RAND framework, provider parent RNG chaining via parent dispatch.
- **Integration role:** Supplies entropy and deterministic random generation primitives to OpenSSL and provider consumers.
- **Risks:** Concurrency hazards if locking is not enabled for shared DRBGs; reseed-policy misconfiguration weakens guarantees.
- **Study notes:** Parent RNG can come from another provider via dispatch table, enabling composable RNG hierarchies.


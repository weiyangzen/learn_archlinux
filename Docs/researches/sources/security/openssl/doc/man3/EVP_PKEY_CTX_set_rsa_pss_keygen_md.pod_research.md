# Research: sources/security/openssl/doc/man3/EVP_PKEY_CTX_set_rsa_pss_keygen_md.pod

Source group: `group-026989-445220376356`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/doc/man3/EVP_DigestInit.pod`
- **Purpose:** Canonical EVP digest/XOF lifecycle reference: fetch algorithm, create/reset/free context, init/update/finalize, parameter/control APIs, metadata queries, and legacy compatibility macros.
- **Important symbols/config:** `EVP_MD_fetch`, `EVP_DigestInit_ex2`, `EVP_DigestFinalXOF`, `EVP_DigestSqueeze`, `EVP_MD_CTX_{get,set}_params`; key params include `"xoflen"`, `"size"`, `"pad-type"`, `"micalg"`, `"properties"`; many old names are alias macros; deprecations called out for 3.0 and 4.0.
- **Dependencies:** Provider model (`OSSL_LIB_CTX`, properties, `OSSL_PROVIDER`), `OSSL_PARAM`, digest-specific manpages, algorithm fetching docs.
- **Integration role:** Base primitive for hashing and for digest-backed operations (sign/verify, S/MIME metadata, provider-controlled tuning), including state copy/dup/serialize flows.
- **Risks/gotchas:** Must check init failures before update/final; XOF size semantics differ (`EVP_MD_get_size` vs `EVP_MD_CTX_get_size_ex`); `EVP_MD_CTX_ctrl` is legacy translation glue; serialized context import is version/provider sensitive and unsafe for untrusted input.
- **Study notes:** Treat this page as EVP digest control-plane + lifecycle contract, especially for provider-era migration from legacy APIs.

### `sources/security/openssl/doc/man3/EVP_DigestSignInit.pod`
- **Purpose:** High-level digest-then-sign API (`Init[_ex]`/`Update`/`Final` and one-shot `EVP_DigestSign`).
- **Important symbols/config:** `EVP_DigestSignInit_ex` takes `mdname`, `libctx`, `props`, optional params; digest/key compatibility matrix (RSA/DSA/ECDSA/EdDSA/HMAC/etc.); `EVP_MD_CTX_FLAG_FINALISE` behavior.
- **Dependencies:** `EVP_MD_CTX`, `EVP_PKEY_CTX`, provider implicit fetch, RNG (`RAND`) for some key types.
- **Integration role:** Standard signature generation path for provider-based keys and MAC-like `EVP_PKEY` algorithms.
- **Risks/gotchas:** `e` must be `NULL` in legacy init; some algos are non-streaming (PureEdDSA, one-shot only); continuation after `Final` may fail on providers that cannot duplicate contexts; ignoring init failure can cause undefined behavior.
- **Study notes:** Compare with verify page for mirrored semantics and subtle return/continuation constraints.

### `sources/security/openssl/doc/man3/EVP_DigestVerifyInit.pod`
- **Purpose:** High-level digest-then-verify API (`Init[_ex]`/`Update`/`Final` and one-shot `EVP_DigestVerify`).
- **Important symbols/config:** Same provider/digest selection model as sign; same digest/key compatibility matrix; `EVP_DigestVerifyFinal` return contract distinguishes invalid signature (`0`) from other errors (`<0` possible).
- **Dependencies:** `EVP_MD_CTX`, `EVP_PKEY_CTX`, provider implicit fetch.
- **Integration role:** Primary signature verification path, including streaming and one-shot flows.
- **Risks/gotchas:** Non-streaming algorithms require one-shot verify; context continuation after `Final` is provider-dependent; ignoring init failure leads to undefined follow-on calls.
- **Study notes:** Keep return-value handling strict: invalid signature is a normal negative result, not always a hard runtime failure.

### `sources/security/openssl/doc/man3/EVP_EC_gen.pod`
- **Purpose:** Small convenience APIs for EC key generation and affine-point encoding.
- **Important symbols/config:** `EVP_EC_gen(curve)`; `EVP_EC_affine2oct(x,y,field_len,...)` returns SEC1 2.3.4 octet form and allocates buffer to free with `OPENSSL_free`.
- **Dependencies:** EVP keymgmt path, BIGNUM, SEC1 point format expectations.
- **Integration role:** Utility entry points for fast EC key creation and explicit point-to-octet conversions for param builders.
- **Risks/gotchas:** Caller owns returned buffer in `affine2oct`; `field_len` must match curve field encoding size.
- **Study notes:** Good bridge between low-level coordinate handling and provider-style param APIs.

### `sources/security/openssl/doc/man3/EVP_EncodeInit.pod`
- **Purpose:** EVP Base64 encode/decode streaming and block APIs.
- **Important symbols/config:** Context APIs plus `EncodeUpdate/Final`, `DecodeUpdate/Final`, `EncodeBlock/DecodeBlock`; encode uses 48-byte input blocks -> 64 chars + newline; decode handles whitespace and PEM soft end marker `-`.
- **Dependencies:** `EVP_ENCODE_CTX` state machine; PEM compatibility behavior.
- **Integration role:** Shared textual transport layer for binary blobs in crypto tooling and file formats.
- **Risks/gotchas:** Buffer sizing is caller responsibility; `DecodeUpdate` return tri-state (`1`, `0`, `-1`) is semantically meaningful; padding/soft-end handling is easy to misuse.
- **Study notes:** OpenSSL 3.5 behavior note on `DecodeUpdate` output/padding handling is important for compatibility audits.

### `sources/security/openssl/doc/man3/EVP_EncryptInit.pod`
- **Purpose:** Master reference for symmetric cipher operations in EVP: fetch, context lifecycle, encrypt/decrypt/cipher generic calls, params/controls/flags, AEAD, pipelining.
- **Important symbols/config:** `EVP_CIPHER_fetch`, `EVP_EncryptInit_ex2`/`EVP_DecryptInit_ex2`, `EVP_CIPHER_CTX_{get,set}_params`, `EVP_CIPHER_CTX_ctrl`; extensive `OSSL_PARAM` names for AEAD/TLS/CTS/XTS/FIPS indicators; many renamed/deprecated aliases.
- **Dependencies:** Provider fetching, `OSSL_PARAM`, `EVP_PKEY`-adjacent ASN.1 helpers, TLS-related parameter conventions.
- **Integration role:** Central symmetric-crypto abstraction used across encryption, AEAD auth, TLS record handling, and algorithm introspection.
- **Risks/gotchas:** Must honor init/update/final ordering and output sizing; padding oracle implications on decrypt final; in-place/disjoint buffer constraints; legacy ctrl vs provider params mapping complexity; pipeline only for supporting fetched implementations.
- **Study notes:** Treat as “EVP cipher control surface”; AEAD sections and parameter tables are the key operational reference.

### `sources/security/openssl/doc/man3/EVP_KDF.pod`
- **Purpose:** Provider-era generic KDF API (fetch KDF, create/reset/dup context, derive bytes or `EVP_SKEY`, set/get params).
- **Important symbols/config:** `EVP_KDF_fetch`, `EVP_KDF_derive`, `EVP_KDF_derive_SKEY`, `EVP_KDF_CTX_set_SKEY`, `EVP_KDF_CTX_get_kdf_size`; common params (`pass`, `salt`, `iter`, `digest`, `cipher`, `info`, `maxmem_bytes`).
- **Dependencies:** Providers, `OSSL_PARAM`, `EVP_SKEY`/`EVP_SKEYMGMT` interop.
- **Integration role:** Unifies HKDF/scrypt/etc. under one interface and replaces older `EVP_PKEY`-KDF style.
- **Risks/gotchas:** Fixed-output KDFs require exact `keylen`; unknown params may be ignored; provider mismatch for opaque-key paths may force export/import fallback.
- **Study notes:** Prefer this API over legacy per-KDF `EVP_PKEY_CTX_set_*` controls for new code.

### `sources/security/openssl/doc/man3/EVP_KEM_free.pod`
- **Purpose:** Manage fetched `EVP_KEM` algorithm objects and enumerate metadata/capabilities.
- **Important symbols/config:** `EVP_KEM_fetch/free/up_ref`, `is_a`, `get0_name`, `names_do_all`, `gettable_ctx_params`, `settable_ctx_params`.
- **Dependencies:** Provider fetch framework and `EVP_PKEY_CTX_{get,set}_params` for KEM operation parameters.
- **Integration role:** Algorithm-discovery/introspection layer for encapsulation/decapsulation workflows.
- **Risks/gotchas:** Returned name/provider pointers are owned by object; reference counting discipline required.
- **Study notes:** Pair with KEM operation docs (`EVP_PKEY_encapsulate/decapsulate`) for actual use.

### `sources/security/openssl/doc/man3/EVP_KEYEXCH_free.pod`
- **Purpose:** Manage fetched key-exchange method objects (`EVP_KEYEXCH`) and discover context parameter support.
- **Important symbols/config:** `fetch/free/up_ref`, `is_a`, `get0_provider/name/description`, `*_ctx_params`.
- **Dependencies:** Provider algorithm fetching; key exchange params consumed via `EVP_PKEY_CTX`.
- **Integration role:** Metadata/control entry point for ECDH/DH-style provider implementations.
- **Risks/gotchas:** Same ownership/refcount concerns; `is_a`/name semantics rely on provider alias definitions.
- **Study notes:** Mostly a method-object management page, not the derive operation flow itself.

### `sources/security/openssl/doc/man3/EVP_KEYMGMT.pod`
- **Purpose:** Method-object API for provider key management implementations (`EVP_KEYMGMT`).
- **Important symbols/config:** `EVP_KEYMGMT_fetch/up_ref/free`, `is_a`, enumeration APIs, gettable/settable key params, keygen param introspection (`gen_*_params`).
- **Dependencies:** Provider model; consumed implicitly by most key APIs.
- **Integration role:** Core internal contract for import/export and key-parameter manipulation across algorithms.
- **Risks/gotchas:** Mostly indirect usage; parameter availability is provider-specific; fetched objects require lifecycle management.
- **Study notes:** Critical for understanding why many EVP key operations “implicitly fetch” keymgmt.

### `sources/security/openssl/doc/man3/EVP_MAC.pod`
- **Purpose:** Unified provider-era MAC API for HMAC/CMAC/KMAC/GMAC/etc., with context lifecycle, params, streaming, one-shot.
- **Important symbols/config:** `EVP_MAC_fetch`, `EVP_MAC_CTX_new`, `EVP_MAC_init[_SKEY]/update/final/finalXOF`, `EVP_Q_mac`; params include `key`, `iv`, `custom`, `salt`, `xof`, `digest`, `cipher`, `size`, `tls-data-size`.
- **Dependencies:** Providers, possible underlying digest/cipher selection, `OSSL_PARAM`, `EVP_SKEY`.
- **Integration role:** Replaces algorithm-specific MAC APIs with a consistent control interface.
- **Risks/gotchas:** Reinit behavior can require re-supplying IV for some MACs (e.g., GMAC); deprecated params (`digest-noinit`, `digest-oneshot`) are ignored; output sizing and param order matter.
- **Study notes:** Distinguish MAC context from underlying computation context when debugging provider interactions.

### `sources/security/openssl/doc/man3/EVP_OpenInit.pod`
- **Purpose:** Legacy envelope decryption helper: decrypt wrapped symmetric key with private key, then decrypt payload.
- **Important symbols/config:** `EVP_OpenInit/OpenUpdate/OpenFinal`; `OpenUpdate/Final` mirror `EVP_DecryptUpdate/Final`.
- **Dependencies:** EVP cipher and EVP_PKEY private-key decrypt path.
- **Integration role:** Convenience API for classic “hybrid encryption” receive-side flows.
- **Risks/gotchas:** Two-step init pattern possible (`priv` NULL first, then `type` NULL second); variable-length ciphers enforce recovered key-length compatibility.
- **Study notes:** Legacy convenience; modern code often uses explicit asymmetric + symmetric EVP primitives directly.

### `sources/security/openssl/doc/man3/EVP_PBE_CipherInit.pod`
- **Purpose:** Password-based encryption setup and PBE algorithm registry/query APIs.
- **Important symbols/config:** `EVP_PBE_CipherInit[_ex]`, `EVP_PBE_find[_ex]`, `EVP_PBE_alg_add[_type]`; `type` domain includes OUTER/PRF/KDF.
- **Dependencies:** ASN.1 OIDs/params (`X509_ALGOR`-style), cipher/digest NIDs, optional `libctx`/`propq` in `_ex`.
- **Integration role:** Bridges ASN.1 PBE algorithm identifiers to concrete EVP cipher/KDF setup.
- **Risks/gotchas:** Correct OID+params pairing is mandatory; mixed legacy/provider lookups can be subtle.
- **Study notes:** Useful when handling PKCS#5/#12 encoded structures rather than hand-configured KDF/cipher flows.

### `sources/security/openssl/doc/man3/EVP_PKEY2PKCS8.pod`
- **Purpose:** Convert private keys to/from PKCS#8 structures.
- **Important symbols/config:** `EVP_PKEY2PKCS8`, `EVP_PKCS82PKEY_ex` with `libctx/propq`, and legacy default-context variant.
- **Dependencies:** X509/PKCS8 structures, provider fetch during decode in `_ex`.
- **Integration role:** Serialization/deserialization bridge for private key storage/interchange.
- **Risks/gotchas:** All return `NULL` on failure; algorithm fetch context affects decode success.
- **Study notes:** Prefer `_ex` when provider/property selection must be explicit.

### `sources/security/openssl/doc/man3/EVP_PKEY_CTX_ctrl.pod`
- **Purpose:** Comprehensive algorithm-specific control API for `EVP_PKEY_CTX`, including generic ctrl functions and many typed helpers (RSA/DSA/DH/EC/KDF/KEM-related settings).
- **Important symbols/config:** `EVP_PKEY_CTX_ctrl`, `_ctrl_str`, `_ctrl_uint64`, digest setters, RSA padding/PSS/OAEP/MGF1, DH/ECDH KDF params, group name, ID fields, `set_kem_op`; includes deprecations.
- **Dependencies:** Key-type specific headers (`rsa.h`, `dsa.h`, `dh.h`, `ec.h`), provider params backend, numerous RFC/FIPS rules.
- **Integration role:** Legacy-compatible front-end for configuring key operations; still widely used wrappers over provider param APIs.
- **Risks/gotchas:** Operation/keytype mismatch yields errors (`-2` unsupported); ownership-transfer APIs (`set0_*`) are easy to misuse; security-sensitive behaviors (RSA PKCS#1 implicit rejection, TLS padding checks) must be understood.
- **Study notes:** Use alongside `EVP_PKEY_CTX_set_params` docs to map old ctrl-style tuning to provider-native parameters.

### `sources/security/openssl/doc/man3/EVP_PKEY_CTX_get0_libctx.pod`
- **Purpose:** Read back library context, property query, and active provider from an `EVP_PKEY_CTX`.
- **Important symbols/config:** `EVP_PKEY_CTX_get0_libctx`, `get0_propq`, `get0_provider`.
- **Dependencies:** `OSSL_LIB_CTX`, provider-based operations.
- **Integration role:** Diagnostics/introspection for provider selection and operation routing.
- **Risks/gotchas:** Returned pointers are borrowed; provider may be `NULL` if no provider-backed op is active.
- **Study notes:** Handy for debugging mixed legacy/provider behavior.

### `sources/security/openssl/doc/man3/EVP_PKEY_CTX_get0_pkey.pod`
- **Purpose:** Access primary and peer `EVP_PKEY` objects attached to an `EVP_PKEY_CTX`.
- **Important symbols/config:** `EVP_PKEY_CTX_get0_pkey`, `EVP_PKEY_CTX_get0_peerkey`.
- **Dependencies:** Context creation (`new`, `new_from_pkey`) and peer set APIs (`derive_set_peer*`).
- **Integration role:** Read-only context introspection during derive/sign/encrypt workflows.
- **Risks/gotchas:** Returned keys are owned by context; no refcount increment; do not free directly.
- **Study notes:** Use when constructing generic middleware around derive contexts.

### `sources/security/openssl/doc/man3/EVP_PKEY_CTX_get_algor.pod`
- **Purpose:** Generic API pattern to get/set full `AlgorithmIdentifier` or just params on EVP operation contexts.
- **Important symbols/config:** `EVP_TYPE_CTX_get_algor`, `_get_algor_params`, `_set_algor_params`; supports probe mode by passing `NULL`; returns `-2` if unsupported.
- **Dependencies:** `X509_ALGOR`, provider implementations that expose algorithm-id params.
- **Integration role:** ASN.1 parameter round-trip bridge between EVP ops and external encodings.
- **Risks/gotchas:** Existing `alg->parameters` may be overwritten; caller ownership rules depend on whether allocation occurred.
- **Study notes:** Added in 3.4; useful for generic CMS/X509 integration tooling.

### `sources/security/openssl/doc/man3/EVP_PKEY_CTX_new.pod`
- **Purpose:** Construct/duplicate/free public-key operation contexts through legacy IDs, names, or existing keys.
- **Important symbols/config:** `EVP_PKEY_CTX_new`, `_new_id`, `_new_from_name`, `_new_from_pkey`, `_dup`, `_is_a`; `ENGINE *e` must be `NULL`.
- **Dependencies:** `OSSL_LIB_CTX`, property query strings, provider key types and legacy NIDs.
- **Integration role:** Mandatory entry point for sign/verify/encrypt/decrypt/derive/keygen init sequences.
- **Risks/gotchas:** `new_from_*` arguments are not duplicated and must outlive ctx; ctx is not thread-shareable; `dup` not supported for active keygen ops.
- **Study notes:** Distinguish “key type” naming between legacy IDs and provider names for migration work.

### `sources/security/openssl/doc/man3/EVP_PKEY_CTX_set1_pbe_pass.pod`
- **Purpose:** Generic legacy `EVP_PKEY`-KDF helper to set password input.
- **Important symbols/config:** `EVP_PKEY_CTX_set1_pbe_pass`; string ctrl aliases `"pass"` / `"hexpass"`.
- **Dependencies:** `EVP_PKEY_CTX_ctrl_str` and KDF algorithms exposed via EVP_PKEY framework.
- **Integration role:** Common password input path for older KDF setup patterns.
- **Risks/gotchas:** Returns `-2` for unsupported algorithm contexts; legacy API scope is narrower than generic `EVP_KDF`.
- **Study notes:** Prefer `EVP_KDF` APIs for new implementations; keep for compatibility layers.

### `sources/security/openssl/doc/man3/EVP_PKEY_CTX_set_hkdf_md.pod`
- **Purpose:** Legacy EVP_PKEY HKDF control functions (extract/expand modes and inputs).
- **Important symbols/config:** `set_hkdf_mode`, `set_hkdf_md`, `set1_hkdf_salt`, `set1_hkdf_key`, `add1_hkdf_info`; mode enum defines required inputs.
- **Dependencies:** `EVP_PKEY_CTX` derive flow, digest selection.
- **Integration role:** Pre-`EVP_KDF` style HKDF configuration still used in existing code.
- **Risks/gotchas:** Mode-specific mandatory parameters; variable output means NULL-output length probing is not meaningful except extract-only; info total length capped (2048).
- **Study notes:** Map these controls to equivalent `EVP_KDF-HKDF` params during refactors.

### `sources/security/openssl/doc/man3/EVP_PKEY_CTX_set_params.pod`
- **Purpose:** Provider-native parameter transfer API for `EVP_PKEY_CTX`, replacing ctrl-centric configuration.
- **Important symbols/config:** `EVP_PKEY_CTX_set_params/get_params`, `*_settable_params/gettable_params`; `OSSL_PARAM` lists terminated by `OSSL_PARAM_END`.
- **Dependencies:** Provider keymgmt/keyexch/signature parameter schemas.
- **Integration role:** Uniform way to configure and query provider-backed key operations across algorithms.
- **Risks/gotchas:** Must call only after context is initialized for an operation; supported params vary by provider; `NULL` settable list may mean no params.
- **Study notes:** Central migration target from `EVP_PKEY_CTX_ctrl*` wrappers.

### `sources/security/openssl/doc/man3/EVP_PKEY_CTX_set_rsa_pss_keygen_md.pod`
- **Purpose:** RSA-PSS-specific controls for signing/verification restrictions and keygen policy constraints.
- **Important symbols/config:** `set_rsa_pss_keygen_md[_name]`, `set_rsa_pss_keygen_mgf1_md[_name]`, `set_rsa_pss_keygen_saltlen`; interacts with generic RSA padding and PSS saltlen controls.
- **Dependencies:** RSA-PSS key type (`EVP_PKEY_RSA_PSS`), digest/MGF1 settings.
- **Integration role:** Enforces policy-bound PSS keys and operation-time compatibility checks.
- **Risks/gotchas:** If any restriction is set, all key params become restricted; unsupported padding modes fail; verification auto salt detection constraints with restricted keys.
- **Study notes:** Important for cert/request workflows where RSA-PSS params must be encoded and enforced consistently.

### `sources/security/openssl/doc/man3/EVP_PKEY_CTX_set_scrypt_N.pod`
- **Purpose:** Legacy `EVP_PKEY` controls for scrypt KDF inputs and cost factors.
- **Important symbols/config:** `set1_scrypt_salt`, `set_scrypt_N/r/p`, `set_scrypt_maxmem_bytes`; string ctrls mirror names.
- **Dependencies:** `EVP_PKEY_CTX_set1_pbe_pass`, derive workflow, scrypt algorithm support.
- **Integration role:** Compatibility path for password-based key derivation setup.
- **Risks/gotchas:** Excessive cost factors can exceed memory limit and fail; returns `-2` when unsupported.
- **Study notes:** New code should move to `EVP_KDF-SCRYPT` via `EVP_KDF`.

### `sources/security/openssl/doc/man3/EVP_PKEY_CTX_set_tls1_prf_md.pod`
- **Purpose:** Legacy controls for TLS PRF key derivation (`EVP_PKEY_TLS1_PRF`).
- **Important symbols/config:** `set_tls1_prf_md`, `set1_tls1_prf_secret`, `add1_tls1_prf_seed`; string ctrls include `md/secret/seed` and hex variants; `EVP_md5_sha1` special-cased for TLS 1.0/1.1 PRF behavior.
- **Dependencies:** `EVP_PKEY_derive` and digest implementations.
- **Integration role:** Implements TLS PRF material derivation in EVP_PKEY KDF style.
- **Risks/gotchas:** Digest/secret/seed are mandatory; seed aggregate length capped (1024); variable output length means NULL-buffer probing is not meaningful.
- **Study notes:** Legacy KDF path; for broader KDF architecture, align with `EVP_KDF` APIs where possible.


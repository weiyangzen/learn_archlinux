# Research: sources/security/openssl/doc/man7/provider-storemgmt.pod

Source group: `group-027005-30ce25e29acb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/doc/man7/provider-signature.pod`

**Purpose**
- Defines the provider-side `OSSL_OP_SIGNATURE` contract: dispatch functions, required/optional function sets, parameter model, and expected return semantics for sign/verify flows in OpenSSL 3.x.

**Important symbols / configuration**
- Core lifecycle: `OSSL_FUNC_signature_newctx`, `freectx`, optional `dupctx`.
- Operation families:
  - Raw/pre-digested: `sign_init/sign`, `verify_init/verify`.
  - Message-oriented: `*_message_init/update/final` (+ one-shot via `sign`/`verify` with whole message semantics).
  - Digest-integrated: `digest_sign_*`, `digest_verify_*` (streaming + one-shot).
  - Recover: `verify_recover_init/verify_recover` (e.g., RSA).
- Context params API pairs must be implemented together if present:
  - `get_ctx_params` + `gettable_ctx_params`
  - `set_ctx_params` + `settable_ctx_params`
  - md-param equivalents.
- TLS-critical requirement: provider signature must implement digest-sign and digest-verify paths to be usable by `libssl`.
- High-impact params:
  - `digest`, `properties`, `signature`, `digest-size`, `algorithm-id`, `nonce-type`, `kat`.
  - FIPS-related flags: `fips-indicator`, `verify-message`, `key-check`, `digest-check`, `sign-check`, `sign-x931-pad-check`.

**Dependencies**
- Structural dependencies: `OSSL_DISPATCH`, `OSSL_ALGORITHM`, `OSSL_PARAM`.
- Runtime dependencies:
  - Requires matching key-management (`OSSL_OP_KEYMGMT`) support for key import/load/gen.
  - Consumed through EVP APIs (`EVP_PKEY_*`, `EVP_DigestSign*`, `EVP_DigestVerify*`) and ASN.1 signing paths (`ASN1_item_sign_ctx`).

**Integration role**
- This is the bridge between provider-native signature implementations and high-level EVP/libssl usage, including certificate/TLS handshake signing and verification.

**Risks / pitfalls**
- Implementing only raw sign/verify breaks TLS compatibility.
- Param pair incompleteness can cause capability mismatches.
- Deterministic nonce (`nonce-type=1`) requires explicit digest selection; FIPS behavior differs by algorithm (DSA vs ECDSA).
- Ambiguous return handling: verify functions use `1` match, `0` non-match, `<0` failure; non-verify functions treat failure as `0` or negative.
- Doc consistency risk: MD-param function names/descriptions contain naming inconsistencies/typos (`get_md_ctx` vs `get_ctx_md`, `set_ms_ctx_params` typo), so implementers should cross-check headers/man3 docs.

**Study notes**
- Minimum viable provider signature implementation for broad compatibility should prioritize digest-sign/digest-verify APIs first.
- Treat `algorithm-id` support as important for X.509/CMS ecosystems, not just raw crypto operations.

---

## FILE: `sources/security/openssl/doc/man7/provider-skeymgmt.pod`

**Purpose**
- Specifies provider-side `SKEYMGMT` interface for opaque symmetric key objects (`EVP_SKEY`), focusing on simple import/export/generate/free and key ID reporting.

**Important symbols / configuration**
- Object lifecycle/data movement:
  - `OSSL_FUNC_skeymgmt_import`, `export`, `generate`, `free`.
- Metadata/config:
  - `imp_settable_params`, `gen_settable_params`.
  - `get_key_id` returns printable key identifier string.
- Selection bits for export:
  - `OSSL_SKEYMGMT_SELECT_SECRET_KEY`, `..._PARAMETERS`, `..._ALL`.
- Common params:
  - `"raw-bytes"` (`SKEY_PARAM_RAW_BYTES`)
  - `"key-length"` (`SKEY_PARAM_KEY_LENGTH`)

**Dependencies**
- Uses `OSSL_PARAM` and provider dispatch plumbing.
- Designed to interoperate with same-provider opaque-key consumers (example: `mac_init_opaque` style flows).

**Integration role**
- Internal glue operation for symmetric key material management when keys stay provider-native/opaque rather than using generic EVP_PKEY keymgmt paths.

**Risks / pitfalls**
- Same-provider constraint is critical: opaque key object layout must match consuming algorithms in that provider.
- `get_key_id` ownership is unusual: returned string is freed by `EVP_SKEY_free()`, so callers must copy if needed.
- `import`/`generate` both allocate key object; missing clear ownership handling can leak or double-free.

**Study notes**
- Interface is intentionally smaller than `KEYMGMT`; use it when symmetric opaque key workflows are desired and provider-internal cohesion is guaranteed.
- Introduced in OpenSSL 3.5, so availability/version gating matters for downstream consumers.

---

## FILE: `sources/security/openssl/doc/man7/provider-storemgmt.pod`

**Purpose**
- Defines provider-side `OSSL_OP_STORE` contract for loading/exporting/deleting objects from URI/BIO-backed stores via provider-native object abstraction.

**Important symbols / configuration**
- Open/load lifecycle:
  - `store_open`, `store_attach`, `store_load`, `store_eof`, `store_close`.
  - Extended open: `store_open_ex` (params + passphrase callback at open time).
- Context params:
  - `store_settable_ctx_params`, `store_set_ctx_params`.
- Cross-provider handoff:
  - `store_export_object` exports provider-native object as `OSSL_PARAM`.
- Mutating op:
  - `store_delete`.
- Load/search params:
  - `expect`, `subject`, `issuer`, `serial`, `digest`, `fingerprint`, `alias`, `properties`, `input-type`.

**Dependencies**
- Depends on core object abstraction (`provider-object(7)`), decoder ecosystem, and potential keymgmt loading paths.
- Uses callbacks heavily: object callback, export callback, passphrase callback.

**Integration role**
- Entry point from `ossl_store`/certificate-key loading flows into provider-controlled storage formats and back into generic OpenSSL structures.

**Risks / pitfalls**
- URI semantics are provider-defined; interoperability/portability depends on provider documentation quality.
- If `open_ex` is absent, fallback to `open` may miss pre-load unlocking behavior.
- Callback-driven transient `OSSL_PARAM` lifetime requires strict no-retain usage patterns.
- Search params are hints/filters; inconsistent provider behavior can cause surprising result sets.

**Study notes**
- `expect` is optimization hint, not trust boundary; caller still validates object type.
- Useful pattern: combine `issuer` + `serial` for precise certificate retrieval.

---

## FILE: `sources/security/openssl/doc/man7/provider.pod`

**Purpose**
- Top-level architecture doc for OpenSSL provider model: initialization contract, operation discovery, operation catalog, naming rules, and dependency caveats.

**Important symbols / configuration**
- Provider init signature:
  - `int NAME(const OSSL_CORE_HANDLE *handle, const OSSL_DISPATCH *in, const OSSL_DISPATCH **out, void **provctx);`
- Central discovery function:
  - `provider_query_operation(provctx, operation_id, no_store)` with `OSSL_FUNC_PROVIDER_QUERY_OPERATION`.
- Operation IDs via `OSSL_OP_*` (digest, cipher, MAC, KDF, keyexch, asym cipher, KEM, encoder, decoder, rand, keymgmt, signature, store).
- Naming scheme guidance:
  - `ALGNAME[VERSION][-SUBNAME][-SIZE][-MODE]`, case-insensitive.

**Dependencies**
- Provider-core ABI: `OSSL_DISPATCH`, `OSSL_ALGORITHM`, `OSSL_CORE_HANDLE`.
- Cross-links to per-operation manpages for concrete contracts.

**Integration role**
- Serves as architectural map for all provider operations and how libcrypto fetches algorithm implementations.

**Risks / pitfalls**
- No declarative provider dependency mechanism in core; providers must avoid or defensively handle external provider assumptions.
- Naming clashes across providers are unresolved unless property queries disambiguate; selection may be unspecified.
- Initialization must not assume other providers are already initialized.

**Study notes**
- For predictable runtime behavior, pair algorithm fetches with explicit property queries and provider activation strategy.
- `no_store` can influence caching/reference behavior; relevant to dynamically varying implementations.

---

## FILE: `sources/security/openssl/doc/man7/proxy-certificates.pod`

**Purpose**
- Explains RFC 3820 proxy certificates in OpenSSL: validity requirements, enablement flags, creation examples, and app-side policy evaluation pattern.

**Important symbols / configuration**
- Enable verification explicitly:
  - `X509_V_FLAG_ALLOW_PROXY_CERTS` via `X509_STORE_CTX_set_flags` or `X509_VERIFY_PARAM_set_flags`.
- Required proxy cert properties:
  - Issuer is EE/proxy cert, must include `proxyCertInfo`, must not include `subjectAltName`/`issuerAltName`, subject equals issuer + one `CN`.
- Config snippets:
  - `basicConstraints = CA:FALSE`
  - `proxyCertInfo = critical,...` with `language`, `pathlen`, `policy`.
- Policy syntaxes:
  - `text:`, `hex:`, `file:`.

**Dependencies**
- Relies on X.509 validation callback flow (`X509_verify_cert` callbacks), extension parsing (`NID_proxyCertInfo`), and optionally TLS hook (`SSL_CTX_set_cert_verify_callback`).

**Integration role**
- Adds delegation semantics on top of standard certificate validation; application must interpret and accumulate rights across proxy chain.

**Risks / pitfalls**
- Security-sensitive: policy interpretation is application-defined; poor rights-composition logic can over-grant privileges.
- Callback ordering matters; policy processing must align with cert chain traversal timing.
- Explicit flag requirement means unaware apps won’t accept proxy certs by default (intentional safety boundary).

**Study notes**
- The included callback skeleton is a reference design: ex_data index + shared rights structure + post-verify rights check.
- Strong candidate for custom security review in any deployment using delegated identities.

---

## FILE: `sources/security/openssl/doc/man7/x509.pod`

**Purpose**
- High-level orientation page for OpenSSL X.509 object families and function naming conventions.

**Important symbols / configuration**
- Core types:
  - `X509`, `X509_CRL`, `X509_REQ`, plus `X509_NAME`, `X509_ATTRIBUTE`, `X509_EXTENSION`, `X509_INFO`.
- Naming patterns:
  - `X509_*`, `d2i_*`, `i2d_*` families for object operations and DER conversion.

**Dependencies**
- Links conceptually to ITU-T X.509 / PKIX RFC models and OpenSSL parsing/encoding APIs.

**Integration role**
- Acts as an index page directing developers to specific man3 APIs for certificate, CRL, request, and extension handling.

**Risks / pitfalls**
- Minimal detail by design; relying on this page alone can lead to misuse of lower-level APIs without checking object-specific docs.
- Mentions older RFC references; implementers should verify modern profile requirements in the specific validation/usage context.

**Study notes**
- Treat this as taxonomy and entry-point documentation; consult referenced manpages for behavior, ownership, and error semantics.


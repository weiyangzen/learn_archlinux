# Research: sources/security/openssl/crypto/x509/x_pubkey.c

Source group: `group-026943-96c964408742`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/x509/x_pubkey.c`

- **Purpose:** Implements `X509_PUBKEY` (SubjectPublicKeyInfo) ASN.1 lifecycle plus conversion between DER SPKI and `EVP_PKEY`, including legacy (`ameth`) and provider (`OSSL_DECODER/ENCODER`) paths.
- **Important symbols/configuration:**
  - `struct X509_pubkey_st`: `algor`, `public_key`, cached `pkey`, `libctx`, `propq`, `flag_force_legacy`.
  - ASN.1 wiring: `X509_PUBKEY_INTERNAL`, `x509_pubkey_ff`, `IMPLEMENT_EXTERN_ASN1`, `IMPLEMENT_ASN1_FUNCTIONS`.
  - Decode core: `x509_pubkey_ex_d2i_ex()` does ASN.1 parse, opportunistic key decode, error-mark cleanup, provider fallback.
  - Legacy decode gate: `x509_pubkey_decode()` only runs when `flag_force_legacy` is set.
  - Public APIs: `X509_PUBKEY_set/get/get0`, `d2i_PUBKEY_ex`, `i2d_PUBKEY`, algorithm-specific `d2i_/i2d_` wrappers for RSA/DSA/DH/EC/ECX.
  - Special OID mapping: `NID_rsaesOaep` mapped to RSA for TPM EK interop.
- **Dependencies:** ASN.1 core (`asn1t`), X509/EVP internals, provider encoder/decoder APIs, low-level key types (`RSA/DSA/DH/EC/ECX`), object/NID conversion.
- **Integration role:** Central SPKI bridge used by certificate/CSR parsing and generic key import/export. Keeps compatibility across deprecated low-level APIs and provider-native keys.
- **Risks/edge cases:**
  - Ownership-heavy `set0` APIs (`X509_PUBKEY_set0_*`) can leak/double-free if caller misuses transfer semantics.
  - Opportunistic decode intentionally suppresses non-fatal decode errors; later `get0` may fail with decode error.
  - Mixed legacy/provider behavior can produce surprising algorithm support differences.
  - `i2d_PUBKEY` has split behavior (`ameth` vs `keymgmt`) and pointer/buffer ownership subtleties.
- **Study notes:** Track call graph from `d2i_X509`/`d2i_X509_REQ` into `X509_PUBKEY_get0`; compare provider decode behavior with `ossl_spki2typespki_der_decode()` and algorithm fetch/property query flow.

## `sources/security/openssl/crypto/x509/x_req.c`

- **Purpose:** Defines ASN.1 encoding/decoding for CSR structures (`X509_REQ_INFO`, `X509_REQ`) with compatibility handling for malformed PKCS#10 attribute encoding.
- **Important symbols/configuration:**
  - `rinf_cb()`: initializes `attributes` stack post-new; supports “missing empty attributes field” tolerance.
  - `req_cb()`: manages `distinguishing_id`, libctx/propq lifecycle, duplication behavior including explicit pubkey duplication.
  - ASN.1 templates: `ASN1_SEQUENCE_enc(X509_REQ_INFO, ..., rinf_cb)` and `ASN1_SEQUENCE_ref(X509_REQ, req_cb)`.
  - Context APIs: `ossl_x509_req_set0_libctx()`, `X509_REQ_new_ex()`.
- **Dependencies:** ASN.1 template/callback framework, `X509_PUBKEY_*`, EVP key duplication, internal libctx/property query plumbing.
- **Integration role:** CSR object constructor/parser layer; ensures CSRs can be decoded from non-compliant encodings while preserving modern provider context fields.
- **Risks/edge cases:**
  - Accepting omitted attributes improves interop but can normalize invalid encodings.
  - Duplication path depends on successful pubkey extraction/dup/set; failures surface as internal/EVP errors.
  - `distinguishing_id` is manually managed in callbacks; incorrect callback sequencing would leak or stale-pointer.
- **Study notes:** Review where `distinguishing_id` is consumed (likely CMP/CRMF-related flows) and how CSR signature verification interacts with possibly re-materialized pubkeys.

## `sources/security/openssl/crypto/x509/x_x509.c`

- **Purpose:** Defines ASN.1 for certificate internals (`X509_CINF`) and top-level `X509`, with custom callbacks for cache cleanup/init, ex_data handling, and libctx propagation; also handles AUX-extended certificate encode/decode.
- **Important symbols/configuration:**
  - `x509_cb()`: handles `ASN1_OP_D2I_PRE`, `NEW_POST`, `FREE_POST`, `DUP_POST`, `GET0_LIBCTX/PROPQ`.
  - Cache/reset fields: `ex_cached`, key usage bits, pathlen fields, extension-derived caches (`skid`, `akid`, `policy_cache`, etc.).
  - AUX I/O: `d2i_X509_AUX()`, `i2d_X509_AUX()`, `i2d_x509_aux_internal()` for cert + appended trusted metadata.
  - Constructors/context: `ossl_x509_set0_libctx()`, `X509_new_ex()`.
  - Utility accessors: signature getters, distinguishing ID setters/getters.
- **Dependencies:** ASN.1/X509/X509v3 internals, policy cache, name constraints, RFC3779 types, ex_data subsystem, aux structure codec.
- **Integration role:** Core certificate object serialization/deserialization and runtime cache lifecycle management used across validation, chain building, and store operations.
- **Risks/edge cases:**
  - Heavy callback cleanup logic must stay in sync with struct fields to avoid leaks/UAF.
  - `d2i_X509_AUX` trusts trailing AUX parse if bytes remain; malformed trailers can invalidate otherwise good cert objects.
  - `i2d_X509_AUX` carefully preserves `*pp` on error; lower-level i2d hygiene still matters.
- **Study notes:** Cross-check cache invalidation sites (`enc.modified`, extension parsing) and how `aux` trust metadata is consumed by `X509_STORE` policy/trust checks.

## `sources/security/openssl/crypto/x509/x_x509a.c`

- **Purpose:** Implements `X509_CERT_AUX` (optional trusted-certificate metadata appended to cert encoding) and mutators/accessors for alias, keyid, trust, reject.
- **Important symbols/configuration:**
  - ASN.1 schema `X509_CERT_AUX`: `trust`, `reject`, `alias`, `keyid`, `other`.
  - Lazy aux allocator: `aux_get()`.
  - Mutators: `X509_alias_set1`, `X509_keyid_set1`, `X509_add1_trust_object`, `X509_add1_reject_object`, clear helpers.
  - Accessors: `X509_trusted`, `X509_alias_get0`, `X509_keyid_get0`, `X509_get0_trust_objects`, `X509_get0_reject_objects`.
- **Dependencies:** ASN.1 object/string/stack APIs, `OBJ_dup`, core X509 struct (`x->aux`).
- **Integration role:** Supplies local trust-store metadata that standard X.509 decoders ignore but `*_X509_AUX` paths preserve for administrative trust decisions.
- **Risks/edge cases:**
  - Intended for trusted local sources only; using AUX from untrusted input can affect trust behavior.
  - `set1` APIs clear fields when input is `NULL`; callers must handle “clear vs absent” semantics.
  - Stack/object duplication failures can partially modify trust/reject sets if caller ignores return codes.
- **Study notes:** Follow downstream trust evaluation logic (`X509_check_trust`/store lookup) to see exact precedence of AUX trust/reject OIDs versus EKU/policy constraints.


# Research: sources/security/gnutls/lib/x509/pkcs7-output.c

Source group: `group-026680-ca8482ed774a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/lib/x509/output.c`

- **Purpose**
  - Central human-readable printer for X.509 objects: certificates, CRLs, CSRs, public keys, and extension lists.
  - Implements public APIs: `gnutls_x509_crt_print`, `gnutls_x509_crl_print`, `gnutls_x509_crq_print`, `gnutls_pubkey_print`, `gnutls_x509_ext_print`.

- **Important symbols / configuration**
  - Formatting helpers/macros: `addf`, `adds`, `NON_NULL`, `ERROR_STR`.
  - Core extension dispatcher: `print_extension()` with OID-based branching and duplicate-extension counters via `ext_indexes_st`.
  - Name/IDN handling: `print_name`, `print_idn_name`, `print_idn_email` (embedded-NUL warning + punycode reverse mapping).
  - Key/signature naming helpers: `get_pk_name`, `get_sign_name`, `crq_get_*`, `crl_get_sign_name`.
  - Security-relevant warnings: broken signature algorithm check via `gnutls_sign_is_secure2(..., GNUTLS_SIGN_FLAG_SECURE_FOR_CERTS)`.

- **Dependencies**
  - Heavy use of GnuTLS X.509/public-key APIs and internal buffer/X.509 helpers.
  - ASN.1 decoding paths for specialized extensions (`issuer_sign_tool`, string decode helpers).
  - IP/CIDR rendering helpers from `ip.h`; IDNA helpers; TLS extension-name mapping (`gnutls_ext_get_name`).

- **Integration role**
  - Presentation layer for parsed X.509 data used by tooling/CLI/logging.
  - Consolidates extension decoding output paths reused across cert/CSR/CRL print functions.
  - Bridges low-level parsed structures into stable text contracts.

- **Risks**
  - Very large OID dispatch chain is maintenance-heavy; new extensions can be missed or inconsistently rendered.
  - Some fallback paths print raw ASCII/hexdump of unknown DER content (safe but noisy).
  - In-place SAN mutation for embedded NUL replacement (`!`) is defensive for display but surprising if callers expect immutable raw datum semantics.

- **Study notes**
  - Good map of supported extension OIDs and how GnuTLS models each one.
  - Compare `FULL` vs `FULL_NUMBERS` vs `ONELINE`/`COMPACT` output behavior.
  - Track how SPKI/signature parameter extraction is split between cert/CSR paths.

---

## `sources/security/gnutls/lib/x509/pkcs12.c`

- **Purpose**
  - Main PKCS#12 container parsing/building/MAC logic: import/export, bag access/set, MAC generate/verify, and high-level `simple_parse`.

- **Important symbols / configuration**
  - Public APIs: `gnutls_pkcs12_init/deinit/import/export/export2/get_bag/set_bag/generate_mac* /verify_mac/simple_parse/mac_info`.
  - PBMAC1 support OID: `PBMAC1_OID` (`1.2.840.113549.1.5.14`).
  - Core internals: `_decode_pkcs12_auth_safe`, `_pkcs12_decode_safe_contents`, `_pkcs12_encode_safe_contents`.
  - `gnutls_pkcs12_simple_parse` implements “single key/cert pair + optional CRL” extraction heuristic.
  - FIPS behavior: PBMAC1 forced in FIPS mode for generation; legacy PKCS#12 KDF marked not-approved via FIPS state transitions.

- **Dependencies**
  - `libtasn1` for ASN.1 tree decode/encode.
  - PKCS#7 encryption/decryption helpers (`_gnutls_pkcs7_*`) for encrypted bags.
  - PKCS#12 KDF/MAC helpers from sibling files.
  - X.509 object import/export and key-id extraction for key/cert matching.

- **Integration role**
  - Container orchestration layer between ASN.1 PFX structure, bags, and crypto primitives.
  - Primary API path used by apps to consume `.p12/.pfx` with minimal manual ASN.1 handling.

- **Risks**
  - `simple_parse` intentionally simplistic: ambiguous multi-key/multi-cert files may not yield intended pair.
  - Matching cert to key uses key IDs; nonstandard or missing IDs can degrade results.
  - Error paths are complex due to many allocations/partial outputs; correctness depends on cleanup consistency.

- **Study notes**
  - Read alongside `pkcs12_bag.c` and `pkcs7-crypt.c` for full encrypted-bag flow.
  - Inspect MAC branch split (PBMAC1 vs classic PKCS#12 MAC) and interoperability implications.

---

## `sources/security/gnutls/lib/x509/pkcs12_bag.c`

- **Purpose**
  - PKCS#12 bag object lifecycle and element manipulation (data/key/cert/CRL/attributes), plus bag-level encrypt/decrypt.

- **Important symbols / configuration**
  - Public APIs: `gnutls_pkcs12_bag_init/deinit/get_type/get_count/get_data/set_data/set_crt/set_crl/set_privkey/set/get_key_id/set/get_friendly_name/encrypt/decrypt/enc_info`.
  - Internal bag content wrappers: `_pkcs12_decode_crt_bag`, `_pkcs12_encode_crt_bag`.
  - Attribute OIDs handled: local key ID (`KEY_ID_OID`), friendly name (`FRIENDLY_NAME_OID`).

- **Dependencies**
  - ASN.1 bag schema encode/decode via `libtasn1`.
  - PKCS#7 encrypt/decrypt glue in `_gnutls_pkcs7_encrypt_data` / `_gnutls_pkcs7_decrypt_data`.
  - X.509 DER export helpers for cert/CRL insertion.

- **Integration role**
  - Intermediate data model used by `pkcs12.c` for reading/writing AuthenticatedSafe contents.
  - Encapsulates bag attribute semantics needed for key/cert pairing metadata.

- **Risks**
  - Friendly-name conversion/writing is BMPString-oriented and simplistic (UTF handling details matter).
  - Bag type constraints (single encrypted/key element rule) are enforced; misuse gives `GNUTLS_E_INVALID_REQUEST`.
  - Caller receives internal pointers on getters; lifetime tied to bag object.

- **Study notes**
  - Useful to map which bag types are fully supported vs passed through/opaque.
  - Follow encryption path: encode safe contents -> PKCS#7 encryptedData blob -> bag type `GNUTLS_BAG_ENCRYPTED`.

---

## `sources/security/gnutls/lib/x509/pkcs12_encr.c`

- **Purpose**
  - Implements classic PKCS#12 string-to-key derivation (`_gnutls_pkcs12_string_to_key`) used for key/IV/MAC material in non-PBES2/PBMAC1 flows.

- **Important symbols / configuration**
  - Constants: `MAX_PASS_LEN`, `MAX_V_SIZE`.
  - ID selector semantics per PKCS#12: `1=KEY`, `2=IV`, `3=MAC`.
  - Hash block-size-dependent `v_size` handling (SHA/GOST families).
  - Password handling distinguishes `NULL` password from empty string (explicitly documented).

- **Dependencies**
  - Internal digest API + MPI arithmetic (`_gnutls_mpi_*`) for PKCS#12 diversifier math.
  - UTF-8 to UCS-2 conversion helper for PKCS#12 password encoding.

- **Integration role**
  - Core KDF primitive called by PKCS#12 MAC/encryption code (`pkcs12.c`, `pkcs7-crypt.c`) for legacy schemas.

- **Risks**
  - Legacy algorithm by design; not modern KDF hardness profile.
  - Sensitive temporary buffers exist; cleanup paths free but not all intermediates are explicitly zeroized here.
  - Strict max password size may reject extreme inputs.

- **Study notes**
  - Compare with PBKDF2-based paths in `pkcs7-crypt.c` to understand migration/security posture.
  - Check callsites for FIPS-state handling since this function itself is crypto-primitive only.

---

## `sources/security/gnutls/lib/x509/pkcs7-attrs.c`

- **Purpose**
  - Minimal linked-list API for PKCS#7 attribute collections (add/get/deinit).

- **Important symbols / configuration**
  - Public APIs: `gnutls_pkcs7_add_attr`, `gnutls_pkcs7_get_attr`, `gnutls_pkcs7_attrs_deinit`.
  - Optional octet-string wrapping/unwrapping via `GNUTLS_PKCS7_ATTR_ENCODE_OCTET_STRING`.
  - Data model: `gnutls_pkcs7_attrs_st` singly linked list (prepend on add).

- **Dependencies**
  - Generic datum copy and ASN.1 string encode/decode helpers.

- **Integration role**
  - Attribute container used by PKCS#7 signing info paths and print logic.

- **Risks**
  - `add_attr` failure deinitializes previous list (documented behavior, but easy caller footgun).
  - Index-based retrieval on linked list is linear.

- **Study notes**
  - Confirm callers handle ownership/lifetime correctly (OID pointer is borrowed; datum is newly allocated on get).

---

## `sources/security/gnutls/lib/x509/pkcs7-crypt.c`

- **Purpose**
  - PKCS#7 encryptedData crypto engine and schema/parameter machinery for PBES1/PBES2/PKCS#12 PBE and PBMAC1 helpers.

- **Important symbols / configuration**
  - OID/schema table: `avail_pkcs_cipher_schemas` maps flags, schema IDs, ciphers, OIDs, and decrypt-only status.
  - Key exported internals:  
    - `_gnutls_pkcs7_encrypt_data`, `_gnutls_pkcs7_decrypt_data`  
    - `_gnutls_read_pkcs_schema_params`, `_gnutls_pkcs_write_schema_params`  
    - `_gnutls_pkcs_generate_key`, `_gnutls_pkcs_raw_encrypt_data`, `_gnutls_pkcs_raw_decrypt_data`  
    - PBMAC1 helpers `_gnutls_pbmac1`, `_gnutls_read_pbmac1_params`, `_gnutls_write_pbmac1_params`.
  - Defaults/fallbacks: schema selection defaults to PBES2 AES-256 when flags don’t match.
  - Parameter validation: iteration count bounds, salt sizes, key size checks, padding checks.

- **Dependencies**
  - ASN.1 parsing/encoding (`libtasn1`), cipher/HMAC/PBKDF2 primitives, password normalization, PKCS#12 KDF (`_gnutls_pkcs12_string_to_key`), PBES1 helpers.

- **Integration role**
  - Shared cryptographic backend for PKCS#12 bag encryption and decryption plus MAC parameter processing.
  - Central compatibility layer across legacy and modern password-based encryption schemes.

- **Risks**
  - Broad algorithm surface (including legacy DES/RC2/ARCFOUR) increases downgrade/interoperability complexity.
  - Correctness depends on strict ASN.1 parameter parsing and padding verification paths.
  - Sensitive material handling is careful in many paths (zeroize/free), but complexity is high and audit-critical.

- **Study notes**
  - Follow schema transitions: OID -> generic schema -> concrete cipher schema.
  - Track PBES2 GOST special-case OID handling and PRF choices.
  - Verify where decrypt-only algorithms are rejected on encryption path.

---

## `sources/security/gnutls/lib/x509/pkcs7-output.c`

- **Purpose**
  - Human-readable PKCS#7 signature/container output (`gnutls_pkcs7_print_signature_info`, `gnutls_pkcs7_print`).

- **Important symbols / configuration**
  - Attribute OID name map `pkcs7_attrs` for friendly rendering.
  - `print_pkcs7_info` prints signer identity, signing time, algorithm, and attributes (full mode).
  - In full format, embeds PEM-encoded included certs and CRLs.

- **Dependencies**
  - PKCS#7 signature info extraction APIs, DN import/stringify via X.509 DN APIs, hex/base64 helpers.

- **Integration role**
  - Output/reporting layer for signed-data inspection and diagnostics.

- **Risks**
  - Mostly display-only risk; unknown attributes are shown raw hex, so semantic decoding is limited.
  - Full mode can emit large output for containers with many certs/CRLs.

- **Study notes**
  - Useful reference for what signer metadata GnuTLS exposes through `gnutls_pkcs7_signature_info_st`.
  - Compare compact vs full behavior when building tooling around deterministic output.


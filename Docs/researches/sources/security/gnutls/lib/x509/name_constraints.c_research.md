# Research: sources/security/gnutls/lib/x509/name_constraints.c

Source group: `group-026679-2ce6c55cbd70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/lib/x509/ip.c`
- **Purpose:** Utility layer for IP/CIDR handling used by X.509 name constraints and CIDR import/export paths.
- **Important symbols/config:**
  - `_gnutls_mask_to_prefix()` validates netmask shape (`1*0*`) and returns prefix length.
  - `_gnutls_ip_to_string()` / `_gnutls_cidr_to_string()` format RFC5280 binary IP/CIDR to text.
  - `gnutls_x509_cidr_to_rfc5280()` parses `IP/prefix` text and emits RFC5280 binary (`ip || mask`).
  - `_gnutls_mask_ip()` canonicalizes network address by masking host bits.
- **Dependencies:** `arpa/inet.h` (`inet_ntop`, `inet_pton`), GnuTLS alloc/log/error helpers.
- **Integration role:** Feeds/consumes name-constraints IP data format used elsewhere (`name_constraints.c`, `ip-in-cidr` checks).
- **Risks:** Prefix parse via `strtol` does minimal trailing-junk validation; `_gnutls_cidr_to_string()` may print negative prefix if malformed mask reaches it; error cleanup must preserve datum ownership.
- **Study notes:** Track RFC5280 binary CIDR representation (address + full mask, not prefix byte).

## `sources/security/gnutls/lib/x509/ip.h`
- **Purpose:** Internal declarations for IP/CIDR helpers.
- **Important symbols:** Prototypes for `_gnutls_mask_to_prefix`, `_gnutls_ip_to_string`, `_gnutls_cidr_to_string`, `_gnutls_mask_ip`.
- **Dependencies:** Included by X.509 internals that manipulate IP constraints.
- **Integration role:** Contract boundary between CIDR parsing/formatting logic and callers.
- **Risks:** None beyond keeping signature/semantics in sync with `ip.c`.
- **Study notes:** Thin header; behavior docs live in implementation comments.

## `sources/security/gnutls/lib/x509/key_decode.c`
- **Purpose:** Decodes X.509 SubjectPublicKeyInfo algorithm params and public keys into `gnutls_pk_params_st`/`gnutls_x509_spki_st`.
- **Important symbols/config:**
  - Per-algo decoders: RSA/DSA/ECC/EdDSA/X25519/X448/GOST/ML-DSA.
  - `_gnutls_x509_read_pubkey_params()` then `_gnutls_x509_read_pubkey()` sequencing is mandatory.
  - RSA-PSS/OAEP parameter parsing (`check_mgf1`, trailer/salt checks, OAEP label decoding).
  - `_gnutls_x509_check_pubkey_params()` enforces PSS/OAEP size constraints vs modulus bits.
- **Dependencies:** `libtasn1`, OID-to-algo/digest mapping, ECC/GOST MPI helpers.
- **Integration role:** Core decode path used by cert/CRQ key extraction (`mpi.c` calls into this).
- **Risks:** Complex ASN.1 defaults/optionals (e.g., SHA-1 default semantics) and memory ownership on partial failures; strictness differences could affect interoperability.
- **Study notes:** Follow error mapping paths (`_gnutls_asn2err`, specific GNUTLS errors) for caller behavior.

## `sources/security/gnutls/lib/x509/key_encode.c`
- **Purpose:** Inverse of decode path: encodes SPKI parameters/public keys and ASN.1 private key structures.
- **Important symbols/config:**
  - `_gnutls_x509_write_pubkey_params()` and `_gnutls_x509_write_pubkey()` per algorithm.
  - RSA-PSS/OAEP param emission mirrors decode constraints (MGF1 hash alignment, trailerField=1, OAEP label encoding).
  - Private key encoders: RSA/DSA/ECC/GOST/ML-DSA (`_gnutls_asn1_encode_privkey` dispatch).
  - ECC branch handles classic EC vs EdDSA/modern ECDH raw key forms.
- **Dependencies:** `libtasn1`, MPI export helpers, curve/OID lookup, PK fixup for RSA.
- **Integration role:** Used in cert/key export and PKCS structures generation.
- **Risks:** Sensitive data handling correctness (zeroize paths), algorithm-specific optional fields (GOST digest/encryption param compatibility behavior), strict parameter-count checks.
- **Study notes:** Symmetry with `key_decode.c` is central; mismatches likely surface as interop bugs.

## `sources/security/gnutls/lib/x509/krb5.c`
- **Purpose:** Converts Kerberos principal names between string form and DER `KRB5PrincipalName`.
- **Important symbols/config:**
  - `name_to_principal()` parses `component/...@REALM`, distinguishes enterprise names (multiple `@`) and sets principal type.
  - `_gnutls_krb5_principal_to_der()` ASN.1 encodes realm/name-type/name-string list.
  - `_gnutls_krb5_der_to_principal()` decodes back; falls back to `#HEX...` when text conversion fails.
  - `MAX_COMPONENTS` hard limit (6).
- **Dependencies:** `libtasn1`, GnuTLS buffer/datum APIs.
- **Integration role:** Supports KRB5-related SAN/othername handling where principal DER conversion is needed.
- **Risks:** Parser limitations (component cap, simplistic `@` handling), limited name-type acceptance on decode.
- **Study notes:** Failure fallback to hex preserves data visibility even when semantic decode is impossible.

## `sources/security/gnutls/lib/x509/krb5.h`
- **Purpose:** Internal API for Kerberos principal DER/string conversion.
- **Important symbols:** `_gnutls_krb5_principal_to_der`, `_gnutls_krb5_der_to_principal`.
- **Dependencies/role:** Consumed by X.509 extension/name code that needs KRB5 principal transforms.
- **Risks:** Header is stable/simple; main risks are implementation-side semantics.
- **Study notes:** Minimal surface.

## `sources/security/gnutls/lib/x509/mpi.c`
- **Purpose:** ASN.1 integer helpers and high-level SPKI parameter extraction orchestration.
- **Important symbols/config:**
  - `_gnutls_x509_read_der_int/uint()` parse DER INTEGER wrappers.
  - `_gnutls_get_asn_mpis()` drives key-algo discovery, param decode, pubkey decode, post-check.
  - `_gnutls_x509_read_pkalgo_params()` parses signature/SPKI algorithm params (notably RSA-PSS/OAEP).
  - `_gnutls_x509_write_spki_params()` / `_gnutls_x509_write_sign_params()` serialize OID+parameters.
  - `_gnutls_x509_read_uint` and `_gnutls_x509_write_uint32` handle small ASN.1 INTEGER conversion.
- **Dependencies:** `libtasn1`, key decode/encode modules, OID mapping.
- **Integration role:** Central glue used by cert/CRQ code paths for public key import/export metadata.
- **Risks:** Subtle conditional in missing-parameter handling for PSS/OAEP; integer length/sign edge handling must stay strict.
- **Study notes:** This file is the crossroad between generic ASN.1 reads and per-algorithm key logic.

## `sources/security/gnutls/lib/x509/name_constraints.c`
- **Purpose:** Full implementation of X.509 Name Constraints parsing, storage, merge (RFC5280), and checking.
- **Important symbols/config:**
  - Data model: owning `nodes` + permitted/excluded list views (array list + sorted RB-tree list).
  - Rich comparator framework (`enum name_constraint_relation`) for DNS/email/IP inclusion-aware ordering.
  - Merge logic: excluded = union; permitted = intersection; may synthesize universal excludes when intersection for a constrained type becomes empty.
  - Validation: supports SAN DNS/email/IP plus limited others; IP CIDR mask checked via `_gnutls_mask_to_prefix`.
  - Runtime checks: `gnutls_x509_name_constraints_check[_crt]` with SAN/CN/email fallback rules and complexity guard `MAX_NC_CHECKS`.
- **Dependencies:** gnulib `gl_list`/`gl_sortedlist`, IP helpers, SAN parsing, certificate accessor APIs.
- **Integration role:** Critical certificate path validation component for CA-issued namespace restrictions.
- **Risks:** Comparator/intersection correctness is subtle; unsupported-type behavior is intentionally conservative; complexity bound can reject pathological inputs.
- **Study notes:** Key to reason about correctness: inclusion-aware sort relations (`INCLUDES`/`INCLUDED_BY`) and their use in one-pass union/intersection.

## `sources/security/gnutls/lib/x509/ocsp.c`
- **Purpose:** Core OCSP request/response lifecycle: init/import/export, field access, nonce/extensions, cert-ID building, response verification, and list import.
- **Important symbols/config:**
  - Object internals: `gnutls_ocsp_req_int`, `gnutls_ocsp_resp_int` with ASN.1 nodes and cached DER/basic response.
  - Import paths support DER and PEM (`gnutls_ocsp_resp_import2`), including response type dispatch (Basic OCSP OID).
  - Query/build APIs for CertID, nonce, extensions, single responses, responder IDs, attached certs.
  - Verification:
    - Direct (`gnutls_ocsp_resp_verify_direct`) against issuer/embedded signer cert.
    - Trustlist-based (`gnutls_ocsp_resp_verify`) with EKU check for OCSP signing.
  - Validity helper `_gnutls_ocsp_get_validity()` with `MAX_OCSP_VALIDITY_SECS` policy handling missing `nextUpdate`.
- **Dependencies:** `libtasn1`, trustlist/cert verification stack, hash/signature APIs, PEM helpers.
- **Integration role:** OCSP handling backend for revocation status checking and diagnostic/reporting APIs.
- **Risks:** Many ownership/error branches; responder-ID matching logic includes ASN.1 offset assumptions; verification status is returned via `verify` out-param even on success return code.
- **Study notes:** Callers must always inspect `verify` flags, not just function return value.

## `sources/security/gnutls/lib/x509/ocsp.h`
- **Purpose:** Internal OCSP helper declarations and policy constants.
- **Important symbols/config:** `MAX_OCSP_VALIDITY_SECS` (15 days), `_gnutls_ocsp_get_validity`, `_gnutls_ocsp_verify_status_to_str`, `MAX_OCSP_MSG_SIZE`.
- **Dependencies/role:** Shared by OCSP verification/consumer code needing validity-window and status-string helpers.
- **Risks:** Policy constant impacts freshness tolerance globally.
- **Study notes:** Small but policy-significant header.

## `sources/security/gnutls/lib/x509/ocsp_output.c`
- **Purpose:** Human-readable pretty-printers for OCSP request/response objects.
- **Important symbols/config:**
  - `gnutls_ocsp_req_print()` and `gnutls_ocsp_resp_print()` build structured text using internal buffer utilities.
  - Prints CertID fields, status, timestamps, nonce/extensions, signature algorithm, and optionally embedded cert details (full mode).
  - Uses `GNUTLS_OCSP_PRINT_FULL`; request path rejects other formats.
- **Dependencies:** OCSP accessor APIs from `ocsp.c`, algorithm name helpers, certificate print/export functions.
- **Integration role:** Diagnostic/CLI/UI output layer; no protocol decision logic.
- **Risks:** Mostly reporting-side; can expose parsing errors inline; potentially large output when embedded certs are present.
- **Study notes:** Useful map of which OCSP fields are considered user-facing and how unknown extensions are surfaced.


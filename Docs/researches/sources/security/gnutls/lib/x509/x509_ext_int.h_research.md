# Research: sources/security/gnutls/lib/x509/x509_ext_int.h

Source group: `group-026683-061ca5320129`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/lib/x509/x509_dn.c`

- **Purpose:** Implements DN parsing/serialization helpers for X.509 objects (cert subject/issuer, CSR subject, standalone `gnutls_x509_dn_t`), especially RFC4514 string-to-ASN.1 and ASN.1-to-string/data paths.
- **Important symbols/config:**
  - `crt_set_dn()` parses comma-separated DN into a reverse linked list so encoding order matches RFC4514 output expectations.
  - `read_attr_and_val()` tokenizes `name=value`, supports escaped separators, rejects unescaped `+` (multi-valued RDN unsupported).
  - `dn_attr_crt_set()` resolves attribute names/OIDs, validates known OIDs unless `raw`, decodes raw hex values (`#...`), unescapes text values.
  - Public setters: `gnutls_x509_crt_set_dn`, `gnutls_x509_crt_set_issuer_dn`, `gnutls_x509_crq_set_dn`, `gnutls_x509_dn_set_str`.
  - DN object lifecycle/import/export: `gnutls_x509_dn_init/import/deinit/export/export2`.
  - DN AVA readout: `gnutls_x509_dn_get_rdn_ava()` manually DER-walks value tag/length.
- **Dependencies:** libtasn1 (`asn1_create_element`, node lookup/read helpers), internal DN helpers (`_gnutls_x509_set_dn_oid`, `_gnutls_x509_get_dn`, `_gnutls_ldap_string_to_oid`), memory/datums, hex decode.
- **Integration role:** Core bridge between user-facing DN strings and internal ASN.1 name storage; used by certificate/CSR generation and DN inspection APIs.
- **Risks/edge cases:**
  - Parsing is strict; unsupported constructs (e.g., unescaped `+`) hard-fail with `GNUTLS_E_PARSING_ERROR`.
  - `raw` mode trusts caller DER/hex semantics; malformed input may fail late in lower layers.
  - Manual escape handling and DER slicing are correctness-sensitive.
- **Study notes:** Follow flow `read_attr_and_val -> add_new_elem -> dn_attr_crt_set -> *_set_dn_by_oid`; compare `get_str` vs `get_str2(flags)` for compatibility-mode behavior.

---

## `sources/security/gnutls/lib/x509/x509_ext.c`

- **Purpose:** Main X.509 extension codec layer (import/export + container APIs) for SAN, NameConstraints, SKI/AKI, KeyUsage, policy-related extensions, AIA, EKU, CRL Distribution Points, TLS Features, and CT SCTs.
- **Important symbols/config:**
  - Internal state types: `gnutls_subject_alt_names_st`, `gnutls_x509_aki_st`, `gnutls_x509_policies_st`, `gnutls_x509_crl_dist_points_st`, `gnutls_x509_aia_st`, `gnutls_x509_key_purposes_st`, `gnutls_x509_tlsfeatures_st`, `gnutls_x509_ct_scts_st`.
  - `MAX_ENTRIES` caps several extension collection sizes.
  - SAN processing: `_gnutls_alt_name_process()` applies IDNA/email mapping and URI ASCII checks.
  - Extensive ASN.1 schema-driven encode/decode via libtasn1 (`PKIX1.*` nodes).
  - CT SCT path: `_gnutls_parse_ct_sct`, `_gnutls_export_ct_v1_sct`, signature algorithm mapping table, strict length checks.
- **Dependencies:** libtasn1, internal general-name parsers/writers (`_gnutls_parse_general_name2`, `_gnutls_write_new_general_name`, `_gnutls_write_general_name`), name-constraints merge/extract helpers, string/time/DER helpers.
- **Integration role:** Shared extension primitive layer used by higher-level cert/CRL/CSR APIs (`x509_write.c` and read paths) to build standards-compliant DER extension payloads.
- **Risks/edge cases:**
  - Multiple dynamic arrays and ownership transfers; leaks/double-free risk if error paths drift.
  - Semantic caps (`MAX_ENTRIES`, notice text <= 200) can reject large-but-valid data sets.
  - Some routines normalize/transform (IDNA, ACE), affecting round-trip expectations.
  - CT parsing is intentionally strict; trailing/length mismatch returns failure and clears parsed SCTs.
- **Study notes:** Best read per extension pair (`import_*`/`export_*`) and container lifecycle (`init/set/get/deinit`) together; observe append/merge flag behavior (`GNUTLS_NAME_CONSTRAINTS_FLAG_APPEND`, `GNUTLS_EXT_FLAG_APPEND`).

---

## `sources/security/gnutls/lib/x509/x509_ext_int.h`

- **Purpose:** Internal header for extension-related shared structs and helper declaration.
- **Important symbols/config:**
  - `struct name_st` holds SAN entry (`type`, `san`, optional `othername_oid`).
  - `struct gnutls_subject_alt_names_st` is dynamic array wrapper for SANs.
  - `_gnutls_alt_name_process()` declaration centralizes SAN normalization policy.
- **Dependencies:** `gnutls_int.h` for core types/macros.
- **Integration role:** Contract between `x509_ext.c` and other internal modules needing SAN container semantics.
- **Risks/edge cases:** None complex here; main risk is ABI/layout coupling for internal-only structs across translation units.
- **Study notes:** Use with `x509_ext.c` to understand memory ownership of SAN members.

---

## `sources/security/gnutls/lib/x509/x509_int.h`

- **Purpose:** Broad internal X.509 subsystem header: constants, internal object layouts, and cross-module function prototypes.
- **Important symbols/config:**
  - Size/limit macros: `MAX_OID_SIZE`, `MAX_NAME_SIZE`, `MAX_KEY_ID_SIZE`, etc.
  - OID constants for hashes and common DN attrs.
  - Internal object structs: `gnutls_x509_crt_int`, `gnutls_x509_crl_int`, `gnutls_x509_dn_st`, `gnutls_x509_privkey_int`, PKCS7/PKCS12 internals.
  - Core helper APIs for DN parsing/writing, extension get/set, ASN.1 int/key/SPKI handling, name constraints, verification plumbing.
  - `MODIFIED(crt)` macro marks cert cache invalidation path.
- **Dependencies:** public GnuTLS headers, libtasn1, many internal modules (`dn.c`, `extensions.c`, `mpi.c`, signing/verification, pkcs12).
- **Integration role:** Central internal interface tying read/write/sign/verify/extensions across X.509 codebase.
- **Risks/edge cases:**
  - High coupling: signature or struct field changes can ripple across many files.
  - Macro-based limits may silently constrain behavior if not validated at API edges.
- **Study notes:** Treat as architectural map; use to locate where each public API in write/read files ultimately dispatches.

---

## `sources/security/gnutls/lib/x509/x509_write.c`

- **Purpose:** Certificate construction/mutation API implementation (DN fields, key/SPKI binding, validity/serial, extension setters, CRQ-copy, signing).
- **Important symbols/config:**
  - DN and issuer setters: `gnutls_x509_crt_set_dn_by_oid`, `...set_issuer_dn_by_oid`, `...set_proxy_dn`.
  - Extension setters call extension encoders in `x509_ext.c` then `_gnutls_x509_crt_set_extension` (basic constraints, key usage, SAN/IAN, proxy, PKUP, SKI, AKI, EKU, AIA, policies, CRL DP).
  - SAN otherName support with optional local encoding flags (`GNUTLS_FSAN_ENCODE_OCTET_STRING`, `...UTF8_STRING`) via `_gnutls_encode_othername_data`.
  - Signing path: `gnutls_x509_crt_sign2` / `gnutls_x509_crt_privkey_sign`; performs optional-field cleanup (`disable_optional_stuff`) and sanity check before PKIX sign.
  - SPKI control: `gnutls_x509_crt_set_spki` validates key/SPKI compatibility, handles RSA-PSS salt/hash policy.
- **Dependencies:** Internal extension codecs, ASN.1 write/copy operations, cert sanity/signature helpers, key parameter/SPKI utilities.
- **Integration role:** High-level mutator layer consumed by applications generating certs; orchestrates lower-level ASN.1 and extension machinery.
- **Risks/edge cases:**
  - Some setters reject duplicates (e.g., SKI/AKI existing extension leads to invalid request behavior path).
  - Append-vs-set semantics depend on caller flags and prior extension decode success.
  - Correctness depends on `MODIFIED` state/cached fields and final sign sequence ordering.
- **Study notes:** For generation workflows, trace typical sequence: set version/key/DN/serial/times/extensions -> `gnutls_x509_crt_privkey_sign`; inspect duplicate-extension guards and criticality propagation per setter.


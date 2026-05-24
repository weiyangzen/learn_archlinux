# Research: sources/security/gnutls/lib/x509/hostname-verify.c

Source group: `group-026678-e5d584b293d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/lib/x509/Makefile.am`
- **Purpose**: Build definition for the internal `libgnutls_x509.la` convenience library (X.509/PKCS/CRL/CSR stack).
- **Important symbols/config**:
  - `AM_CPPFLAGS` pulls headers from `gl`, local `includes`, and parent `x509` dirs.
  - `ENABLE_MINITASN1` conditionally adds `../minitasn1`.
  - `ENABLE_OCSP` conditionally compiles `ocsp.c`/`ocsp_output.c`.
  - `supported_exts.h` is generated from `supported_exts.gperf` (with a `sed` rewrite to `static const` table pointer type).
- **Dependencies**: Automake/libtool tooling, `gperf`, GNU sed, libtasn1-facing source files.
- **Integration role**: Central manifest wiring almost all X.509 logic units into one internal archive consumed by higher-level GnuTLS build targets.
- **Risks**: Generated header workflow (`gperf` + sed transform) is fragile if format changes; feature flags alter compilation surface and can hide bit-rot in optional code paths.
- **Study notes**: Start here to map source ownership and conditional compilation boundaries before deep code tracing.

---

### FILE: `sources/security/gnutls/lib/x509/attributes.c`
- **Purpose**: Parse/set PKIX/PKCS#10 Attribute sequences (`type` + `values`) in ASN.1 trees.
- **Important symbols**:
  - `_x509_parse_attribute()`: scans attribute list by OID and returns selected value (`raw` DER or printable conversion via `_gnutls_x509_dn_to_string`).
  - `_x509_set_attribute()`: find-and-overwrite existing attribute by OID or append new one.
  - Internal helpers: `overwrite_attribute()`, `add_attribute()`.
- **Dependencies**: libtasn1 read/write APIs, `_gnutls_x509_read_value`, `_gnutls_x509_write_value`, DN conversion helpers, internal error mapping.
- **Integration role**: Used by CSR code (`crq.c`) for challengePassword and extensionRequest attribute handling.
- **Risks**:
  - Manual string path construction (`.?N`, `.?LAST`) is error-prone.
  - Iterative `do/while` traversal can be hard to reason about on malformed ASN.1.
  - `raw==0` path only supports printable conversions for known OIDs.
- **Study notes**: Track 0-based public `indx` vs internal `+1` ASN.1 indexing carefully.

---

### FILE: `sources/security/gnutls/lib/x509/attributes.h`
- **Purpose**: Internal interface for attribute parsing/setting.
- **Important symbols**: `_x509_parse_attribute()`, `_x509_set_attribute()`.
- **Dependencies**: `asn1_node`, `gnutls_datum_t` types from surrounding headers.
- **Integration role**: Small bridge header primarily consumed by CSR logic and extension glue.
- **Risks**: Internal API only; misuse of `raw`/index semantics can cause subtle decoding behavior differences.
- **Study notes**: Treat as private API; behavior details live in `attributes.c`.

---

### FILE: `sources/security/gnutls/lib/x509/common.c`
- **Purpose**: Core X.509 utility layer: OID↔name mapping, string encode/decode, DER/PEM export, ASN.1 read/write helpers, key/signature extraction, chain sorting helpers.
- **Important symbols/config**:
  - OID table `_oid2str` + lookup helpers (`_gnutls_oid_get_entry`, `_gnutls_ldap_string_to_oid`, `gnutls_x509_dn_oid_name`, etc.).
  - String/DER helpers: `_gnutls_x509_decode_string`, `_gnutls_x509_encode_string`, `_gnutls_x509_dn_to_string`, `str_escape()`.
  - Generic serialization: `_gnutls_x509_export_int_named*`, `_gnutls_x509_der_encode*`.
  - Parsing helpers: `_gnutls_x509_read_value`, `_gnutls_x509_read_string`.
  - PKI/signature helpers: `_gnutls_x509_get_pk_algorithm`, `_gnutls_x509_get_signature_algorithm`, `_gnutls_x509_get_signature`.
  - Chain utilities: `_gnutls_sort_clist`, `_gnutls_check_if_sorted`.
- **Dependencies**: Heavy use of libtasn1; many internal crypto, OID, base64, MPI, pubkey, logging utilities.
- **Integration role**: Foundational shared code for CRL/CRT/CRQ parsing, writing, export, and verification paths.
- **Risks**:
  - Large surface area; subtle memory ownership and null-termination assumptions.
  - O(n²) chain sorting with explicit DoS cap (`DEFAULT_MAX_VERIFY_DEPTH`).
  - Fallback-to-hex on unknown/failed OID decode can hide data-type issues unless caller validates.
- **Study notes**: This file defines many “semantic primitives” reused everywhere; understanding it accelerates all other x509 source reading.

---

### FILE: `sources/security/gnutls/lib/x509/common.h`
- **Purpose**: Shared internal X.509 declarations/constants and OID macro catalog.
- **Important symbols/config**:
  - Limits: `MAX_STRING_LEN`, `MAX_ITER_COUNT` (fuzzing vs production).
  - PEM labels (`PEM_CRL`, `PEM_X509_CERT`, etc.).
  - Extensive PK/signature/extension OID macros (RSA, DSA, GOST, EdDSA, ML-DSA, etc.).
  - `struct oid_to_string` and the core helper prototypes from `common.c`.
  - Inline `_asn1_strict_der_decode()` wrapper controlling strict DER decode flags.
- **Dependencies**: Internal algorithm abstractions, x509 internals, fips settings, libtasn1 decode flags.
- **Integration role**: Central contract header for almost all x509 submodules.
- **Risks**: Macro-level constants are globally impactful; wrong OID or decode flag assumptions propagate widely.
- **Study notes**: Use this as the index of available low-level helpers and canonical OID strings.

---

### FILE: `sources/security/gnutls/lib/x509/crl.c`
- **Purpose**: CRL object lifecycle, import/export, field accessors, extension readers, revoked-entry iteration, list import.
- **Important symbols**:
  - Init/import/deinit/export: `gnutls_x509_crl_init`, `gnutls_x509_crl_import`, `gnutls_x509_crl_export*`.
  - DN/signature/version/time accessors.
  - Revoked cert access: `gnutls_x509_crl_get_crt_serial`, iterator API (`gnutls_x509_crl_iter_*`).
  - AuthorityKeyIdentifier and CRL Number readers.
  - Bulk import: `gnutls_x509_crl_list_import`, `...import2`.
- **Dependencies**: libtasn1, PEM decode helpers, common ASN.1 utilities, extension helpers in `extensions.c`.
- **Integration role**: Read-path API layer for CRLs; used by verification and CRL-management callers.
- **Risks**:
  - PEM list scanning uses `memmem` separator walking; malformed bundles can produce edge cases.
  - Iterator/cache state must be handled correctly by caller (`deinit`/reset behavior).
  - Commented limitation: freshly signed CRLs may need export+reimport for full functionality.
- **Study notes**: Distinguish single-CRL import from list import semantics and buffer-sizing behaviors.

---

### FILE: `sources/security/gnutls/lib/x509/crl_write.c`
- **Purpose**: CRL construction and signing (write-path APIs).
- **Important symbols**:
  - Setters: version, this/next update, revoked serial/certificate.
  - Extension setters: authority key ID, CRL number.
  - Signing: `gnutls_x509_crl_sign`, `...sign2`, `...privkey_sign`.
  - `disable_optional_stuff()` prunes absent optional ASN.1 fields before signing.
- **Dependencies**: common time/set helpers, extension generators/setters, pkix signing helper, key abstraction conversion (`x509_privkey` -> `privkey`).
- **Integration role**: Generation path counterpart to `crl.c` read APIs.
- **Risks**:
  - Must be called in proper sequence (populate fields/extensions before sign).
  - Automatic digest selection can vary with key/security settings if `dig==0`.
  - Optional field suppression can affect interoperability if caller expected explicit empty fields.
- **Study notes**: For deterministic outputs, explicitly set version/time/extension fields and digest before signing.

---

### FILE: `sources/security/gnutls/lib/x509/crq.c`
- **Purpose**: PKCS#10 CSR lifecycle, subject/attribute/extension manipulation, key/SPKI management, sign/verify.
- **Important symbols**:
  - Init/import/export/sign/verify core CSR APIs.
  - DN read/write and attribute APIs (challengePassword, generic attribute by OID).
  - Extension APIs via attribute `1.2.840.113549.1.9.14` (extensionRequest).
  - SAN/basicConstraints/keyUsage/EKU/TLS features setters/getters.
  - Key/SPKI APIs: `set_key`, `set_key_rsa_raw`, `get_pk_algorithm`, `set_spki`.
- **Dependencies**: `attributes.c`, `extensions.c`, libtasn1, x509 extension import/export helpers, key/signature machinery.
- **Integration role**: Main CSR API surface used by applications and tooling to create and inspect requests.
- **Risks**:
  - Extension handling requires decode/modify/re-encode of extensionRequest attribute; easy place for DER mismatch bugs.
  - Multiple APIs have strict buffer size contracts and return `GNUTLS_E_SHORT_MEMORY_BUFFER`.
  - Signing path relies on coherent SPKI/sign params; mismatched key/spki inputs are rejected.
- **Study notes**: Treat extensionRequest attribute as a container abstraction; most extension APIs are wrappers over this mechanism.

---

### FILE: `sources/security/gnutls/lib/x509/dn.c`
- **Purpose**: Distinguished Name (RDNSequence) parse/format/query/write utilities.
- **Important symbols**:
  - Parsing/formatting: `_gnutls_x509_get_dn`, `_gnutls_x509_parse_dn`.
  - OID-specific extraction: `_gnutls_x509_parse_dn_oid`, `_gnutls_x509_get_dn_oid`.
  - Encoding/write: `_gnutls_x509_set_dn_oid`, `_gnutls_x509_encode_and_write_attribute` interplay.
  - Public helpers for DER RDN blobs: `gnutls_x509_rdn_get*`, `gnutls_x509_rdn_get_by_oid`.
  - DN compare: `_gnutls_x509_compare_raw_dn`.
- **Dependencies**: libtasn1, common OID/string decode helpers, buffer utility layer.
- **Integration role**: Shared DN logic used by cert/CRL/CSR subject/issuer APIs and identity checks.
- **Risks**:
  - Complex ASN.1 path traversal with nested RDN/multi-valued set semantics.
  - RFC4514 compatibility mode differences can change output ordering/format.
  - DN comparison intentionally simplified vs full RFC stringprep rules.
- **Study notes**: Understand `GNUTLS_X509_DN_FLAG_COMPAT` impact before comparing string outputs across versions.

---

### FILE: `sources/security/gnutls/lib/x509/email-verify.c`
- **Purpose**: Certificate identity matching for email addresses.
- **Important symbols**: `gnutls_x509_crt_check_email()`.
- **Dependencies**: IDNA email mapping helper, SAN/DN getters, hostname comparison engine.
- **Integration role**: Specialized verifier for RFC822 identities (SAN first, constrained DN fallback).
- **Risks**:
  - Fallback logic is deliberately strict: DN email only if no RFC822 SAN and exactly one DN EMAIL.
  - Embedded NUL and non-ASCII SAN/DN values are rejected.
  - Oversized SAN disables DN fallback for safety.
- **Study notes**: Behavior is security-biased toward SAN precedence and defensive parsing.

---

### FILE: `sources/security/gnutls/lib/x509/extensions.c`
- **Purpose**: Generic X.509 extension retrieval, enumeration, insertion/overwrite, and selected extension encoding helpers.
- **Important symbols**:
  - Core generic routines: `_gnutls_get_extension`, `_gnutls_set_extension`, `get_extension_oid`.
  - Object-specific wrappers: cert/crl/crq get/set extension helpers.
  - Numeric extension codecs: `_gnutls_x509_ext_extract_number`, `_gnutls_x509_ext_gen_number`.
  - SAN/otherName generation: `_gnutls_x509_ext_gen_subject_alt_name`, `_gnutls_write_new_*`.
  - AKI extension generation: `_gnutls_x509_ext_gen_auth_key_id`.
- **Dependencies**: libtasn1, x509 read/write helpers, subject-alt-names abstraction API, CRQ attribute plumbing.
- **Integration role**: Shared extension backend used by CRT/CRL/CRQ modules.
- **Risks**:
  - Repeated scan/update logic depends on exact ASN.1 structure naming.
  - CRQ extension set path is indirect (attribute wrapper), increasing complexity.
  - Critical flag parsing uses textual TRUE/FALSE values from ASN.1 nodes.
- **Study notes**: This is the “extension engine”; higher-level APIs mostly wrap these functions.

---

### FILE: `sources/security/gnutls/lib/x509/hostname-verify.c`
- **Purpose**: Certificate name checks for DNS hostnames and textual IP inputs.
- **Important symbols**:
  - `gnutls_x509_crt_check_hostname()` wrapper.
  - `gnutls_x509_crt_check_hostname2()` with verification flags.
  - `gnutls_x509_crt_check_ip()` and internal `check_ip()`.
  - `PRECLUDES_CN_FALLBACK` macro controlling when SAN types suppress CN fallback.
- **Dependencies**: SAN and DN readers, IDNA mapping, hostname comparator, key-purpose checker, inet parsers.
- **Integration role**: Primary hostname/IP identity matcher used in TLS certificate verification flows.
- **Risks**:
  - Security-sensitive fallback rules (SAN vs CN, purpose checks) must remain strict.
  - Wildcard behavior depends on flags and comparator semantics.
  - Oversized SAN entries disable CN fallback to avoid unsafe acceptance.
- **Study notes**: Read alongside RFC6125 behavior; implementation intentionally rejects several legacy permissive patterns.

---

### FILE: `sources/security/gnutls/lib/x509/ip-in-cidr.h`
- **Purpose**: Inline helper to test whether an IP lies inside a CIDR range.
- **Important symbols**: `ip_in_cidr(const gnutls_datum_t *ip, const gnutls_datum_t *cidr)`.
- **Dependencies**: `gnutls_datum_t`, internal IP/CIDR-to-string log helpers.
- **Integration role**: Utility for name-constraints or address constraint checks in verification code.
- **Risks**:
  - Assumes IP version/length consistency between `ip` and `cidr` (explicitly “not checked”).
  - Bytewise mask logic depends on `cidr` layout convention (`prefix bytes || mask bytes`).
- **Study notes**: Caller must validate input lengths/types before calling; this function intentionally stays minimal.


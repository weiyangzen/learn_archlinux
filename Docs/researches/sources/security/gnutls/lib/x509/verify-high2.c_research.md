# Research: sources/security/gnutls/lib/x509/verify-high2.c

Source group: `group-026682-298082f91402`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/lib/x509/verify-high.c`
**Purpose**
- Implements high-level X.509 trust-list lifecycle, trust material ingestion/removal, issuer lookup, and end-to-end chain verification entry points (`gnutls_x509_trust_list_verify_crt2` and related wrappers).

**Important symbols / configuration**
- Core structs: `node_st` (bucketed trusted CAs / named certs / CRLs), `gnutls_x509_trust_list_iter`, `named_cert_st`.
- Hash-bucket model keyed by issuer/subject DN via `hash_pjw_bare(...) % list->size`.
- Major APIs:  
  - Init/deinit: `gnutls_x509_trust_list_init/deinit`  
  - Trust updates: `*_add_cas`, `*_remove_cas`, `*_add_crls`, `*_add_named_crt`  
  - Lookup: `*_get_issuer*`  
  - Verify: `gnutls_x509_trust_list_verify_crt2`, `verify_named_crt`.
- Flag-sensitive behavior:
  - Dedup semantics (`GNUTLS_TL_NO_DUPLICATES`, `GNUTLS_TL_NO_DUPLICATE_KEY`)
  - TLS client-auth RDN sequence building (`GNUTLS_TL_USE_IN_TLS`)
  - CRL pre-verification/fail-fast (`GNUTLS_TL_VERIFY_CRL`, `GNUTLS_TL_FAIL_ON_INVALID_CRL`)
  - Identity checks via typed vdata (`GNUTLS_DT_DNS_HOSTNAME`, IP, email, purpose OID).

**Dependencies**
- Internal verify engine: `_gnutls_verify_crt_status` (from `verify.c`).
- Certificate object ops (`gnutls_x509_crt_*`) and CRL ops (`gnutls_x509_crl_*`).
- Optional PKCS#11 path (`ENABLE_PKCS11`) for issuer retrieval and trust-module verification.
- Uses `gl_list` linked-hash list to deduplicate certificates during chain preprocessing.

**Integration role**
- Main trust-list orchestration layer between caller-facing trust APIs and lower-level signature/path validation.
- Normalizes chains: sorts segments, removes duplicates, optionally fetches missing issuers via callback, shortens at trust anchor, then applies policy/name/revocation checks.

**Risks / edge cases**
- Ownership is subtle: some add paths assume caller-owned objects, some duplicate/deinit behavior depends on flags and `deinit(all)`.
- Bucketed DN hashing may create heavy collision buckets; logic remains correct but cost grows.
- Issuer callback path inserts external certs into working chain; malformed callback responses can alter verification behavior.
- PKCS#11 non-copy issuer mode is explicitly not thread-safe without `GNUTLS_TL_GET_COPY`.
- Blocklist check (`distrusted`) is exact-cert based, not generalized by DN/key alone.

**Study notes**
- Read in order: `verify_crt2` flow, then helpers `shorten_clist`, `retrieve_issuers`, blocklist + CRL passes.
- Track where verification “status bits” are set vs where negative return codes are used (verification failures generally set `voutput`, not `ret<0`).

---

## FILE: `sources/security/gnutls/lib/x509/verify-high.h`
**Purpose**
- Declares trust-list internal state struct and minimal internal helper prototype.

**Important symbols / configuration**
- `struct gnutls_x509_trust_list_st` fields:
  - hash table (`size`, `node`)
  - `x509_rdn_sequence` (TLS cert-request CA names)
  - `distrusted` blocklist
  - `keep_certs` retention list (lifetime management for compatibility paths)
  - `pkcs11_token` trust-module URL
  - `issuer_callback` + `usr_ptr`.

**Dependencies**
- Requires `node_st` definition from C unit and internal x509 types.

**Integration role**
- Shared internal contract for `verify-high.c`, `verify-high2.c`, and verifier backend in `verify.c`.

**Risks / study notes**
- Centralizes memory-ownership semantics; understanding this struct is key to avoiding leaks/double frees when touching trust-list APIs.

---

## FILE: `sources/security/gnutls/lib/x509/verify-high2.c`
**Purpose**
- Convenience ingestion/removal layer for trust lists from memory blobs, files, directories, and PKCS#11 URLs.

**Important symbols / configuration**
- Public helpers:  
  - `gnutls_x509_trust_list_add_trust_mem/file/dir`  
  - `gnutls_x509_trust_list_remove_trust_mem/file`.
- Directory loader `load_dir_certs` supports POSIX + Windows code paths.
- PKCS#11-specific handling:
  - token URL (`pkcs11:` trust module) vs object URL (import concrete objects)
  - single trust-token URL constraint (`list->pkcs11_token` cannot be stacked).

**Dependencies**
- Parsing/import: `gnutls_x509_crt_list_import2`, `gnutls_x509_crl_list_import2`.
- File I/O via `read_file`.
- PKCS#11 object enumeration/import APIs under `ENABLE_PKCS11`.

**Integration role**
- Adapter layer that feeds `verify-high.c` primitives (`add_cas`, `add_crls`, `remove_cas`) with proper ownership/dedup defaults.

**Risks / edge cases**
- Uses `GNUTLS_TL_NO_DUPLICATES` in convenience paths to ensure deinit safety; changing this can cause ownership bugs.
- Directory scanning silently skips non-regular entries and ignores individual load failures by continuing.
- Mixed file + PKCS#11 token trust sources have distinct semantics; only one trusted token URL is retained.

**Study notes**
- Best read as input plumbing; core trust decisions remain in `verify-high.c`/`verify.c`.

---

## FILE: `sources/security/gnutls/lib/x509/verify.c`
**Purpose**
- Implements core certificate/CRL verification engine: issuer matching, chain validation, policy/security-profile checks, signature verification, constraints, and status bit production.

**Important symbols / configuration**
- Core internal entry: `_gnutls_verify_crt_status(...)`.
- Per-cert check routine: `verify_crt(...)`.
- Issuer logic: `is_issuer`, `find_issuer`, `_gnutls_is_same_dn`.
- CA validation: `check_if_ca` (basicConstraints, pathLen, v1 CA compatibility flags).
- Security policy gates:
  - `is_level_acceptable` with profile flags (`GNUTLS_PROFILE_*`)
  - signature exceptions via `_gnutls_is_broken_sig_allowed`.
- Constraints/extensions:
  - unknown critical extension rejection
  - name constraints + TLS features propagation/checks.
- PKCS#11 variant verifier: `_gnutls_pkcs11_verify_crt_status` (purpose-aware trust module semantics).

**Dependencies**
- Uses trust-list struct from `verify-high.h`.
- Relies on lower-level ASN.1/x509 parsing and `pubkey_verify_data`.
- Profiles (`profiles.h`), supported ext registry (`supported_exts.h`), PKCS#11 internals.

**Integration role**
- Cryptographic/policy verification backend invoked by higher-level trust-list APIs and legacy `gnutls_x509_crt_verify*` wrappers.

**Risks / edge cases**
- Status-bit accumulation is complex; multiple paths may overwrite/restore outputs (`saved_output` logic upstream in `verify-high.c`).
- Special handling of self-signed tails and “same key/name” anchor substitution can be surprising if auditing path-building.
- Legacy/compatibility flags materially weaken checks (MD2/MD5/SHA1 allowances, v1 CA allowances, disable checks flags).

**Study notes**
- Follow dataflow: `verify-high.c` builds candidate chain, `verify.c` evaluates each hop.
- Distinguish fatal API errors from verification-status failures (returned as bitmask).

---

## FILE: `sources/security/gnutls/lib/x509/virt-san.c`
**Purpose**
- Maps SAN `otherName` OIDs to “virtual” SAN types and encodes/decodes corresponding payloads.

**Important symbols / configuration**
- Mapping functions:
  - `san_othername_to_virtual`
  - `virtual_to_othername_oid`
  - public converter `gnutls_x509_othername_to_virtual`.
- Assignment helper: `_gnutls_alt_name_assign_virt_type` handles both normal SANs and virtual `otherName` SANs.
- Supported virtual types include XMPP, Kerberos principal, MS user principal, SRV.

**Dependencies**
- X.509 extension helpers, KRB5 conversion helpers, IDNA mapping, ASN.1 string encoding/decoding.

**Integration role**
- Used by certificate SAN parsing/building (notably in `x509.c` alt-name retrieval path) to present known `otherName` entries in friendly typed form.

**Risks / edge cases**
- Unknown OIDs intentionally return `GNUTLS_SAN_OTHERNAME` / unknown SAN behavior.
- Encoding is type-specific (UTF8/IA5/DER principal); mismatched expectations can break interop.

**Study notes**
- Useful when diagnosing SAN behavior differences between raw otherName DER and high-level typed APIs.

---

## FILE: `sources/security/gnutls/lib/x509/virt-san.h`
**Purpose**
- Internal header exposing `_gnutls_alt_name_assign_virt_type`.

**Important symbols / integration**
- Bridges SAN construction code (`name_st` from `x509_ext_int.h`) with virtual-SAN conversion logic in `virt-san.c`.

**Risks / study notes**
- Minimal surface; mostly a glue declaration.

---

## FILE: `sources/security/gnutls/lib/x509/x509.c`
**Purpose**
- Large core implementation of X.509 certificate object lifecycle, import/export, parsing accessors, extension handling, SAN APIs, key-id/fingerprint extraction, URL-based import, and some verification helpers (revocation and data signature verify).

**Important symbols / configuration**
- Lifecycle and identity:
  - `gnutls_x509_crt_init/deinit/import/export/export2`
  - `gnutls_x509_crt_equals/equals2`, `_gnutls_x509_crt_cpy`.
- Import sanity pipeline:
  - strict DER decode, signatureAlgorithm consistency check (`compare_sig_algorithm`)
  - cache raw DN/SPKI fields + SAN/IAN pre-parse (`cache_alt_names`)
  - structural sanity (`_gnutls_check_cert_sanity`) incl duplicate extensions; stricter checks under `STRICT_X509`.
- Rich getters: DN/issuer, extensions, key usage/basic constraints, SKID/AKID, SAN/IAN variants, AIA, fingerprints, key IDs, public-key raw exports.
- URL integrations:
  - `gnutls_x509_crt_import_url`
  - `gnutls_x509_crt_list_import_url` chain retrieval via issuer chasing.
- Verification-adjacent helpers:
  - `_gnutls_x509_crt_check_revocation`
  - `gnutls_x509_crt_verify_data2/3`.

**Dependencies**
- Heavy ASN.1 (`libtasn1`) usage and internal x509 helpers.
- Uses `virt-san` logic indirectly via SAN getters (`get_alt_name` -> `gnutls_x509_othername_to_virtual`).
- URL backends: system URL, PKCS#11, custom URL handlers.
- Hash/list utility modules for duplicate extension checks.

**Integration role**
- Foundational certificate abstraction used by trust-list and verifier modules (`verify-high*`, `verify.c`), plus external API surface for applications.

**Risks / edge cases**
- `modified`/cached DER state influences equality/export behavior; re-encoding paths are slower and can fail.
- SAN/extension parsing is layered; unknown/unsupported extensions may pass unless strict mode or verifier critical-ext checks trigger.
- URL import chain building caps at `DEFAULT_MAX_VERIFY_DEPTH`.
- Some APIs expose nuanced ownership (returned datums must be freed, some pointers alias internal buffers).

**Study notes**
- For verification research, focus on:
  - raw field caching (`raw_dn`, `raw_issuer_dn`, `raw_spki`) because trust-list hashing/matching depends on these.
  - SAN retrieval path (`get_alt_name`) to understand virtual otherName decoding behavior.
  - revocation helper `_gnutls_x509_crt_check_revocation` used by higher-level trust verification.


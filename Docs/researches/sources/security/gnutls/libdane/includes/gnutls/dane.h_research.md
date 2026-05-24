# Research: sources/security/gnutls/libdane/includes/gnutls/dane.h

Source group: `group-026686-06331639a9d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/libdane/includes/gnutls/dane.h`

**Purpose**
- Public C API header for `libdane` integration with GnuTLS.
- Defines types, flags, status bits, error codes, and function prototypes for:
  - DANE/TLSA state management
  - TLSA query ingestion (DNS-based and raw)
  - Certificate-chain verification against TLSA records
  - Status/error reporting

**Important symbols / configuration**
- Opaque handles: `dane_state_t`, `dane_query_t`.
- TLSA semantics enums:
  - `dane_cert_usage_t` (`CA`, `EE`, `LOCAL_CA`, `LOCAL_EE`)
  - `dane_cert_type_t` (`X509`, `PK`)
  - `dane_match_type_t` (`EXACT`, `SHA2_256`, `SHA2_512`)
- Query trust status: `dane_query_status_t` (`DNSSEC_VERIFIED`, `BOGUS`, `NO_DNSSEC`, etc.).
- State flags (`dane_state_flags_t`):
  - `DANE_F_IGNORE_LOCAL_RESOLVER`
  - `DANE_F_INSECURE`
  - `DANE_F_IGNORE_DNSSEC`
- Verify behavior flags (`dane_verify_flags_t`):
  - `DANE_VFLAG_FAIL_IF_NOT_CHECKED`
  - `DANE_VFLAG_ONLY_CHECK_EE_USAGE`
  - `DANE_VFLAG_ONLY_CHECK_CA_USAGE`
- Verify result bitmask (`dane_verify_status_t`):
  - `DANE_VERIFY_CA_CONSTRAINTS_VIOLATED`
  - `DANE_VERIFY_CERT_DIFFERS`
  - `DANE_VERIFY_UNKNOWN_DANE_INFO`
- Compatibility aliases:
  - `DANE_VERIFY_CA_CONSTRAINS_VIOLATED` (spelling-legacy alias)
  - `DANE_VERIFY_NO_DANE_INFO`
- Error namespace: `DANE_E_*` negative integer codes.

**Dependencies**
- Direct include: `<gnutls/gnutls.h>` for `gnutls_datum_t`, `gnutls_session_t`, `gnutls_certificate_type_t`.
- DNSSEC/DNS resolver mechanics are abstracted behind API calls; caller only sees flags/status.

**Integration role**
- Entry points:
  - Initialize/deinitialize verifier context: `dane_state_init`, `dane_state_deinit`.
  - Obtain query: `dane_query_tlsa` or `dane_raw_tlsa`.
  - Inspect query records: `dane_query_entries`, `dane_query_data`, `dane_query_status`.
  - Verify certs/session: `dane_verify_crt_raw`, `dane_verify_crt`, `dane_verify_session_crt`.
- Supports both online DNS resolution and externally supplied TLSA blobs (useful for custom DNS pipelines).

**Risks / gotchas**
- Security weakening flags (`DANE_F_INSECURE`, `DANE_F_IGNORE_DNSSEC`) can silently reduce trust guarantees.
- Multiple outputs are bitmasks (`verify` and status enums); callers must test bits, not equality.
- Memory ownership for returned raw TLSA buffers (`dane_query_to_raw_tlsa`) must be handled per implementation contract (not documented in this header).
- `DANE_E_NO_DANE_DATA` vs `DANE_VERIFY_UNKNOWN_DANE_INFO` represent different layers (API error vs verification status), easy to conflate.

**Study notes**
- Map each API to RFC 6698 usage/matching semantics when reviewing implementation.
- Verify lifecycle/ownership details in corresponding `.c` files and docs for query/raw conversion outputs.
- Audit callers for insecure flag usage and for correct bitmask handling of verification outcomes.


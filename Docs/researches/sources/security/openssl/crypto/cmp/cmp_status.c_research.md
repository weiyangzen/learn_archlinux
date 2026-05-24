# Research: sources/security/openssl/crypto/cmp/cmp_status.c

Source group: `group-026844-b492cae6386c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/cmp/cmp_server.c`

- **Purpose:** Implements the generic CMP server transaction engine: initializes server context, dispatches inbound PKIBody types, enforces transaction/protection rules, and builds protocol responses (`ip/cp/kup/rp/genp/pkiconf/error/pollRep`).
- **Important symbols/config:**
  - `struct ossl_cmp_srv_ctx_st`: server state (`ctx`, `custom_ctx`, `certReqId`, `polling`) plus application callbacks.
  - Policy toggles: `sendUnprotectedErrors`, `acceptUnprotected`, `acceptRAVerified`, `grantImplicitConfirm`.
  - Entry points: `OSSL_CMP_SRV_process_request()` (main state machine), `OSSL_CMP_CTX_server_perform()` (client transfer callback shim).
  - Callback wiring: `OSSL_CMP_SRV_CTX_init()` and `OSSL_CMP_SRV_CTX_init_trans()`.
- **Core flow:** Validates sender type, handles transaction reset/continuation, checks protection via `ossl_cmp_msg_check_update()`, routes to body-specific handlers, falls back to CMP error on failure, and decides whether transaction remains open (including polling and implicit-confirm behavior).
- **Dependencies:** Heavy use of internal CMP helpers from `cmp_local.h` (`ossl_cmp_*_new`, header/status utilities, logging, error stack), CRMF/PKI structures, and OpenSSL ASN.1/X509 primitives.
- **Integration role:** Bridge between application-specific CA/RA logic (callbacks) and protocol-compliant message processing; central place where trust/protection policy and transaction lifecycle are enforced.
- **Risks/edge cases:**
  - Single-request assumptions (`sk_*_num(...) == 1`) reject batched requests.
  - `polling` state is strict; non-`POLLREQ` mid-poll requests are rejected.
  - Behavior depends strongly on callback correctness (e.g., `process_cert_request`, `process_pollReq`, `clean_transaction`).
  - Optional acceptance of unprotected/invalidly protected requests can weaken security if misconfigured.
  - Error response protection policy (`sendUnprotectedErrors`) may leak details if enabled in sensitive environments.
- **Study notes:** Trace how `certReqId`, nonces, and `transactionID` evolve across first request, waiting/error, poll cycle, and termination; this file is the best map of CMP server-side transaction semantics in OpenSSL.

---

## `sources/security/openssl/crypto/cmp/cmp_status.c`

- **Purpose:** PKIStatusInfo utilities: parse status/failure bits, convert enums to readable text, format status summaries, and construct `OSSL_CMP_PKISI` objects.
- **Important symbols/config:**
  - Status extraction: `ossl_cmp_pkisi_get_status()`, `ossl_cmp_pkisi_get_pkifailureinfo()`.
  - String mapping: `ossl_cmp_PKIStatus_to_string()`, internal `CMP_PKIFAILUREINFO_to_string()`.
  - Formatting: `OSSL_CMP_snprint_PKIStatusInfo()`, `OSSL_CMP_CTX_snprint_PKIStatus()`, shared `snprint_PKIStatusInfo_parts()`.
  - Builder: `OSSL_CMP_STATUSINFO_new(status, fail_info, text)`.
- **Dependencies:** ASN.1 integer/bitstring/UTF8 string APIs, CMP error codes/macros, stack helpers (`sk_ASN1_UTF8STRING_*`).
- **Integration role:** Shared status representation layer used by request processors and error/reporting code to produce standards-aligned status fields and logs.
- **Risks/edge cases:**
  - Unknown status values raise parse errors and return `NULL`.
  - Failure-bit handling uses bitmask iteration up to `OSSL_CMP_PKIFAILUREINFO_MAX`; callers must pass valid bit indices.
  - Formatter returns `NULL` on truncation/overflow-like conditions (checked via `BIO_snprintf` result handling).
- **Study notes:** Compare the status/failure text output here with server error construction in `cmp_server.c` to understand what the peer sees vs. what internal errors are recorded.

---

## `sources/security/openssl/crypto/cmp/cmp_util.c`

- **Purpose:** CMP utility layer for logging plumbing, error-printing adapter, certificate-store helpers, and ASN.1 convenience setters.
- **Important symbols/config:**
  - Logging lifecycle: `OSSL_CMP_log_open()`, `OSSL_CMP_log_close()`.
  - Metadata parsing/printing: `ossl_cmp_log_parse_metadata()`, `OSSL_CMP_print_to_bio()`.
  - Error drain/report: `OSSL_CMP_print_errors_cb()`.
  - Cert import helper: `ossl_cmp_X509_STORE_add1_certs(store, certs, only_self_signed)`.
  - ASN.1 helpers: `ossl_cmp_sk_ASN1_UTF8STRING_push_str()`, `ossl_cmp_asn1_octet_string_set1()`, `ossl_cmp_asn1_octet_string_set1_bytes()`.
- **Dependencies:** OpenSSL trace API, BIO/ERR subsystems, X509/X509_STORE APIs, CMP error constants.
- **Integration role:** Cross-cutting support consumed by validation and server logic; especially important for diagnostics and trust-store mutation.
- **Risks/edge cases:**
  - `OSSL_CMP_log_open()` depends on stdio/trace availability (`OPENSSL_NO_TRACE`, `OPENSSL_NO_STDIO` paths).
  - `ossl_cmp_X509_STORE_add1_certs()` stops on first add failure (including duplicates depending on store behavior/caller expectations).
  - Error callback loop can be truncated intentionally if callback returns `<= 0`.
- **Study notes:** Useful to inspect when debugging “silent” CMP failures: many modules rely on these helpers to surface actionable errors.

---

## `sources/security/openssl/crypto/cmp/cmp_vfy.c`

- **Purpose:** Verifies CMP message protection and message consistency: signature/PBMAC validation, sender-cert discovery/path validation, transactionID/nonce checks, and POPO checks.
- **Important symbols/config:**
  - Protection validators: `verify_signature()`, `verify_PBMAC()`, `OSSL_CMP_validate_msg()`.
  - Cert path logic: `OSSL_CMP_validate_cert_path()`, `check_msg_find_cert()`, `check_msg_all_certs()`, `check_msg_with_certs()`.
  - 3GPP exception mode: `check_cert_path_3gpp()` controlled by `ctx->permitTAInExtraCertsForIR`.
  - Message update gate: `ossl_cmp_msg_check_update()` (adds `extraCerts`, validates protection, checks pvno/bodytype/TID/nonces, learns next-state values).
  - POPO verification: `ossl_cmp_verify_popo()` for `P10CR` and CRMF requests.
- **Dependencies:** X509 verification stack (`X509_STORE_CTX`, `X509_verify_cert`), ASN.1/CMP internals, CRMF/PKCS#10 verification, error/log APIs, helper functions from `cmp_util.c`.
- **Integration role:** Security-critical verifier used by both client and server sides before accepting protocol state transitions; this is the trust boundary for CMP message authenticity/integrity.
- **Risks/edge cases:**
  - Optional bypass behavior via unprotected-message callback in `ossl_cmp_msg_check_update()` can allow weak protection policies if misused.
  - `extraCerts` are prepended into `ctx->untrusted`; caching strategy (`noCacheExtraCerts`) changes future verification behavior.
  - 3GPP mode intentionally relaxes trust-anchor sourcing (from message `extraCerts`) for specific interoperability; should be enabled only when required.
  - Fuzzing guards (`FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`) weaken checks in test builds; not production-safe.
  - Signature verification also enforces keyUsage unless `ignore_keyusage` is set.
- **Study notes:** Read in sequence with `cmp_server.c`: server request handling calls `ossl_cmp_msg_check_update()`, so verification outcomes here directly control server transaction flow and error semantics.


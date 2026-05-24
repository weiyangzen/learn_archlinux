# Research: sources/security/openssl/crypto/ocsp/ocsp_local.h

Source group: `group-026897-fa6929d43a4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/ocsp/build.info`
- **Purpose:** Build manifest wiring OCSP sources into `../../libcrypto`.
- **Important symbols/configuration:** `LIBS=../../libcrypto`; `SOURCE[../../libcrypto]` lists OCSP units (`ocsp_asn.c`, `ocsp_ext.c`, `ocsp_http.c`, `ocsp_lib.c`, `ocsp_cl.c`, `ocsp_srv.c`, `ocsp_prn.c`, `ocsp_vfy.c`, `ocsp_err.c`, `v3_ocsp.c`).
- **Dependencies:** OpenSSL unified build system; link-time dependence on libcrypto internals.
- **Integration role:** Declares OCSP as part of core crypto library, not a separate module.
- **Risks/study notes:** Missing/extra file here changes exported behavior surface and may silently drop OCSP features.

### `sources/security/openssl/crypto/ocsp/ocsp_asn.c`
- **Purpose:** Defines ASN.1 templates and generated encode/decode/new/free functions for OCSP wire structures.
- **Important symbols/configuration:** `ASN1_SEQUENCE/ASN1_CHOICE` blocks for `OCSP_REQUEST`, `OCSP_RESPONSE`, `OCSP_BASICRESP`, `OCSP_CERTID`, etc.; `IMPLEMENT_ASN1_FUNCTIONS(...)` for each type.
- **Dependencies:** `<openssl/asn1.h>`, `<openssl/asn1t.h>`, `<openssl/ocsp.h>`, internal layout from `ocsp_local.h`.
- **Integration role:** Canonical serialization layer used by client/server/sign/verify/HTTP code.
- **Risks/study notes:** ASN.1 tag/class mistakes would break interoperability; this file is schema-critical and tightly coupled to RFC OCSP structures.

### `sources/security/openssl/crypto/ocsp/ocsp_cl.c`
- **Purpose:** Client-side OCSP request construction, response extraction, status lookup, and time-validity checking.
- **Important symbols/configuration:** `OCSP_request_add0_id`, `OCSP_request_sign`, `OCSP_response_get1_basic`, `OCSP_resp_find_status`, `OCSP_check_validity`; uses `OCSP_NOCERTS`, time skew (`nsec`) and age (`maxsec`) policy.
- **Dependencies:** X509/ASN.1/EVP/OBJ APIs, `OPENSSL_tm_to_posix`, `ossl_x509_add_cert_new`, macros from `ocsp_local.h`.
- **Integration role:** Main consumer-facing API layer for OCSP clients before/after HTTP transport.
- **Risks/study notes:** Ownership-transfer APIs (`add0`) can leak/double-free if misused; validity logic is security-sensitive (clock skew, stale responses, malformed times).

### `sources/security/openssl/crypto/ocsp/ocsp_err.c`
- **Purpose:** Registers OCSP reason-code strings with OpenSSL error subsystem.
- **Important symbols/configuration:** `OCSP_str_reasons[]`; `ossl_err_load_OCSP_strings()`.
- **Dependencies:** `<openssl/err.h>`, generated reason macros in `<openssl/ocsperr.h>` and `"crypto/ocsperr.h"`.
- **Integration role:** Enables human-readable diagnostics for all OCSP modules.
- **Risks/study notes:** Generated file; manual edits are overwritten. Feature-gated by `OPENSSL_NO_OCSP` / `OPENSSL_NO_ERR`.

### `sources/security/openssl/crypto/ocsp/ocsp_ext.c`
- **Purpose:** Extension accessor/mutator wrappers for OCSP request/response objects plus OCSP-specific extension helpers (nonce, CRLID, acceptable responses, archive cutoff, service locator).
- **Important symbols/configuration:** `OCSP_*_get_ext_*`, `OCSP_request_add1_nonce`, `OCSP_basic_add1_nonce`, `OCSP_check_nonce`, `OCSP_copy_nonce`, `OCSP_crlID_new`, `OCSP_url_svcloc_new`.
- **Dependencies:** X509v3 extension framework (`X509V3_*`, `X509v3_*`), RNG via `RAND_bytes`, ASN.1 string/time/object APIs.
- **Integration role:** Shared extension plumbing used by client and responder paths.
- **Risks/study notes:** Nonce handling has nuanced return codes (`-1..3`); manual OCTET STRING assembly in `ocsp_add1_nonce` relies on internals and is brittle if ASN.1 assumptions change.

### `sources/security/openssl/crypto/ocsp/ocsp_http.c`
- **Purpose:** HTTP transport helpers for sending OCSP POST requests and decoding OCSP responses.
- **Important symbols/configuration:** `OCSP_sendreq_new`, `OCSP_sendreq_bio`; default expected ASN.1 response, POST, default max response length noted as 100 KiB.
- **Dependencies:** `OSSL_HTTP_REQ_CTX` APIs, BIO I/O, ASN.1 decode.
- **Integration role:** Bridge between OCSP object APIs and network exchange layer.
- **Risks/study notes:** Security/availability depends on HTTP context settings (timeouts, proxy, response size); compile-gated by `OPENSSL_NO_OCSP`.

### `sources/security/openssl/crypto/ocsp/ocsp_lib.c`
- **Purpose:** Core OCSP `CERTID` creation/comparison utilities.
- **Important symbols/configuration:** `OCSP_cert_to_id`, `OCSP_cert_id_new`, `OCSP_id_issuer_cmp`, `OCSP_id_cmp`, `IMPLEMENT_ASN1_DUP_FUNCTION(OCSP_CERTID)`.
- **Dependencies:** EVP digest APIs, X509 name/pubkey digest helpers, ASN.1 object/string manipulation.
- **Integration role:** Fundamental identity matching primitive used throughout request building and response verification.
- **Risks/study notes:** Defaults to SHA-1 when digest not provided; algorithm choice impacts interoperability/security posture and should be reviewed in modern deployments.

### `sources/security/openssl/crypto/ocsp/ocsp_local.h`
- **Purpose:** Internal OCSP structure definitions and signing/verifying macros for libcrypto implementation files.
- **Important symbols/configuration:** Internal structs (`ocsp_*_st`) matching ASN.1 schema; macros `OCSP_REQUEST_sign`, `OCSP_BASICRESP_sign`, `OCSP_REQUEST_verify`, `OCSP_BASICRESP_verify`.
- **Dependencies:** Public OCSP/X509 headers plus internal `"crypto/x509.h"` for cert-stack helpers.
- **Integration role:** Private contract binding ASN.1 templates (`ocsp_asn.c`) to operational logic (`ocsp_cl/srv/vfy/...`).
- **Risks/study notes:** Layout changes are high-impact across all OCSP C files; comments note RFC2560 signature-hash interpretation ambiguity (historical interoperability caveat).

### `sources/security/openssl/crypto/ocsp/ocsp_prn.c`
- **Purpose:** Human-readable printers for OCSP requests/responses and enum-to-string helpers.
- **Important symbols/configuration:** `OCSP_REQUEST_print`, `OCSP_RESPONSE_print`, status mapping helpers (`OCSP_response_status_str`, `OCSP_cert_status_str`, `OCSP_crl_reason_str`).
- **Dependencies:** BIO formatting, X509/ASN.1 print helpers, PEM output.
- **Integration role:** Diagnostics/debug/CLI-style output layer, not validation logic.
- **Risks/study notes:** Can emit full embedded certs, which may be noisy/sensitive in logs; relies on correct object internals from decode path.

### `sources/security/openssl/crypto/ocsp/ocsp_srv.c`
- **Purpose:** Responder/server-side helpers for reading request content, constructing responses, adding statuses, and signing basic responses.
- **Important symbols/configuration:** `OCSP_response_create`, `OCSP_basic_add1_status`, `OCSP_basic_sign_ctx`, `OCSP_basic_sign`, `OCSP_RESPID_set_by_name/by_key`, `OCSP_RESPID_match`.
- **Dependencies:** EVP signing context, X509 cert/key checks, ASN.1 time conversion, internal signing macros.
- **Integration role:** Core responder construction path complementary to client parse/check code.
- **Risks/study notes:** Enforces revoked status must include revocation time; responderID-by-key is SHA-1 per RFC2560; wrong flag use (`OCSP_NOTIME`, `OCSP_NOCERTS`, `OCSP_RESPID_KEY`) can reduce interoperability or auditability.

### `sources/security/openssl/crypto/ocsp/ocsp_vfy.c`
- **Purpose:** Verifies OCSP responses and signed OCSP requests: signature checks, signer discovery, certificate path validation, issuer/ID consistency checks.
- **Important symbols/configuration:** `OCSP_basic_verify`, `OCSP_request_verify`, `ocsp_verify_signer`, `ocsp_find_signer`, `ocsp_check_issuer`, `ocsp_match_issuerid`, `ocsp_check_delegated`; flags like `OCSP_NOSIGS`, `OCSP_NOVERIFY`, `OCSP_NOINTERN`, `OCSP_NOCHAIN`, `OCSP_NOEXPLICIT`, `OCSP_PARTIAL_CHAIN`.
- **Dependencies:** X509 store/context verification, trust/purpose settings, EVP digest fetch (including SHA-1 where RFC requires responder key hash matching), OCSP error subsystem.
- **Integration role:** Security gatekeeper for trust decisions on OCSP artifacts.
- **Risks/study notes:** Flag combinations materially change security guarantees; delegated responder EKU (`XKU_OCSP_SIGN`) enforcement is critical; several paths preserve backward-compatible return behavior, so callers must interpret return values carefully.

### `sources/security/openssl/crypto/ocsp/v3_ocsp.c`
- **Purpose:** Registers and implements X509v3 extension methods for OCSP-related extensions (encode/decode/print/string conversions).
- **Important symbols/configuration:** `ossl_v3_ocsp_crlid`, `ossl_v3_ocsp_acutoff`, `ossl_v3_ocsp_nonce`, `ossl_v3_ocsp_nocheck`, `ossl_v3_ocsp_serviceloc`; helper serializers/parsers (`i2d_ocsp_nonce`, `d2i_ocsp_nonce`, etc.).
- **Dependencies:** X509v3 extension method framework, ASN.1/BIO helpers, OCSP ASN.1 types, extension data registry.
- **Integration role:** Connects OCSP extensions to generic X509v3 handling and textual configuration/printing flows.
- **Risks/study notes:** Nonce is intentionally treated as raw arbitrary data (special handling, no ASN.1 wrapper in this method); encoding/printing behavior here influences config-driven cert/OCSP extension tooling.


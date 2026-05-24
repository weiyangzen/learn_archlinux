# Research: sources/security/openssl/crypto/ess/ess_asn1.c

Source group: `group-026869-6f7a6af6270c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/ess/build.info`
- **Purpose:** Declares the ESS submodule build wiring for OpenSSL `libcrypto`.
- **Important config:** `LIBS=../../libcrypto` and `SOURCE[../../libcrypto]= ess_asn1.c ess_err.c ess_lib.c`.
- **Dependencies:** Uses OpenSSL’s `build.info` meta-build system conventions.
- **Integration role:** Ensures ASN.1 type definitions, ESS runtime logic, and ESS error strings are compiled into `libcrypto`.
- **Risks:** If this list drifts from actual ESS sources, symbols may silently disappear from builds.
- **Study notes:** Use this as the entry point when mapping “what files implement ESS in crypto/”.

### `sources/security/openssl/crypto/ess/ess_asn1.c`
- **Purpose:** Defines ASN.1 schemas and generated encode/decode/alloc APIs for ESS structures.
- **Important symbols:** `ESS_ISSUER_SERIAL`, `ESS_CERT_ID`, `ESS_SIGNING_CERT`, `ESS_CERT_ID_V2`, `ESS_SIGNING_CERT_V2`; `IMPLEMENT_ASN1_FUNCTIONS(...)`; `IMPLEMENT_ASN1_DUP_FUNCTION(...)`.
- **Dependencies:** `<openssl/asn1t.h>`, ESS/X509/CMS public headers, and internal `"crypto/ess.h"`.
- **Integration role:** Supplies object constructors/parsers used by `ess_lib.c` when creating/checking SigningCertificate attributes.
- **Risks:** Structure layout/order is protocol-critical; ASN.1 macro changes can break interop or binary compatibility.
- **Study notes:** V1 and V2 structures differ mainly by optional `hash_alg` in `ESS_CERT_ID_V2` and shared optional `issuer_serial`.

### `sources/security/openssl/crypto/ess/ess_err.c`
- **Purpose:** Registers human-readable ESS error reason strings.
- **Important symbols:** `ESS_str_reasons[]`, `ossl_err_load_ESS_strings()`, reason codes like `ESS_R_ESS_CERT_ID_NOT_FOUND`.
- **Dependencies:** `<openssl/err.h>`, `<openssl/esserr.h>`, internal `"crypto/esserr.h"`, gated by `#ifndef OPENSSL_NO_ERR`.
- **Integration role:** Enables diagnostics for failures raised in `ess_lib.c` via `ERR_raise(ERR_LIB_ESS, ...)`.
- **Risks:** Generated file; manual edits are overwritten. Missing load call in init paths reduces debuggability (numeric-only errors).
- **Study notes:** Error vocabulary here is a good index of expected ESS failure modes.

### `sources/security/openssl/crypto/ess/ess_lib.c`
- **Purpose:** Implements ESS SigningCertificate(v1/v2) creation and verification against certificate chains.
- **Important symbols/configuration:**  
  - Builders: `OSSL_ESS_signing_cert_new_init`, `OSSL_ESS_signing_cert_v2_new_init`.  
  - Validators: `OSSL_ESS_check_signing_certs_ex`, `OSSL_ESS_check_signing_certs`.  
  - Helpers: `ESS_CERT_ID_new_init`, `ESS_CERT_ID_V2_new_init`, `find`, `ess_issuer_serial_cmp`.  
  - Digest behavior: v1 hardcodes SHA-1; v2 defaults to SHA-256 when `hash_alg` omitted.
- **Dependencies:** X509/ASN1/EVP APIs, ESS ASN.1 types, `OSSL_LIB_CTX`/property query for algorithm fetch, internal headers (`internal/sizes.h`, `crypto/x509.h`, `crypto/ess.h`).
- **Integration role:** Core ESS logic used during CMS/S/MIME-like signing/verification flows to bind signer cert identity to attributes and enforce chain ordering semantics.
- **Risks:**  
  - Uses `sk_X509_num(certs)` / `sk_X509_num(chain)` with no local NULL guard; callers must pass valid stacks.  
  - Verification enforces “first ESS id must match first cert in chain”; chain ordering mismatches trigger `ESS_R_ESS_CERT_ID_WRONG_ORDER`.  
  - Algorithm lookup via `EVP_MD_fetch` can fail under provider/property constraints (`ESS_R_ESS_DIGEST_ALG_UNKNOWN`).
- **Study notes:**  
  - `find()` returns tri-state style: `>0` found position+1, `0` not found, `-1` error.  
  - Issuer/serial matching is optional; digest match alone can satisfy if `issuer_serial` absent.  
  - Memory ownership is careful (e.g., `name = NULL` after stack push), useful reference for OpenSSL object-lifetime patterns.


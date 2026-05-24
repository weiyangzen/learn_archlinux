# Research: sources/security/gnutls/tests/ocsp-tests/signer-verify/response-non-delegated.der

Source group: `group-026727-95c69ff5a05a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/ocsp-tests/signer-verify/response-ca.der`
- **Purpose:** Positive OCSP sample where the response is signed directly by the issuing CA (`Responder Id: CN=Sub CA`).
- **Important symbols/configuration:** `OCSP Response Status=successful`; `Basic OCSP Response`; `CertID` uses `sha1`; target serial `22FFF0DA`; status `good`; `ProducedAt/ThisUpdate=2021-07-13 18:50:26Z`; `NextUpdate=2021-07-14 18:50:26Z`; OCSP signature `sha256WithRSAEncryption`.
- **Embedded signer cert traits:** Subject `CN=Sub CA`, issuer `CN=Testing Authority`, `CA:TRUE`, key usage `Certificate Sign, CRL Sign`, AIA OCSP URL `http://localhost:9936/ocsp/authority/`.
- **Dependencies:** Verified by `ocsptool --verify-response --load-trust=trust.pem --attime "2021-07-14 00:00:00"`.
- **Integration role:** Expected to **pass** in `ocsp-signer-verify.sh` as the “CA-signed OCSP response” control case.
- **Risks:** Binary DER is hard to diff/review; validity windows are historical and rely on fixed `--attime`; local `localhost` AIA endpoints are test-only.

### `sources/security/gnutls/tests/ocsp-tests/signer-verify/response-delegated.der`
- **Purpose:** Positive OCSP sample where response is signed by a delegated responder cert, not by the CA key directly.
- **Important symbols/configuration:** `Responder Id: CN=Sub CA OCSP Responder`; same `CertID` tuple as other samples (`sha1`, serial `22FFF0DA`); status `good`; OCSP signature `sha256WithRSAEncryption`.
- **Embedded signer cert traits:** Subject `CN=Sub CA OCSP Responder`, issuer `CN=Sub CA`; `BasicConstraints CA:FALSE`; EKU includes `OCSP Signing`; `OCSP No Check` present; key usage `Digital Signature`.
- **Dependencies:** Same `ocsptool` verification path with `trust.pem` and fixed test time.
- **Integration role:** Expected to **pass** as delegated-signing acceptance case.
- **Risks:** Correct behavior depends on strict EKU/issuer-chain handling; regressions could accidentally reject valid delegated responders or ignore required constraints.

### `sources/security/gnutls/tests/ocsp-tests/signer-verify/response-non-delegated.der`
- **Purpose:** Negative OCSP sample signed by a cert from the same CA that is **not** authorized for OCSP signing.
- **Important symbols/configuration:** `Responder Id: CN=localhost`; same `CertID` and timing pattern as the positive samples; signature `sha256WithRSAEncryption`.
- **Embedded signer cert traits:** Subject `CN=localhost`, issuer `CN=Sub CA`; EKU `TLS Web Server Authentication` (not OCSP Signing); SAN includes `DNS:localhost`, `IP:::1`, `IP:127.0.0.1`; TLS Feature `status_request`.
- **Dependencies:** Same `ocsptool --verify-response` flow and trust bundle.
- **Integration role:** Expected to **fail** in `ocsp-signer-verify.sh`; validates rejection of non-delegated/non-OCSP-authorized signer certs.
- **Risks:** If OCSP signer authorization checks are weakened, this sample could start passing and mask a security regression.

### `sources/security/gnutls/tests/ocsp-tests/signer-verify/trust.pem`
- **Purpose:** Trust anchors/intermediates used by signer-verification tests.
- **Important symbols/configuration:** Contains two certs: `CN=Sub CA` (issued by `CN=Testing Authority`) and self-signed `CN=Testing Authority`; both marked `CA:TRUE`; Sub CA includes AIA OCSP URL.
- **Dependencies:** Loaded via `--load-trust` by `ocsp-signer-verify.sh`; script sets `TZ=UTC` and verifies at fixed time `2021-07-14 00:00:00`.
- **Integration role:** Supplies chain context so OCSP response signer certs embedded in DER can be validated to trusted material.
- **Risks:** Expired real-world cert dates (2021-2022) are intentional for deterministic testing but fragile if `--attime` handling changes; bundling intermediate + root can hide chain-building edge cases not covered by stricter trust-store layouts.

### Study notes
- All three responses assert status for the same certificate serial (`22FFF0DA`), isolating signer-authorization behavior as the variable.
- The test matrix is precise: direct CA signer = pass, delegated OCSP signer = pass, ordinary end-entity signer from same CA = fail.
- `CertID` hash algorithm is SHA-1 (normal for OCSP `CertID` interoperability), while response/cert signatures are SHA-256 RSA.


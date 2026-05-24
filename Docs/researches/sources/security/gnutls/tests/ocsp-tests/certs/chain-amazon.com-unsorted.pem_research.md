# Research: sources/security/gnutls/tests/ocsp-tests/certs/chain-amazon.com-unsorted.pem

Source group: `group-026726-1c861b368344`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/ocsp-tests/certs/ca.key`
- **Purpose:** Test CA private key used to sign local OCSP test certificates (not production material).
- **Important symbols/config:** RSA 2048 key, exponent `65537`, full CRT parameters included; key ID shown as `2D:D8:14:9A:...:62:BE`.
- **Dependencies:** Paired with `ca.pem`; used implicitly by certificate generation/signing workflows for `ocsp-server.pem` and localhost server cert fixtures.
- **Integration role:** Root of the local test PKI for deterministic OCSP scenarios.
- **Risks:** Private key is fully exposed in-repo; safe only as fixture. Any accidental reuse outside tests is a security failure.
- **Study notes:** Key strength is “medium” by modern standards but adequate for legacy fixture compatibility.

### `sources/security/gnutls/tests/ocsp-tests/certs/ca.pem`
- **Purpose:** Self-signed test CA certificate (“Testing Authority”).
- **Important symbols/config:** Subject/issuer `CN=Testing Authority`; `BasicConstraints CA:TRUE`; SKI matches `ca.key`; validity starts `2016-03-23` and effectively “far future” end.
- **Dependencies:** Anchors trust for locally signed OCSP responder cert and localhost leaf test certs.
- **Integration role:** Trust anchor for unit/integration OCSP validation cases.
- **Risks:** Very old issuance date; if tests accidentally rely on wall-clock validity semantics, behavior can vary.
- **Study notes:** Small/simple CA profile is intentional for stable parsing and chain construction tests.

### `sources/security/gnutls/tests/ocsp-tests/certs/chain-akamai.com.pem`
- **Purpose:** Real-world chain fixture for Akamai endpoint OCSP tests.
- **Important symbols/config:** Two certs: leaf `a248.e.akamai.net` (ECC) + intermediate `Symantec Class 3 ECC 256 bit SSL CA - G2`; includes OCSP/CRL AIA metadata.
- **Dependencies:** OCSP response fixture `ocsp-akamai.com.der` references this chain’s issuer/serial context.
- **Integration role:** Exercises validation against non-local/public PKI artifacts.
- **Risks:** Historical Symantec chain (legacy trust context); behavior may differ from modern root stores if used outside controlled tests.
- **Study notes:** Useful for ECC path + embedded SCT/CT-era extension handling.

### `sources/security/gnutls/tests/ocsp-tests/certs/chain-amazon.com-unsorted.pem`
- **Purpose:** Amazon chain fixture intentionally out of canonical order.
- **Important symbols/config:** Contains leaf `www.amazon.com`, root-like Verisign G4 cert, and Symantec G4 intermediate; order is leaf -> root -> intermediate.
- **Dependencies:** Paired with `ocsp-amazon.com.der`; contrasts with sorted chain file.
- **Integration role:** Tests chain-building robustness when input order is wrong.
- **Risks:** Parsers assuming linear issuer-next ordering can fail or mis-validate.
- **Study notes:** Key fixture for “reorder before validate” logic in OCSP/PKIX paths.

### `sources/security/gnutls/tests/ocsp-tests/certs/chain-amazon.com.pem`
- **Purpose:** Amazon chain fixture in expected order.
- **Important symbols/config:** Leaf `www.amazon.com` plus Symantec G4 intermediate (no root included here).
- **Dependencies:** Same leaf context as unsorted variant; consumed with `ocsp-amazon.com.der`.
- **Integration role:** Baseline “normal chain input” counterpart to unsorted test.
- **Risks:** Legacy cert era (2016/2017 leaf validity), so only meaningful as static fixture.
- **Study notes:** Good A/B comparison against `chain-amazon.com-unsorted.pem` for order sensitivity.

### `sources/security/gnutls/tests/ocsp-tests/certs/ocsp-akamai.com.der`
- **Purpose:** Binary OCSP response fixture for Akamai chain.
- **Important symbols/config:** DER-encoded `BasicOCSPResponse`; visible timestamps around `2017-06-23` and next update around `2017-06-30`; includes responder cert material.
- **Dependencies:** Should match CertID derived from Akamai leaf + issuer in `chain-akamai.com.pem`.
- **Integration role:** Validates OCSP parsing, signature verification, responder cert processing.
- **Risks:** Binary fixture is opaque in diffs; corruption is hard to review manually.
- **Study notes:** Contains embedded certificate blocks, so tests may verify delegated responder chain, not only status bits.

### `sources/security/gnutls/tests/ocsp-tests/certs/ocsp-amazon.com.der`
- **Purpose:** Binary OCSP response fixture for Amazon chain.
- **Important symbols/config:** DER OCSP response with produced/this/next-update fields visible around `2017-06-16` to `2017-06-23`; includes Symantec OCSP responder cert.
- **Dependencies:** CertID expected to correspond to Amazon leaf/intermediate from `chain-amazon.com*.pem`.
- **Integration role:** Real-world RSA-chain OCSP validation path.
- **Risks:** Encoded with legacy CA ecosystem assumptions; modern trust policies are irrelevant but can confuse external reuse.
- **Study notes:** Complements Akamai fixture by covering different key type/issuer lineage.

### `sources/security/gnutls/tests/ocsp-tests/certs/ocsp-server.key`
- **Purpose:** Private key for local OCSP responder test certificate.
- **Important symbols/config:** RSA 2048, exponent `65537`, key ID `E7:3E:A1:70:...:74:3D`.
- **Dependencies:** Matches `ocsp-server.pem`; signed by test CA (`ca.pem`).
- **Integration role:** Used to sign synthetic OCSP staple/response data in local test scenarios.
- **Risks:** Exposed private key fixture; must never escape test-only scope.
- **Study notes:** Separate responder key enables delegated OCSP signer testing (EKU-driven logic).

### `sources/security/gnutls/tests/ocsp-tests/certs/ocsp-server.pem`
- **Purpose:** Test OCSP responder certificate (“Testing Authority OCSP Responder”).
- **Important symbols/config:** Subject CN indicates responder role; EKU includes OCSP signing (`id-kp-OCSPSigning`); issuer is `Testing Authority`; validity ~`2016-03-23` to `2017-03-23`.
- **Dependencies:** Public cert for `ocsp-server.key`; chains to `ca.pem`.
- **Integration role:** Used to verify delegated responder signatures in local OCSP tests.
- **Risks:** Expired cert by date; tests must control validation-time assumptions.
- **Study notes:** Critical fixture for checking EKU enforcement and responder authorization.

### `sources/security/gnutls/tests/ocsp-tests/certs/ocsp-staple-empty.der`
- **Purpose:** Negative OCSP staple fixture representing an “empty/no useful status” response body.
- **Important symbols/config:** DER response includes responder signature/cert block, but response payload appears to carry empty/degenerate response list semantics.
- **Dependencies:** Tied to local responder cert context (`ocsp-server.pem`) and test CA.
- **Integration role:** Exercises parser/validator behavior for stapled OCSP that is syntactically present but semantically insufficient.
- **Risks:** Ambiguous edge-case expectations if implementation policy is not explicit (reject vs soft-fail).
- **Study notes:** Pair with positive staple fixture tests to confirm strictness level.

### `sources/security/gnutls/tests/ocsp-tests/certs/ocsp-staple-unrelated.der`
- **Purpose:** Negative OCSP staple fixture for “validly signed but unrelated CertID”.
- **Important symbols/config:** DER response appears to reference Symantec responder context and a cert identity not matching local target cert.
- **Dependencies:** Used alongside server cert under test to ensure CertID matching is enforced.
- **Integration role:** Detects implementations that only verify OCSP signature but skip target-cert binding.
- **Risks:** If CertID checks are buggy, this can produce false “good” status acceptance.
- **Study notes:** High-value security regression test: signer trust alone is insufficient.

### `sources/security/gnutls/tests/ocsp-tests/certs/ocsp_index.txt`
- **Purpose:** OpenSSL-style CA index database snapshot for deterministic OCSP status generation.
- **Important symbols/config:** Entry serial `3` marked `R` (revoked) with revocation timestamp `160428142441Z`; serial `2` marked `V` (valid); both `CN=localhost`.
- **Dependencies:** Must align with `server_bad.template` serial `3` and `server_good.template` serial `2`.
- **Integration role:** Source of truth for good/revoked status in local OCSP responder tooling.
- **Risks:** Any serial mismatch with templates/certs breaks expected OCSP outcomes.
- **Study notes:** Explicitly encodes the test matrix: “good cert” vs “revoked cert” without regenerating DB.

### `sources/security/gnutls/tests/ocsp-tests/certs/ocsp_index.txt.attr`
- **Purpose:** Attribute file controlling index behavior for OpenSSL CA database.
- **Important symbols/config:** `unique_subject = no`.
- **Dependencies:** Works with `ocsp_index.txt` when multiple entries share `CN=localhost`.
- **Integration role:** Prevents subject uniqueness constraints from blocking fixture setup.
- **Risks:** If changed to `yes`, duplicate-subject test cert issuance/status tracking can fail.
- **Study notes:** Small but essential switch for reproducible localhost test cert sets.

### `sources/security/gnutls/tests/ocsp-tests/certs/server_bad.key`
- **Purpose:** Private key for revoked/negative-path localhost server cert fixture.
- **Important symbols/config:** RSA private key in PEM; paired via template serial `3`.
- **Dependencies:** Corresponds to `server_bad.template`; status controlled by `ocsp_index.txt` (`R` for serial 3).
- **Integration role:** Drives OCSP-revoked certificate test path.
- **Risks:** Full private key disclosure (acceptable for fixture only); larger modern key format may differ from older fixture style.
- **Study notes:** Despite “bad” name, key cryptography itself is fine; “bad” refers to revocation status.

### `sources/security/gnutls/tests/ocsp-tests/certs/server_bad.template`
- **Purpose:** Certificate generation template for revoked localhost server cert.
- **Important symbols/config:** `serial=3`, `cn=localhost`, `tls_www_server`, key usage flags, fixed activation/expiration dates.
- **Dependencies:** Must align with `ocsp_index.txt` revoked serial entry and `server_bad.key`.
- **Integration role:** Deterministic generation of leaf cert expected to fail OCSP status checks.
- **Risks:** Hardcoded dates can cause confusing failures if test harness accidentally performs strict time validation.
- **Study notes:** Comment documents rationale: fixed serial avoids OCSP DB churn.

### `sources/security/gnutls/tests/ocsp-tests/certs/server_good.key`
- **Purpose:** Private key for valid/positive-path localhost server cert fixture.
- **Important symbols/config:** RSA private key PEM; paired with template serial `2`.
- **Dependencies:** Associated with `server_good.template`; status in `ocsp_index.txt` is `V`.
- **Integration role:** Baseline “OCSP good” certificate material for pass-path assertions.
- **Risks:** Exposed private key is test-only; never reuse in real deployments.
- **Study notes:** Complements `server_bad.*` to keep key material separate across status scenarios.

### `sources/security/gnutls/tests/ocsp-tests/certs/server_good.template`
- **Purpose:** Certificate generation template for valid localhost server cert.
- **Important symbols/config:** `serial=2`, `cn=localhost`, server usage flags, same fixed date window as bad template.
- **Dependencies:** Must match `ocsp_index.txt` valid serial entry and `server_good.key`.
- **Integration role:** Deterministic positive OCSP target cert for acceptance-path tests.
- **Risks:** Same fixed-date caveat; test logic should avoid unintended clock dependence.
- **Study notes:** Paired design (`serial=2` good, `serial=3` revoked) makes OCSP assertions straightforward and stable.


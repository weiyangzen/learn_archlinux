# Research: sources/desktop/qtbase/tests/auto/network/ssl/qocsp/certs/infbobchain.crt

Source group: `group-016391-c8671afeeeaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qocsp/certs/alice.crt`
- **Purpose**: Alternate end-entity certificate used to build intentionally wrong OCSP `CertID` cases.
- **Important config/symbols**: Subject `CN=alice.org`; issuer `CN=ca1qt.io`; serial `02`; `CA:FALSE`; validity `2018-11-22` to `2028-11-19`; RSA-2048, SHA-256 signature.
- **Dependencies**: Loaded via `QSslCertificate::fromPath` in `tst_qocsp.cpp`; paired with CA material from `ca1.crt` for issuer relationship.
- **Integration role**: Used in `wrongCertificateInResponse_data()` rows (`same-CA-wrong-subject`, `wrong-CA-same-subject`) to trigger `OcspResponseCertIdUnknown`.
- **Risks**: Will expire in 2028; future test breakage if fixture dates are not rotated.
- **Study notes**: Good fixture for “same issuer, different subject” OCSP mismatch testing.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qocsp/certs/alice.key`
- **Purpose**: Private key corresponding to `alice.crt` (test fixture key material).
- **Important config/symbols**: PKCS#8 RSA private key, 2048-bit modulus matching `alice.crt`.
- **Dependencies**: Consumable by `loadPrivateKey(...)` helper (`QSslKey` PEM/RSA).
- **Integration role**: Not directly referenced by current `tst_qocsp.cpp` scenarios in this file set.
- **Risks**: Sensitive material committed in-tree; acceptable for tests but must never be reused outside fixture scope.
- **Study notes**: Keep for fixture completeness/reproducibility even if currently unused.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qocsp/certs/ca1.crt`
- **Purpose**: Test CA certificate acting as trust anchor and OCSP responder cert in delegated scenarios.
- **Important config/symbols**: Self-signed (`subject==issuer`, `CN=ca1qt.io`); `CA:TRUE` (critical); SHA-256; validity `2018-11-22` to `2028-11-19`.
- **Dependencies**: Used by chain helpers (`issuerToChain`, responder chain loading) and OpenSSL OCSP signing path.
- **Integration role**: Used in `badStatus`, `wrongCertificateInResponse`, `untrustedResponder` as responder cert and issuer anchor.
- **Risks**: Expiry in 2028 can invalidate multiple OCSP tests simultaneously.
- **Study notes**: Central fixture for “trusted responder vs untrusted responder” behavior.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qocsp/certs/ca1.key`
- **Purpose**: Private key for `ca1.crt`, used to sign OCSP responses in CA-responder scenarios.
- **Important config/symbols**: PKCS#8 RSA-2048 key, modulus matches `ca1.crt`.
- **Dependencies**: Loaded through `loadPrivateKey`; converted to OpenSSL `EVP_PKEY` in `OcspResponder::privateKeyToEVP_PKEY`.
- **Integration role**: Used in `badStatus`, `wrongCertificateInResponse` (`same-CA-wrong-subject`), and `untrustedResponder`.
- **Risks**: Fixture secret in repo; acceptable only in non-production test assets.
- **Study notes**: Critical for generating “validly signed but semantically wrong” OCSP responses.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qocsp/certs/infbob.key`
- **Purpose**: Server certificate private key for the `infbob` leaf certificate.
- **Important config/symbols**: PKCS#8 RSA-2048 key.
- **Dependencies**: Loaded by `loadPrivateKey`; used by `OcspServer` TLS identity setup.
- **Integration role**: Used in `badStatus`, `wrongCertificateInResponse`, `untrustedResponder` as server-side key for subject cert chain.
- **Risks**: Same fixture-key exposure caveat.
- **Study notes**: Represents “peer cert under test” key, distinct from OCSP responder signing key in delegated flows.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qocsp/certs/infbobchain.crt`
- **Purpose**: Concatenated chain file containing leaf `infbob` cert plus CA cert.
- **Important config/symbols**: First cert is leaf (`CN=infbob.com`, `CA:FALSE`, serial `01`, issued by `ca1qt.io`); second cert is `ca1` root/intermediate fixture.
- **Dependencies**: `QSslCertificate::fromPath` multi-cert parsing; tests assume order and `size()==2`.
- **Integration role**: Core subject chain in `badStatus`, `wrongCertificateInResponse`, `untrustedResponder`.
- **Risks**: Chain-order coupling; if loader behavior or file order changes, `subjectToChain`/`issuerToChain` semantics can break.
- **Study notes**: This file encodes both server identity and issuer context in one PEM bundle.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qocsp/certs/ss1-private.key`
- **Purpose**: Private key for the legacy/self-signed `ss1.crt` test cert.
- **Important config/symbols**: PKCS#8 RSA-2048 key.
- **Dependencies**: Loaded by `loadPrivateKey`; used for both TLS server identity and OCSP response signing in self-signed tests.
- **Integration role**: Used heavily in `connectSelfSigned`, `multipleSingleResponses`, `malformedResponse`, `expiredResponse`, `noNextUpdate`, and wrong-responder matrix rows.
- **Risks**: Broad fixture reuse means one key/cert issue impacts many test cases.
- **Study notes**: Serves as “single cert does everything” fixture for baseline OCSP behavior tests.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qocsp/certs/ss1.crt`
- **Purpose**: Self-signed certificate fixture for baseline OCSP stapling/validation scenarios.
- **Important config/symbols**: Self-signed (`subject==issuer`), `CA:TRUE`; very long validity (`2018` to `2118`); SHA-1 signature.
- **Dependencies**: Loaded as both subject and responder chain in many tests; trusted via appended CA list during client setup.
- **Integration role**: Primary fixture for “happy path” and malformed/expired/multi-response OCSP behavior.
- **Risks**: SHA-1 signature may become rejected by stricter crypto policies/backends, causing future portability issues.
- **Study notes**: Intentional simplification fixture; not representative of modern production PKI hygiene.


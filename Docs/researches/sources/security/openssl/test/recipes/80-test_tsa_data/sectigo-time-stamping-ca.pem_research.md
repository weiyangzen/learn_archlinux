# Research: sources/security/openssl/test/recipes/80-test_tsa_data/sectigo-time-stamping-ca.pem

Source group: `group-027196-f8783898ff52`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/80-test_tsa_data/all-zero.tsq`

- **Purpose:** Deterministic TSA request fixture for an all-zero message imprint used in verification tests.
- **Important symbols/configuration:** ASN.1 `TimeStampReq` v1; `messageImprint` hash algo `sha256`; imprint is 32 zero bytes; `certReq = TRUE`; no nonce; policy unspecified.
- **Dependencies:** Consumed by `openssl ts -verify` against `sectigo-all-zero.tsr`.
- **Integration role:** Referenced in `sources/security/openssl/test/recipes/80-test_tsa.t` (validation cases around lines 237-247) as the expected request for the provided response.
- **Risks:** Any byte-level change breaks imprint/response matching; text-mode corruption of this binary-ish fixture would invalidate tests.
- **Study notes:** `openssl asn1parse` cleanly shows the minimal request structure; useful as a canonical “fixed digest, no nonce” test vector.

## FILE: `sources/security/openssl/test/recipes/80-test_tsa_data/comodo-aaa.pem`

- **Purpose:** Legacy/root anchor used for alternate trust-path validation.
- **Important symbols/configuration:** Self-signed `AAA Certificate Services`; serial `01`; validity `2004-01-01` to `2028-12-31`; RSA-2048; `sha1WithRSAEncryption`; CA `TRUE`; KU `Cert Sign, CRL Sign`.
- **Dependencies:** Works with `user-trust-ca-aaa.pem` (cross-cert) to validate the TSA chain via a different root.
- **Integration role:** Used as `-CAfile` in the second TSA verification scenario in `80-test_tsa.t`.
- **Risks:** SHA-1 signature and 2028 expiry are legacy-sensitive; unsuitable for modern production policy but valid for regression coverage.
- **Study notes:** Demonstrates OpenSSL test coverage for alternate chain-building through old trust roots.

## FILE: `sources/security/openssl/test/recipes/80-test_tsa_data/sectigo-all-zero.tsr`

- **Purpose:** Prebuilt TSA response for the all-zero request, exercising chain/ESSCertID handling.
- **Important symbols/configuration:** TSA status `Granted`; TSTInfo policy `1.3.6.1.4.1.6449.2.1.1`; imprint algo `sha256` with 32 zero bytes; serial `B22950...FEF2`; genTime `2021-02-16 15:42:47Z`; signer attr includes `id-smime-aa-signingCertificate`.
- **Dependencies:** Matched to `all-zero.tsq`; embeds `sectigo-signer.pem` and `sectigo-time-stamping-ca.pem`; validated against either `user-trust-ca.pem` or (`user-trust-ca-aaa.pem` + `comodo-aaa.pem`).
- **Integration role:** Core artifact for test assertions in `80-test_tsa.t` lines 234-248 (“two ESSCertIDs” scenarios).
- **Risks:** Binary fixture is fragile to encoding changes; timestamp ages over time (tests use `-no_check_time` to avoid validity-date flakiness).
- **Study notes:** This file is a full TS reply (not raw PKCS7). For CMS inspection, extract token first via `openssl ts -reply -token_out`.

## FILE: `sources/security/openssl/test/recipes/80-test_tsa_data/sectigo-signer.pem`

- **Purpose:** TSA leaf signer certificate corresponding to the token signer.
- **Important symbols/configuration:** Subject `Sectigo RSA Time Stamping Signer #2`; issuer `Sectigo RSA Time Stamping CA`; serial `8C77A000...`; validity `2020-10-23` to `2032-01-22`; RSA-4096; `sha384WithRSAEncryption`; critical EKU `Time Stamping`; KU `Digital Signature, Non Repudiation`; CA `FALSE`.
- **Dependencies:** Issued by `sectigo-time-stamping-ca.pem`; embedded in `sectigo-all-zero.tsr`.
- **Integration role:** One of the two certificates explicitly referenced by ESSCertID logic in TSA verification tests.
- **Risks:** Expiry in 2032 could affect time-checked test modes; strict EKU means misuse for non-TSA signing should fail.
- **Study notes:** DER SHA-1 fingerprint `951137101d882f31bd513f949ada4c68ad8c08f5` matches one ESSCertID hash in the token.

## FILE: `sources/security/openssl/test/recipes/80-test_tsa_data/sectigo-time-stamping-ca.pem`

- **Purpose:** Intermediate CA for Sectigo TSA signer chain.
- **Important symbols/configuration:** Subject `Sectigo RSA Time Stamping CA`; issuer `USERTrust RSA Certification Authority`; validity `2019-05-02` to `2038-01-18`; RSA-4096; `sha384WithRSAEncryption`; CA `TRUE`, `pathlen:0`; KU includes signing+CA; EKU includes `Time Stamping`.
- **Dependencies:** Chains to `user-trust-ca.pem` (or cross-signed route via `user-trust-ca-aaa.pem` + `comodo-aaa.pem`).
- **Integration role:** Included in TSA response and required for path building in both verification scenarios.
- **Risks:** `pathlen:0` disallows subordinate CA layers; chain-building assumptions must respect that.
- **Study notes:** DER SHA-1 fingerprint `02d65b95e28370c1570095fa88f923dd937fad8f` matches the second ESSCertID hash in the token.

## FILE: `sources/security/openssl/test/recipes/80-test_tsa_data/user-trust-ca-aaa.pem`

- **Purpose:** Cross-certificate for USERTrust root signed by AAA root, enabling alternate chain.
- **Important symbols/configuration:** Subject `USERTrust RSA Certification Authority`; issuer `AAA Certificate Services`; validity `2019-03-12` to `2028-12-31`; RSA-4096; CA `TRUE`; AKI points to Comodo AAA SKI.
- **Dependencies:** Used as `-untrusted` bridge when root trust is `comodo-aaa.pem`.
- **Integration role:** Enables the 4-element validation chain scenario in `80-test_tsa.t` line 242 onward.
- **Risks:** 2028 expiry and legacy cross-sign context can age out; if removed, alternate-path test coverage disappears.
- **Study notes:** Same subject/SKI lineage as `user-trust-ca.pem`, but different issuer to force alternate trust-path behavior.

## FILE: `sources/security/openssl/test/recipes/80-test_tsa_data/user-trust-ca.pem`

- **Purpose:** Primary self-signed USERTrust RSA root trust anchor.
- **Important symbols/configuration:** Self-issued/self-signed `USERTrust RSA Certification Authority`; validity `2010-02-01` to `2038-01-18`; RSA-4096; CA `TRUE`; KU `Cert Sign, CRL Sign`.
- **Dependencies:** Trust anchor for `sectigo-time-stamping-ca.pem` in the simpler 3-element TSA validation chain.
- **Integration role:** Passed as `-CAfile` in first verification scenario in `80-test_tsa.t`.
- **Risks:** Root expiry in 2038 is future test debt; root replacement would require fixture refresh.
- **Study notes:** Serves as the baseline chain target before testing cross-sign path construction.


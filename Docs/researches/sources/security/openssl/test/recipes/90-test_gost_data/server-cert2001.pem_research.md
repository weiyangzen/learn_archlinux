# Research: sources/security/openssl/test/recipes/90-test_gost_data/server-cert2001.pem

Source group: `group-027197-b0fb141d70b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/recipes/90-test_gost_data/server-cert2001.pem`
- **Purpose:** PEM test fixture certificate for GOST 2001 paths in OpenSSL test data.
- **Important symbols/configuration:** X.509v3, self-issued (`subject == issuer`), signature `GOST R 34.11-94 with GOST R 34.10-2001`, public key alg `GOST R 34.10-2001`, `Basic Constraints: critical, CA:TRUE`, SKI/AKI both `4C:FA:...:F7:11`, validity `2018-07-13` to `2028-07-10` (GMT), serial `34A3...4694`.
- **Dependencies:** Requires GOST algorithm support in OpenSSL runtime/provider stack; in this environment `openssl x509 -text` reports public-key decode errors (`X509_PUBKEY_get0:decode error`) for GOST SPKI parsing.
- **Integration role:** Pairs with `server-key2001.pem` as a 2001-era GOST cert/key fixture; likely used by GOST-specific recipe logic outside this partial view.
- **Risks:** Embedded cert marked as CA (`CA:TRUE`) plus matching private key existing in repo means accidental trust/misuse risk if these fixtures leak into non-test trust stores.
- **Study notes:** Good fixture for checking legacy GOST-2001 OIDs/extensions and behavior when GOST provider support is missing.

## `sources/security/openssl/test/recipes/90-test_gost_data/server-cert2012.pem`
- **Purpose:** PEM test fixture certificate for GOST 2012 (256-bit) test coverage.
- **Important symbols/configuration:** X.509v3, self-issued, signature `GOST R 34.10-2012 with GOST R 34.11-2012 (256 bit)`, public key alg `GOST R 34.10-2012 with 256 bit modulus`, `Basic Constraints: critical, CA:TRUE`, SKI/AKI both `15:9B:...:D5:7D`, validity `2018-07-13` to `2028-07-10` (GMT), serial `545F...3BAA`.
- **Dependencies:** Same GOST provider dependency; OpenSSL in this environment can parse certificate envelope but cannot decode GOST public key parameters without matching algorithm support.
- **Integration role:** Pairs with `server-key2012.pem`; complements the 2001 fixture to exercise algorithm-family split (2001 vs 2012).
- **Risks:** Same fixture-containment risk as above (CA cert + private key in tree); also long-lived fixed dates can become stale after `2028-07-10`.
- **Study notes:** Useful for comparing 2001 vs 2012 OID/signature handling and test behavior under partial provider availability.

## `sources/security/openssl/test/recipes/90-test_gost_data/server-key2001.pem`
- **Purpose:** PKCS#8 private key fixture corresponding to GOST 2001 certificate tests.
- **Important symbols/configuration:** ASN.1 shows `PrivateKeyInfo` v0, algorithm OID `GOST R 34.10-2001`, params include `id-GostR3410-2001-CryptoPro-A-ParamSet` and `id-GostR3411-94-CryptoProParamSet`, 32-byte private key OCTET STRING.
- **Dependencies:** OpenSSL build/provider must include GOST keymgmt/decoder support; `openssl pkey` cannot load this key in current environment (`STORE ... unsupported`).
- **Integration role:** Expected key pair mate of `server-cert2001.pem` for GOST 2001 signing/handshake/cert-key matching tests.
- **Risks:** Real private key material is present (even if test-only); must remain isolated from production configs and trust stores.
- **Study notes:** Good sample for studying legacy CryptoPro parameter-set encoding in PKCS#8.

## `sources/security/openssl/test/recipes/90-test_gost_data/server-key2012.pem`
- **Purpose:** PKCS#8 private key fixture for GOST 2012-256 test scenarios.
- **Important symbols/configuration:** ASN.1 `PrivateKeyInfo` v0, algorithm OID `GOST R 34.10-2012 with 256 bit modulus`, params include `id-GostR3410-2001-CryptoPro-A-ParamSet` plus hash OID `GOST R 34.11-2012 (256)`, 32-byte private key OCTET STRING.
- **Dependencies:** Same GOST provider/key decoder dependency; current OpenSSL runtime cannot load it via `openssl pkey`.
- **Integration role:** Key mate for `server-cert2012.pem`; used to cover newer GOST signature/hash stack versus 2001 fixtures.
- **Risks:** Same private-key-in-repo handling risk; additional portability risk if test runners lack GOST-enabled providers.
- **Study notes:** Helpful for understanding mixed parameter encoding in GOST-2012 PKCS#8 (sign alg OID + explicit hash param OID).


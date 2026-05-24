# Research: sources/security/openssl/test/recipes/65-test_cmp_protect_data/GENM_protected_Ed.der

Source group: `group-027178-75053b2267aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/test/recipes/65-test_cmp_protect_data/EndEntity1.crt`
- **Purpose:** PEM leaf cert fixture (`CN=Client`) used in CMP protection/verification test data.
- **Important symbols/config:** Issuer `CN=Root CA`; serial `03`; validity `2017-11-08` to `2018-11-08`; RSA 2048 public key; signature algorithm `sha1WithRSAEncryption`.
- **Dependencies:** Chains directly to [`Root_CA.crt`].
- **Integration role:** Loaded by `cmp_protect_test`/`cmp_vfy_test` as part of chain/store behavior coverage (including non-target cert presence).
- **Risks:** Expired and SHA-1-signed; strictly test-only material.
- **Study notes:** Good sample for “direct root-issued EE cert” path.

### FILE: `sources/security/openssl/test/recipes/65-test_cmp_protect_data/EndEntity2.crt`
- **Purpose:** PEM leaf cert fixture (`CN=Client2`) used as the chain-building target.
- **Important symbols/config:** Issuer `CN=ZwischenCA`; serial `06`; validity `2017-11-08` to `2018-11-08`; RSA 2048 public key; cert signature `ecdsa-with-SHA384`; `Basic Constraints: CA:FALSE`.
- **Dependencies:** Chains via [`Intermediate_CA.crt`] to [`Root_CA.crt`].
- **Integration role:** In `cmp_protect_test`, expected chain checks use `EndEntity2 -> Intermediate` (optionally root).
- **Risks:** Mixed-key/signature style (RSA subject key + ECDSA signer) can confuse simplistic assumptions.
- **Study notes:** Useful fixture for heterogeneous algorithm-chain validation.

### FILE: `sources/security/openssl/test/recipes/65-test_cmp_protect_data/GENM_protected_Ed.der`
- **Purpose:** DER-encoded protected CMP message for Ed25519 signature-protection tests.
- **Important symbols/config:** PKIMessage `pvno=2`; sender/recipient both `CN=IETF Test Demo`; `messageTime=20230829082029Z`; `protectionAlg=ED25519`; includes senderKID/transaction-like nonces; body tag `[21]` (consistent with `genm` by CMP naming); protection BIT STRING present.
- **Dependencies:** Signature verifies against [`prot_Ed.pem`] key in `test_cmp_calc_protection_pkey_Ed`.
- **Integration role:** Loaded by `cmp_protect_test` to validate recomputation and signature verification of message protection.
- **Risks:** Binary fixture is opaque without ASN.1 tooling; brittle if algorithm/provider behavior changes.
- **Study notes:** Inspect with `openssl asn1parse -inform DER` to map header/protection fields.

### FILE: `sources/security/openssl/test/recipes/65-test_cmp_protect_data/IP_PBM.der`
- **Purpose:** DER CMP response fixture protected with PBM (password-based MAC).
- **Important symbols/config:** Header shows sender `C=FI,O=Insta Demo,CN=Insta Demo CA`, recipient `CN=test2`; `messageTime=20180206133113Z`; `protectionAlg=password based MAC`; PBM params include `salt` (16B), `owf=sha1`, `iterationCount=0x0400` (1024), `mac=hmac-sha1`; senderKID contains `3078`; protection BIT STRING present; extraCerts section present with embedded cert material.
- **Dependencies:** `cmp_protect_test` uses secret value `"insta"`; reference/value relation is documented in [`IP_PBM.txt`].
- **Integration role:** Used by PBMAC recalculation test (`test_cmp_calc_protection_pbmac`).
- **Risks:** Uses SHA-1-based PBM parameters and fixed low iteration count (legacy/interoperability fixture, not modern policy).
- **Study notes:** Strong example of CMP PBM header semantics (senderKID/reference + secret-based protection).

### FILE: `sources/security/openssl/test/recipes/65-test_cmp_protect_data/IP_PBM.txt`
- **Purpose:** Human hint for PBM fixture inputs.
- **Important symbols/config:** Contains `Reference#: 3078` and `Secret Value: insta` (serialized without newline separation).
- **Dependencies:** Aligns with `IP_PBM.der` senderKID/reference and secret used in test code.
- **Integration role:** Documentation aid for reproducing PBM-protected message generation/verification.
- **Risks:** Formatting ambiguity (`3078Secret`) may mislead parsers/scripts if treated as machine-readable.
- **Study notes:** Treat as note, not canonical parser input.

### FILE: `sources/security/openssl/test/recipes/65-test_cmp_protect_data/IR_protected.der`
- **Purpose:** DER initialization request (`ir`) fixture with signature-based protection.
- **Important symbols/config:** Header sender `O=openssl_cmp`; recipient is Siemens/PPKI CA DN; `messageTime=20180206114610Z`; `protectionAlg=sha256WithRSAEncryption`; body tag `[0]` (IR); protection BIT STRING present; extraCerts field exists but is an empty sequence.
- **Dependencies:** Signed with [`prot_RSA.pem`] (explicit in recipe comments).
- **Integration role:** Core input for RSA protection recalculation and `ossl_cmp_msg_protect` behavior tests.
- **Risks:** Fixture couples to exact encoding/signature behavior; ASN.1 changes can break byte-level comparisons.
- **Study notes:** Compare against `IR_unprotected.der` to isolate impact of protection fields.

### FILE: `sources/security/openssl/test/recipes/65-test_cmp_protect_data/IR_unprotected.der`
- **Purpose:** DER initialization request fixture without message protection.
- **Important symbols/config:** Similar IR body structure (tag `[0]`) and Siemens/PPKI DNs; has transaction/nonce-like OCTET fields; **no** PKIProtection field present.
- **Dependencies:** Used as base input for tests that add protection dynamically.
- **Integration role:** Exercises `OSSL_CMP_OPT_UNPROTECTED_SEND`, failure without key/secret, and protection injection paths.
- **Risks:** Easy to misread as malformed if protection absence is not expected.
- **Study notes:** Useful baseline for understanding CMP header/body vs protection layering.

### FILE: `sources/security/openssl/test/recipes/65-test_cmp_protect_data/Intermediate_CA.crt`
- **Purpose:** Intermediate CA cert fixture (`CN=ZwischenCA`).
- **Important symbols/config:** Issuer `CN=Root CA`; serial `05`; validity `2017-11-08` to `2018-11-08`; subject public key `id-ecPublicKey` (192-bit); certificate signature `sha512WithRSAEncryption`; `Basic Constraints: CA:TRUE`.
- **Dependencies:** Issues [`EndEntity2.crt`], anchored by [`Root_CA.crt`].
- **Integration role:** Required for positive chain-build cases and missing-intermediate negative case.
- **Risks:** Expired and test-only; mixed RSA-signing over EC subject key is intentional legacy coverage.
- **Study notes:** Demonstrates cross-algorithm CA issuance chain.

### FILE: `sources/security/openssl/test/recipes/65-test_cmp_protect_data/Root_CA.crt`
- **Purpose:** Root trust anchor fixture (`CN=Root CA`), self-signed.
- **Important symbols/config:** Issuer=Subject `CN=Root CA`; serial `01`; validity `2017-11-08` to `2018-11-08`; RSA 2048; signature `sha1WithRSAEncryption`; `Basic Constraints: CA:TRUE`.
- **Dependencies:** Parent for `EndEntity1` and `Intermediate_CA`.
- **Integration role:** Added to X509 store and used in chain-building/store tests (including self-issued filtering behavior).
- **Risks:** SHA-1 and expired; unsuitable for real trust use.
- **Study notes:** Canonical minimal root fixture for deterministic unit tests.

### FILE: `sources/security/openssl/test/recipes/65-test_cmp_protect_data/prot_Ed.pem`
- **Purpose:** Ed25519 private key fixture for CMP message signing verification tests.
- **Important symbols/config:** `ED25519 Private-Key`; contains 32-byte private scalar and derived public key.
- **Dependencies:** Matches `GENM_protected_Ed.der` protection algorithm/signature.
- **Integration role:** Loaded as `prot_Ed_key` in `cmp_protect_test` for EdDSA protection recalculation.
- **Risks:** Private key is in-repo by design; must remain test-scoped.
- **Study notes:** Good Ed25519 fixture for provider/libctx compatibility checks.

### FILE: `sources/security/openssl/test/recipes/65-test_cmp_protect_data/prot_RSA.pem`
- **Purpose:** RSA private key fixture used to verify/sign CMP protected messages.
- **Important symbols/config:** PKCS#1 RSA private key, 2048-bit, exponent `65537`.
- **Dependencies:** Signs `IR_protected.der`; public key matches [`server.pem`] (same SHA-256 SPKI hash).
- **Integration role:** Loaded as `prot_RSA_key` in `cmp_protect_test` for signature-based protection tests.
- **Risks:** Private key reuse across fixtures can hide configuration mistakes if tests assume distinct identities.
- **Study notes:** This key is intentionally shared with server fixture material.

### FILE: `sources/security/openssl/test/recipes/65-test_cmp_protect_data/server.crt`
- **Purpose:** Server cert fixture for certificate-based CMP message protection path.
- **Important symbols/config:** Self-signed `O=openssl_cmp`; serial `01`; validity `2017-12-20` to `2018-12-20`; RSA 2048; signature `sha1WithRSAEncryption`.
- **Dependencies:** Matches [`server.pem`] private key (modulus hash match).
- **Integration role:** Used with `OSSL_CMP_CTX_set1_cert(...)/set1_pkey(...)` in `test_MSG_protect_with_certificate_and_key`.
- **Risks:** Expired SHA-1 self-signed cert; only suitable for controlled tests.
- **Study notes:** Simple self-signed pairing fixture for cert+key protection mode.

### FILE: `sources/security/openssl/test/recipes/65-test_cmp_protect_data/server.pem`
- **Purpose:** RSA private key paired with `server.crt`; also effectively same key as `prot_RSA.pem`.
- **Important symbols/config:** PKCS#1 RSA private key, 2048-bit, exponent `65537`.
- **Dependencies:** Key matches both [`server.crt`] and [`prot_RSA.pem`] public component.
- **Integration role:** Enables certificate-based protection tests where both signer cert and private key are configured in CMP context.
- **Risks:** Shared-key reuse across roles can reduce test realism if identity separation matters.
- **Study notes:** Verify pairings quickly with modulus/SPKI hash comparisons.


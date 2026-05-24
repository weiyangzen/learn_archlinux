# Research: sources/security/openssl/test/recipes/65-test_cmp_vfy_data/IR_protected_2_extraCerts.der

Source group: `group-027180-aadf03c7f4a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `EndEntity1.crt`
- **Purpose:** Leaf cert used in CMP cert-path validation fixtures (`endentity1`).
- **Important symbols/config:** `CN=Client`, issuer `CN=Root CA`, serial `03`, RSA-2048, `sha1WithRSAEncryption`, validity `2017-11-08` to `2018-11-08`.
- **Dependencies/integration:** Loaded by `cmp_vfy_test.c`; added as untrusted intermediate input when validating `EndEntity2` chain.
- **Risks/study notes:** Expired + SHA-1 signature by design for regression testing; not production-grade profile.

## `EndEntity2.crt`
- **Purpose:** Target end-entity cert for path validation success/failure cases.
- **Important symbols/config:** `CN=Client2`, issuer `CN=ZwischenCA`, serial `06`, RSA-2048 key, cert signed `ecdsa-with-SHA384`, `CA:FALSE`.
- **Dependencies/integration:** `fixture->cert = endentity2` in path tests; expected to validate via `Intermediate_CA.crt` to `Root_CA.crt`.
- **Risks/study notes:** Mixed algorithms (RSA subject key, ECDSA signer) intentionally exercises verifier flexibility.

## `IP_waitingStatus_PBM.der`
- **Purpose:** CMP `IP` message protected with PBM (password-based MAC), used to test MAC verification.
- **Important symbols/config:** Header `senderKID`/`recipKID`, `transactionID=4787`, PBM params include salt + OWF `sha1` + MAC `hmac-sha1`, iteration count `0x0400` (1024). Tail includes status structure consistent with “waiting”.
- **Dependencies/integration:** Loaded as `ip_waiting_f`; validated by `test_validate_msg_mac_alg_protection_*`.
- **Risks/study notes:** Includes embedded cert material and legacy hash/MAC choices; fixture is deterministic and secret-coupled.

## `IP_waitingStatus_PBM.txt`
- **Purpose:** Human-readable companion for PBM fixture parameters.
- **Important symbols/config:** `Reference#: 4787`, `Secret Value: 9pp8-b35i-Xd3Q-udNR`.
- **Dependencies/integration:** Secret exactly matches `sec_1` byte array in `cmp_vfy_test.c`.
- **Risks/study notes:** Plaintext secret in repo is intentional for test reproducibility.

## `IR_protected.der`
- **Purpose:** Signed CMP `IR` request fixture for PoP and signature validation.
- **Important symbols/config:** Protected with signature algorithm `sha256WithRSAEncryption`; contains CRMF request with EC key (`prime256v1`) and KeyUsage/EKU extensions.
- **Dependencies/integration:** Used by `test_verify_popo`, message signature checks, expected-sender checks.
- **Risks/study notes:** Static nonces/IDs make it replayable (fine for tests, unsafe in real protocol traffic).

## `IR_protected_0_extraCerts.der`
- **Purpose:** Signed `IR` fixture with no top-level `extraCerts`.
- **Important symbols/config:** Sender `CN=test1`, recipient `O=client organization`, signature `sha256WithRSAEncryption`; includes SAN extension payload in request template.
- **Dependencies/integration:** Used by sender-cert resolution tests where cert is provided via trusted/untrusted stores, not from `extraCerts`.
- **Risks/study notes:** Validates fallback certificate discovery paths; absence of `extraCerts` is deliberate edge case.

## `IR_protected_2_extraCerts.der`
- **Purpose:** Signed `IR` fixture carrying two `extraCerts`.
- **Important symbols/config:** Same protected request core as 0-extra variant; trailing `extraCerts` sequence includes cert chain material (including `Insta Demo CA`).
- **Dependencies/integration:** Used by `test_validate_msg_signature_sender_cert_extracert`; test reads `msg->extraCerts[1]`.
- **Risks/study notes:** Relies on positional assumption (`index 1`) in test code; brittle if fixture order changes.

## `IR_rmprotection.der`
- **Purpose:** CMP message used to test behavior when protection is removed/ignored under callback policy.
- **Important symbols/config:** Header carries known `transactionID` and nonce values used by `test_msg_check_transaction_id` / `test_msg_check_recipient_nonce`.
- **Dependencies/integration:** Preloaded as `ir_rmprotection`, duplicated and checked via `ossl_cmp_msg_check_update`.
- **Risks/study notes:** Core for negative-path coverage of unprotected message handling policies.

## `IR_unprotected.der`
- **Purpose:** Unprotected CMP `IR` fixture for rejection-path tests.
- **Important symbols/config:** Contains IR body but lacks valid top-level protection; includes an empty/placeholder extraCerts sequence.
- **Dependencies/integration:** Loaded in `test_validate_msg_unprotected_request`, expected failure.
- **Risks/study notes:** Ensures verifier does not silently accept unprotected requests by default.

## `Intermediate_CA.crt`
- **Purpose:** Intermediate CA for the `Root_CA -> Intermediate_CA -> EndEntity2` chain.
- **Important symbols/config:** `CN=ZwischenCA`, issuer `CN=Root CA`, EC P-192 public key (`prime192v1`), `CA:TRUE`, signed `sha512WithRSAEncryption`.
- **Dependencies/integration:** Added as untrusted chain cert during `OSSL_CMP_validate_cert_path` tests.
- **Risks/study notes:** P-192 is obsolete-strength today; acceptable as historical test vector.

## `Root_CA.crt`
- **Purpose:** Trust anchor for cert-path tests.
- **Important symbols/config:** Self-signed `CN=Root CA`, serial `01`, RSA-2048, `CA:TRUE`, signature `sha1WithRSAEncryption`.
- **Dependencies/integration:** Added to trusted store in successful path test; replaced with wrong anchor in negative test.
- **Risks/study notes:** SHA-1 + expired validity intentionally exercise time/anchor failure paths.

## `chain.txt`
- **Purpose:** Documentation note of expected mini PKI hierarchy.
- **Important symbols/config:** `Root_CA` self-signed; `EndEntity1` directly under root; `Intermediate_CA` under root; `EndEntity2` under intermediate.
- **Dependencies/integration:** Not parsed by harness; serves as researcher/operator orientation.
- **Risks/study notes:** Keep in sync with actual cert issuers to avoid confusion.

## `client.crt`
- **Purpose:** Alternate cert used as incorrect signer in negative signature-validation tests.
- **Important symbols/config:** Self-issued `O=client organization`, RSA-2048, `sha1WithRSAEncryption`.
- **Dependencies/integration:** Passed as `clcert`; used in `test_validate_msg_signature_srvcert_wrong`.
- **Risks/study notes:** Name/issuer symmetry makes it useful to test wrong-cert acceptance resistance.

## `insta.cert.pem`
- **Purpose:** End-entity signer cert (`CN=test1`) for extraCerts/sender-cert discovery scenarios.
- **Important symbols/config:** Issuer `Insta Demo CA`, serial `0x06DA8928`, RSA-2048, `sha256WithRSAEncryption`, SAN includes DNS + IP entries, CRL DP and AIA LDAP URIs.
- **Dependencies/integration:** Loaded as `insta_cert`; trusted/untrusted/extraCerts permutations are tested.
- **Risks/study notes:** Expired and contains network URIs; verifier should not require live network fetch in tests.

## `insta.priv.pem`
- **Purpose:** Private key corresponding to `insta.cert.pem` (fixture signing key).
- **Important symbols/config:** RSA private key, 2048-bit, matches `insta.cert.pem` modulus.
- **Dependencies/integration:** Not consumed by `cmp_vfy_test`, but required for generating/maintaining related protected fixtures.
- **Risks/study notes:** Sensitive material intentionally committed for deterministic tests; must never be reused elsewhere.

## `insta_ca.cert.pem`
- **Purpose:** CA cert for the Insta test PKI used to validate `insta.cert.pem`.
- **Important symbols/config:** Self-signed `C=FI, O=Insta Demo, CN=Insta Demo CA`, `CA:TRUE, pathlen:0`, key usage certSign/crlSign, long validity ending `2025-12-31`.
- **Dependencies/integration:** Loaded as `instaca_cert`; added to trusted store in extraCerts sender-cert tests.
- **Risks/study notes:** Expired as of 2026; in tests this is controlled by explicit verification time settings.

## `server.crt`
- **Purpose:** Primary expected CMP server/signer cert for protected message validation.
- **Important symbols/config:** Self-issued `O=openssl_cmp`, RSA-2048, serial `01`, `sha1WithRSAEncryption`.
- **Dependencies/integration:** Loaded as `srvcert`; used for positive signature verification and expected-sender checks.
- **Risks/study notes:** Self-signed + SHA-1 is test-only; validates code paths for direct trusted signer handling.

## `server.key`
- **Purpose:** Private key matching `server.crt` for fixture generation/signing workflows.
- **Important symbols/config:** RSA 2048-bit private key; modulus matches `server.crt`.
- **Dependencies/integration:** Not directly loaded by `cmp_vfy_test`, but paired with `server.crt` in related CMP protection recipe workflows.
- **Risks/study notes:** Committed private key is acceptable only because this is non-production test data.


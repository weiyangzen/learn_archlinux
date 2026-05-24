# Research: sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ecdsa_sk_webauthn.pub

Source group: `group-004309-f98eb7dfbc78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ecdsa`
- **Purpose:** Test private key fixture for classic ECDSA signing path.
- **Important symbols/config:** PEM EC key (`BEGIN EC PRIVATE KEY`), likely NIST P-256.
- **Dependencies:** Paired with `ecdsa.pub`, `ecdsa.sig`, `signed-data`, `namespace`.
- **Integration role:** Input to unit tests that generate/validate SSHSIG using non-SK ECDSA.
- **Risks:** Real private material in-tree (test-only); accidental reuse outside tests would be insecure.
- **Study notes:** Compare public key derivation against `ecdsa.pub` to validate fixture consistency.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ecdsa.pub`
- **Purpose:** Public key counterpart for ECDSA test vector.
- **Important symbols/config:** `ecdsa-sha2-nistp256` key type, comment `ECDSA test`.
- **Dependencies:** Matches `ecdsa` private key and `ecdsa.sig` signer identity.
- **Integration role:** Verification key for ECDSA SSHSIG tests.
- **Risks:** Key-type string must match parser expectations exactly.
- **Study notes:** Useful baseline for key parsing/serialization tests.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ecdsa.sig`
- **Purpose:** Precomputed SSH signature fixture for ECDSA.
- **Important symbols/config:** `BEGIN SSH SIGNATURE`; encoded metadata includes namespace and hash algorithm.
- **Dependencies:** Verifies against `ecdsa.pub` over `signed-data` with `namespace`.
- **Integration role:** Golden vector for deterministic verify-path tests.
- **Risks:** Fragile to whitespace/newline mutations in armored block.
- **Study notes:** Good sample for SSHSIG envelope decoding tests.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ecdsa_sk`
- **Purpose:** Security-key (FIDO/U2F-style) ECDSA private key fixture.
- **Important symbols/config:** OpenSSH private-key container; `sk-ecdsa-sha2-nistp256@openssh.com`; embedded app string appears as `ssh:`.
- **Dependencies:** Pairs with `ecdsa_sk.pub` and `ecdsa_sk.sig`.
- **Integration role:** Exercises SK-specific signing/verification metadata handling.
- **Risks:** SK key format is more complex; parser bugs often surface here.
- **Study notes:** Contrast with plain `ecdsa` fixture to isolate SK extensions.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ecdsa_sk.pub`
- **Purpose:** Public key for ECDSA security-key test case.
- **Important symbols/config:** `sk-ecdsa-sha2-nistp256@openssh.com`; comment `ECDSA-SK test key`.
- **Dependencies:** Matches `ecdsa_sk` and `ecdsa_sk.sig`.
- **Integration role:** Verify-side identity for SK ECDSA vectors.
- **Risks:** Application string and SK key blob fields must remain intact.
- **Study notes:** Use to validate SK key-type dispatch in code paths.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ecdsa_sk.sig`
- **Purpose:** SSHSIG fixture produced by ECDSA-SK key.
- **Important symbols/config:** Armored SSHSIG; includes SK algorithm identifier and namespace/hash metadata.
- **Dependencies:** Verified with `ecdsa_sk.pub` against `signed-data` + `namespace`.
- **Integration role:** Golden verify test for SK ECDSA signatures.
- **Risks:** Binary payload includes SK-specific fields; decoding regressions likely if format assumptions change.
- **Study notes:** Check that verifier enforces SK algorithm type, not plain ECDSA type.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ecdsa_sk_webauthn.pub`
- **Purpose:** WebAuthn-flavored SK ECDSA public key fixture.
- **Important symbols/config:** `sk-ecdsa-sha2-nistp256@openssh.com`; encoded relying-party marker (`mindrot.org`).
- **Dependencies:** Used with `ecdsa_sk_webauthn.sig`.
- **Integration role:** Tests WebAuthn-origin-aware key/signature handling.
- **Risks:** RP/origin binding semantics are easy to mishandle in verification logic.
- **Study notes:** Distinct from generic SK fixtures because of WebAuthn metadata expectations.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ecdsa_sk_webauthn.sig`
- **Purpose:** WebAuthn-attested SSHSIG fixture.
- **Important symbols/config:** Signature packet includes WebAuthn-specific algorithm label and embedded client/origin JSON (contains `https://www.mindrot.org`).
- **Dependencies:** Must be validated with `ecdsa_sk_webauthn.pub`, `signed-data`, `namespace`.
- **Integration role:** Coverage for WebAuthn extension parsing and origin/RP checks.
- **Risks:** Complex structured payload increases parser/security regression surface.
- **Study notes:** High-value sample for negative tests (origin mismatch, malformed client data).

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ed25519`
- **Purpose:** Ed25519 private key test fixture.
- **Important symbols/config:** OpenSSH private key (`ssh-ed25519`).
- **Dependencies:** Pairs with `ed25519.pub`/`ed25519.sig`.
- **Integration role:** Baseline modern-curve signing test vector.
- **Risks:** Private key is intentionally public in repo; ensure test-only usage.
- **Study notes:** Useful for comparing deterministic behavior versus RSA/ECDSA vectors.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ed25519.pub`
- **Purpose:** Public key for Ed25519 fixture.
- **Important symbols/config:** `ssh-ed25519` key type, comment `ED25519 test key`.
- **Dependencies:** Matches `ed25519` and `ed25519.sig`.
- **Integration role:** Verification input for Ed25519 SSHSIG tests.
- **Risks:** Key-type mismatch would silently redirect code path coverage.
- **Study notes:** Good minimal key format sample.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ed25519.sig`
- **Purpose:** Precomputed Ed25519 SSHSIG fixture.
- **Important symbols/config:** Armored SSH signature containing namespace/hash metadata.
- **Dependencies:** Verify with `ed25519.pub` + `signed-data` + `namespace`.
- **Integration role:** Golden test for Ed25519 verify pipeline.
- **Risks:** Line-wrapping/armor corruption can break tests unrelated to crypto logic.
- **Study notes:** Good reference for expected envelope shape with non-SK Ed25519.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ed25519_sk`
- **Purpose:** Ed25519 security-key private key fixture.
- **Important symbols/config:** `sk-ssh-ed25519@openssh.com` inside OpenSSH key format; includes app marker (`ssh:`).
- **Dependencies:** Pairs with `ed25519_sk.pub` and `ed25519_sk.sig`.
- **Integration role:** Exercises SK Ed25519 signing metadata and parser paths.
- **Risks:** SK internals are format-sensitive; mutation can create hard-to-debug failures.
- **Study notes:** Compare with `ed25519` fixture to isolate SK-only behavior.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ed25519_sk.pub`
- **Purpose:** Public key for Ed25519-SK fixture.
- **Important symbols/config:** `sk-ssh-ed25519@openssh.com`; comment `ED25519-SK test key`.
- **Dependencies:** Must correspond to `ed25519_sk`/`ed25519_sk.sig`.
- **Integration role:** Verify identity for SK Ed25519 tests.
- **Risks:** Wrong SK subtype could bypass intended test coverage.
- **Study notes:** Validates algorithm dispatch for SK Ed25519 code paths.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/ed25519_sk.sig`
- **Purpose:** SSHSIG fixture generated with Ed25519-SK key.
- **Important symbols/config:** Armored packet with SK algorithm + namespace/hash metadata.
- **Dependencies:** Uses `ed25519_sk.pub`, `signed-data`, `namespace`.
- **Integration role:** Golden vector for SK Ed25519 verify logic.
- **Risks:** Parser may confuse SK/non-SK algorithm identifiers if checks are weak.
- **Study notes:** Good candidate for strict type-check regression tests.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/namespace`
- **Purpose:** Namespace fixture for SSHSIG domain separation.
- **Important symbols/config:** Literal value `unittest`.
- **Dependencies:** Referenced by all `.sig` verification tests in this directory.
- **Integration role:** Ensures signatures are validated under correct namespace.
- **Risks:** Namespace drift causes false negatives/positives in verification.
- **Study notes:** Critical to test namespace mismatch rejection behavior.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/rsa`
- **Purpose:** RSA private key fixture for SSHSIG tests.
- **Important symbols/config:** PEM RSA private key (large modulus; modern tests often verify `rsa-sha2-*` behavior).
- **Dependencies:** Pairs with `rsa.pub` and `rsa.sig`.
- **Integration role:** Covers RSA signing/verification path distinct from curve-based keys.
- **Risks:** Legacy RSA handling is historically brittle (padding/hash negotiation).
- **Study notes:** Useful for testing algorithm-policy handling (`ssh-rsa` key vs `rsa-sha2-*` signature).

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/rsa.pub`
- **Purpose:** Public key for RSA fixture.
- **Important symbols/config:** `ssh-rsa` key type, comment `RSA test`.
- **Dependencies:** Verifier key for `rsa.sig`.
- **Integration role:** Exercises RSA public key parsing and verify path selection.
- **Risks:** Confusion between key type and actual signature algorithm can cause regressions.
- **Study notes:** Pair with signature metadata to confirm `rsa-sha2-512` usage.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/rsa.sig`
- **Purpose:** Precomputed RSA SSHSIG fixture.
- **Important symbols/config:** Armored SSHSIG; encoded algorithm field includes `rsa-sha2-512`; namespace/hash present.
- **Dependencies:** Validates against `rsa.pub`, `signed-data`, `namespace`.
- **Integration role:** Golden vector for RSA SHA-2 signature verification.
- **Risks:** If verifier incorrectly allows deprecated `ssh-rsa` semantics, test intent can be weakened.
- **Study notes:** Good artifact for asserting strict RSA-SHA2 enforcement.

### FILE: `sources/base-system/openssh-portable/regress/unittests/sshsig/testdata/signed-data`
- **Purpose:** Canonical message payload for all provided signatures.
- **Important symbols/config:** Plaintext: `This is a test, this is only a test`.
- **Dependencies:** Consumed with each `.sig` and matching public key.
- **Integration role:** Stable data input enabling cross-algorithm comparison.
- **Risks:** Any byte-level change (including newline changes) invalidates all signature fixtures.
- **Study notes:** Preserve exact file bytes when porting tests across platforms.


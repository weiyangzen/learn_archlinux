# Research: sources/security/openssl/test/recipes/04-test_pem_read_depr_data/rsaprivatekey.pem

Source group: `group-027129-f3db16941299`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `dhparams.pem`
- **Purpose:** Test fixture containing classic finite-field Diffie-Hellman domain parameters in PEM form.
- **Important symbols/config:** PEM label `BEGIN DH PARAMETERS` / `END DH PARAMETERS`; DER payload likely includes prime `p` and generator `g`.
- **Dependencies:** OpenSSL PEM/ASN.1 parameter decoding for DH params.
- **Integration role:** Provides legacy DH parameter input for deprecated PEM-read test paths in `04-test_pem_read_depr_data`.
- **Risks:** Test data uses finite-field DH (legacy in many modern deployments); can normalize deprecated usage if reused outside tests.
- **Study notes:** Compare behavior vs `x942params.pem` to validate parser distinction between generic DH and X9.42 DH types.

## `dsaparams.pem`
- **Purpose:** DSA domain-parameter fixture for parser compatibility tests.
- **Important symbols/config:** PEM label `BEGIN DSA PARAMETERS`; payload should encode DSA `p`, `q`, `g`.
- **Dependencies:** DSA parameter decoding support in OpenSSL’s legacy/PEM stack.
- **Integration role:** Baseline parameter file used to validate deprecated DSA PEM reading.
- **Risks:** DSA is deprecated/legacy in many policy baselines; risk is mostly accidental reuse outside test scope.
- **Study notes:** Check that these parameters align with the DSA keypair files (`dsaprivatekey.pem`, `dsapublickey.pem`).

## `dsaprivatekey.pem`
- **Purpose:** DSA private key fixture for deprecated key-read paths.
- **Important symbols/config:** PEM label `BEGIN PRIVATE KEY` indicates PKCS#8 wrapper (algorithm-specific key inside).
- **Dependencies:** PKCS#8 + DSA key decode through OpenSSL key loaders.
- **Integration role:** Private-key input to validate legacy PEM read success for DSA material.
- **Risks:** Contains an unencrypted private key (acceptable for tests, unsafe for production reuse).
- **Study notes:** Confirm key domain parameters match `dsaparams.pem`; pair with `dsapublickey.pem` for consistency checks.

## `dsapublickey.pem`
- **Purpose:** DSA public key fixture for deprecated public-key PEM read tests.
- **Important symbols/config:** PEM label `BEGIN PUBLIC KEY` (SubjectPublicKeyInfo format).
- **Dependencies:** SPKI parsing and DSA key reconstruction in OpenSSL.
- **Integration role:** Companion to `dsaprivatekey.pem` for round-trip/consistency testing in legacy code paths.
- **Risks:** DSA algorithm coverage is legacy-focused and may not reflect modern default provider behavior.
- **Study notes:** Public key appears parameter-bound (DSA params embedded in SPKI algorithm fields), useful for validation without separate param file at load time.

## `rsaprivatekey.pem`
- **Purpose:** RSA private key fixture for deprecated PEM private-key read APIs.
- **Important symbols/config:** `BEGIN PRIVATE KEY` (PKCS#8, unencrypted); modulus size appears test-scale (likely 2048-bit class).
- **Dependencies:** PKCS#8 parser and RSA key import routines.
- **Integration role:** Positive test input for legacy PEM read behavior with RSA material.
- **Risks:** Plaintext private key in repo (test-only); accidental operational reuse would be a security issue.
- **Study notes:** Validate correspondence with `rsapublickey.pem` modulus/exponent during test assertions.

## `rsapublickey.pem`
- **Purpose:** RSA public key fixture for deprecated PEM public-key reading.
- **Important symbols/config:** `BEGIN PUBLIC KEY` (SPKI format), expected RSA algorithm OID with modulus/exponent.
- **Dependencies:** SPKI decode and RSA public-key construction.
- **Integration role:** Public counterpart to `rsaprivatekey.pem` in legacy parser test matrix.
- **Risks:** Minimal direct risk; main concern is misunderstanding this as production-trustable key material.
- **Study notes:** Useful control sample since RSA PEM parsing is typically the most widely exercised path.

## `x942params.pem`
- **Purpose:** X9.42-formatted DH parameter fixture (DH with X9.42-specific structure).
- **Important symbols/config:** PEM label `BEGIN X9.42 DH PARAMETERS`; distinct from generic `DH PARAMETERS`.
- **Dependencies:** OpenSSL support for X9.42 DH parameter decoding and type dispatch.
- **Integration role:** Ensures deprecated PEM readers correctly handle alternate DH parameter encodings/types.
- **Risks:** Legacy finite-field DH ecosystem; potential confusion with generic DH if type handling is weak.
- **Study notes:** Critical for negative/positive differentiation tests: same family (DH) but different PEM object label and ASN.1 schema.


# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ecdsa_rfc6979.txt

Source group: `group-027168-0012f705d353`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ecdsa_rfc6979.txt`

- **Purpose:** Data-driven EVP tests for deterministic ECDSA (RFC 6979) across many EC curves (NIST prime + binary K/B families), digests (SHA1/224/256/384/512), and messages (`"sample"`, `"test"`).
- **Important symbols/config:** `PrivateKey`/`PublicKey`/`PrivPubKeyPair`, `DigestSign`, `DigestVerify`, `NonceType = deterministic`, `FIPSversion` gates, `Availablein = default`, and negative checks using `Result = VERIFY_ERROR`.
- **Dependencies:** OpenSSL EVP PKEY test harness parser; EC key support; deterministic nonce implementation; provider selection (`default`, FIPS behavior via `FIPSversion`).
- **Integration role:** Regression oracle for exact signature determinism and verification behavior; confirms algorithm/provider consistency and rejects minimally altered signatures.
- **Risks:** Very large golden-vector surface is brittle to formatting/parser changes; failures can be noisy and hard to localize; FIPS-version-gated expectations can drift with policy/provider updates.
- **Study notes:** Pattern is mostly “valid sign + valid verify + one-byte-mutated signature fails”; many SHA2 cases are gated at `FIPSversion >= 3.6.0`, while SHA1 coverage remains present for non-approval/legacy behavior validation.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ecdsa_sigalg.txt`

- **Purpose:** Tests ECDSA through signature-algorithm names (`ECDSA-SHA*`) rather than low-level digest/sign primitives, including strict input sizing and encoding validity checks.
- **Important symbols/config:** `Verify`, `Verify-Message-Public`, `Sign`, `Sign-Message`, `Securitycheck`, `Unapproved`, `CtrlInit`, `Result` values (`VERIFY_ERROR`, `KEYOP_ERROR`, `KEYOP_INIT_ERROR`, `KEYOP_MISMATCH`), and `Availablein = fips`.
- **Dependencies:** EVP signature algorithm fetch/dispatch, FIPS provider policy checks, DER signature parsing strictness, curve/digest policy enforcement.
- **Integration role:** Bridges compliance/policy logic with high-level API behavior (digest length checks, explicit-vs-named curve handling, SHA1 restrictions, indicator callback paths).
- **Risks:** Policy expectations are version-sensitive (`FIPSversion >= 3.4.0`); semantic differences between “message” and pre-digested operations can cause subtle regressions.
- **Study notes:** File explicitly validates both approved and unapproved flows (with `Unapproved=1` and control overrides), not only pure crypto correctness.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ecx.txt`

- **Purpose:** Broad ECX/EdDSA coverage: X25519/X448 key agreement, Ed25519/Ed448 one-shot signing/verification, raw-key import paths, RFC/Wycheproof vectors, and mismatch/error behavior.
- **Important symbols/config:** `Derive`, `PeerKey`, `SharedSecret`, `OneShotDigestSign/Verify = NULL`, `PrivateKeyRaw`/`PublicKeyRaw`, `Ctrl = instance:*`, `Ctrl = hexcontext-string:*`, `Unapproved`, keypair mismatch expectations.
- **Dependencies:** ECX keymgmt (X25519/X448), EdDSA implementations (Ed25519/Ed448 plus ctx/ph variants), one-shot EVP paths, FIPS indicator behavior.
- **Integration role:** Core interoperability + robustness suite for modern curve primitives, including canonical/non-canonical public key cases and malleability rejection.
- **Risks:** Extremely long vectors and many fixtures increase maintenance cost; parser/input-format mistakes are easy; mixed provider/FIPS semantics can produce environment-specific failures.
- **Study notes:** Distinguishes unsupported operation errors (e.g., sign/verify with X25519/X448) from crypto-failure errors; includes both RFC8032 vectors and adversarial edge vectors.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ecx_kem.txt`

- **Purpose:** Dedicated ECX KEM tests (newer file, 2025) for X25519 and X448 encapsulation/decapsulation with deterministic test inputs.
- **Important symbols/config:** `Kem`, `EncodedPublicKey`, `EncodedPrivateKey`, `Entropy` (for deterministic encapsulation), `Ciphertext`, `Input` (for decapsulation), `Output` (shared secret), `Security-Category = 0`.
- **Dependencies:** EVP KEM framework support for ECX KEM modes, deterministic entropy injection path, encoding/decoding of ECX keys.
- **Integration role:** Verifies KEM API correctness end-to-end (encap and decap) and cross-checks shared-secret agreement.
- **Risks:** New API surface likely sensitive to provider/backend evolution; deterministic entropy behavior must remain stable for reproducible vectors.
- **Study notes:** Security category is explicitly asserted (`0`), indicating the test also checks metadata/policy reporting, not only bytes.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ecx_sigalg.txt`

- **Purpose:** Signature-algorithm interface tests for Ed25519/Ed448 families (including `ctx` and `ph` variants), mirroring RFC vectors via `Sign-Message`/`Verify-Message-Public`.
- **Important symbols/config:** Algorithm names (`ED25519`, `ED448`, `Ed25519ctx`, `Ed25519ph`, `Ed448ph`), `Ctrl` for `instance` and `hexcontext-string`, `FIPSversion` gates, `Security-Category = 0` checks (>=3.6.0), and expected init/op errors.
- **Dependencies:** EVP signature-algorithm fetch by name, control-plane handling for instance/context/prehash modes, FIPS policy/version handling.
- **Integration role:** Validates that high-level sigalg names and controls map correctly to the same cryptographic behavior already covered in lower-level ECX tests.
- **Risks:** Case variations in algorithm tokens (e.g., `ED25519` vs `Ed25519`) rely on parser/fetch normalization; control-misconfiguration paths are easy regression points.
- **Study notes:** Includes explicit equivalence tests between message-sign and prehashed-sign flows, plus negative tests when required instance controls are omitted.


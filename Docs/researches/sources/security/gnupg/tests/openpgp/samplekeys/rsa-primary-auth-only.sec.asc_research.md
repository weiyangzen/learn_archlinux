# Research: sources/security/gnupg/tests/openpgp/samplekeys/rsa-primary-auth-only.sec.asc

Source group: `group-026502-cf789075b1e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `E657FB607BB4F21C90BB6651BC067AF28BC90111.asc`
- **Purpose:** Public OpenPGP fixture key with multiple subkeys; used for subkey/binding parsing paths.
- **Important symbols/config:** Fingerprint is in filename; armored `PGP PUBLIC KEY BLOCK`; appears to include several key packets/signatures.
- **Dependencies/integration:** Consumed by GnuPG OpenPGP test loaders; also referenced by `pgp-desktop-skr.asc` note for concatenation-based test data.
- **Risks/study notes:** Large multi-packet fixture can mask which packet triggers failures; pair with packet dump tools when isolating regressions.

### `README`
- **Purpose:** Index and semantics for all sample fixtures in this directory.
- **Important symbols/config:** Declares passphrases (`"a"`, `"ecc"`, `"abc"`), special properties (no creation time, missing binding sigs, keyid collision, v5, PQC combos), and cross-file construction instructions.
- **Dependencies/integration:** Primary metadata source for tests and researchers; links public/private fixture pairing (`../privkeys`) and intended usage.
- **Risks/study notes:** Must be treated as authoritative context; many files are opaque without these notes.

### `authenticate-only.pub.asc`
- **Purpose:** Public key fixture for authentication-only usage behavior.
- **Important symbols/config:** UID `authenticate-only@example.org`; OpenPGP armored public key; includes usage metadata in signatures/subpackets.
- **Dependencies/integration:** Used to validate key-usage enforcement (auth vs sign/encrypt) in OpenPGP operations.
- **Risks/study notes:** Easy to mis-test if tooling ignores usage flags and falls back to “any key can sign/auth”.

### `authenticate-only.sec.asc`
- **Purpose:** Secret-key counterpart for auth-only tests.
- **Important symbols/config:** Same identity as `.pub`; armored private block with protected secret MPIs (encrypted secret-key material).
- **Dependencies/integration:** Enables end-to-end tests where secret material is required (agent/import/unlock/sign/auth flows).
- **Risks/study notes:** Secret fixture handling should avoid accidental export/logging; passphrase policy is not stated in-file.

### `dda252ebb8ebe1af-1.asc`
- **Purpose:** First RSA-4096 collision test key.
- **Important symbols/config:** Named per keyid; public-only armored block.
- **Dependencies/integration:** Paired with `-2.asc` to test long keyid collision handling.
- **Risks/study notes:** Collision fixtures are critical for verifying full-fingerprint selection and anti-spoofing behavior.

### `dda252ebb8ebe1af-2.asc`
- **Purpose:** Second RSA-4096 key intentionally colliding on long keyid.
- **Important symbols/config:** README explicitly marks long-keyid collision with `-1.asc`.
- **Dependencies/integration:** Used in key lookup/resolution tests (ambiguous keyid queries).
- **Risks/study notes:** Any code path keyed by short/long keyid instead of fingerprint is high risk.

### `e2e-p256-1-clr.asc`
- **Purpose:** Google End-to-End-derived P-256 private key fixture, unprotected.
- **Important symbols/config:** Creation date `1970-01-01`; nistp256 primary/subkey; explicit note “Not protected”.
- **Dependencies/integration:** Useful for import/decrypt/sign tests without passphrase prompts.
- **Risks/study notes:** Contains plaintext secret material; odd epoch timestamp tests timestamp edge handling.

### `e2e-p256-1-prt.asc`
- **Purpose:** Protected version of the same Google End-to-End P-256 fixture.
- **Important symbols/config:** Same key identity as `-clr`; explicit passphrase `"a"`.
- **Dependencies/integration:** Exercises passphrase-based secret-key unlocking in compatibility flows.
- **Risks/study notes:** Very weak passphrase by design; ensure tests don’t normalize weak security assumptions.

### `ecc-sample-1-pub.asc`
- **Purpose:** Early ECC interoperability sample (GnuPG ECC branch).
- **Important symbols/config:** ECDSA primary `0xBAA59D9C`, ECDH subkey `0x4089AB73`; KDF uses SHA-256 + AES-128.
- **Dependencies/integration:** Validates ECC packet/curve/KDF handling for legacy ECC-generated keys.
- **Risks/study notes:** Historical generation tooling may produce packet styles different from current defaults.

### `ecc-sample-1-sec.asc`
- **Purpose:** Secret-key counterpart of ECC sample 1.
- **Important symbols/config:** Same key IDs as pub sample; passphrase `"ecc"`.
- **Dependencies/integration:** Tests ECC secret-key decrypt/unlock with legacy format metadata.
- **Risks/study notes:** Legacy protected-secret encoding can expose parser assumptions.

### `ecc-sample-2-pub.asc`
- **Purpose:** NIST P-384 ECC public sample.
- **Important symbols/config:** ECDSA primary `0x098033880F54719F`; ECDH subkey `0xAA8B938F9A201946`; SHA-384 + AES-256 KDF.
- **Dependencies/integration:** Covers higher-strength ECC curve/KDF preference handling.
- **Risks/study notes:** Includes PGP Command Line origin; interoperability quirks are plausible.

### `ecc-sample-2-sec.asc`
- **Purpose:** Secret-key version of ECC P-384 sample.
- **Important symbols/config:** Passphrase `"ecc"`; README notes missing binding signatures for this file.
- **Dependencies/integration:** Useful for negative/robustness cases around incomplete secret keyblocks.
- **Risks/study notes:** Missing binding signatures should trigger careful validation logic, not crashes.

### `ecc-sample-3-pub.asc`
- **Purpose:** NIST P-521 ECC public sample.
- **Important symbols/config:** ECDSA primary `0x6B4184E145AF2FFE`; ECDH subkey `0x07EAAA48A81C4838`; SHA-512 + AES-256 KDF.
- **Dependencies/integration:** Extends ECC coverage to P-521 packet sizes and parameters.
- **Risks/study notes:** Large curve parameters can expose buffer/serialization edge bugs.

### `ecc-sample-3-sec.asc`
- **Purpose:** Secret-key counterpart for P-521 sample.
- **Important symbols/config:** Passphrase `"ecc"`; README notes missing binding signatures here too.
- **Dependencies/integration:** Secret ECC import/unlock + malformed/incomplete binding handling.
- **Risks/study notes:** Combine with strict signature verification tests to avoid silent acceptance issues.

### `ed25519-cv25519-sample-1.asc`
- **Purpose:** Modern Ed25519+CV25519 public sample key.
- **Important symbols/config:** Primary `[SC]`, subkey `[E]`, explicit fingerprints/keygrips.
- **Dependencies/integration:** Covers modern curve suites and keygrip-based secret key mapping.
- **Risks/study notes:** Good baseline for current OpenPGP defaults; validate both signing and ECDH subkey usage paths.

### `ed25519-cv25519-sample-2.asc`
- **Purpose:** Second Ed25519+CV25519 sample with newer timestamp/identity.
- **Important symbols/config:** Different fingerprint/keygrips and UID (`mahsa.amini@example.net`).
- **Dependencies/integration:** Ensures tests don’t overfit one key layout or one creation era.
- **Risks/study notes:** Helpful for deterministic multi-key selection tests.

### `eddsa-sample-1-pub.asc`
- **Purpose:** Early EdDSA OpenPGP draft sample public key.
- **Important symbols/config:** ed25519 key `97965A9A`; fingerprint/keygrip provided in header.
- **Dependencies/integration:** Regression coverage for draft-era EdDSA packet interpretations.
- **Risks/study notes:** Draft-era fixtures may differ from final RFC conventions.

### `eddsa-sample-1-sec.asc`
- **Purpose:** Secret counterpart for draft EdDSA sample.
- **Important symbols/config:** Passphrase `"abc"` explicitly documented.
- **Dependencies/integration:** Verifies protected EdDSA secret-key handling and unlock.
- **Risks/study notes:** Keep passphrase assumptions test-local; avoid leaking secret fixture material in logs.

### `issue2346.gpg`
- **Purpose:** Bug reproducer fixture for issue 2346.
- **Important symbols/config:** Armored private key block with multiple packets; likely crafted around parser/validation edge.
- **Dependencies/integration:** Used in regression tests to prevent reintroduction of issue-specific failures.
- **Risks/study notes:** Treat as “known-problematic” input; ideal for fuzz-adjacent parser robustness checks.

### `no-creation-time.gpg`
- **Purpose:** Binary key fixture with zero creation time edge case.
- **Important symbols/config:** Non-armored binary data; README labels this as “key with a zero creation time”.
- **Dependencies/integration:** Tests timestamp decoding/normalization when creation time is absent/zero.
- **Risks/study notes:** Binary fixture is hard to inspect manually; use packet dump tooling for debugging.

### `pgp-desktop-skr.asc`
- **Purpose:** Secret keyblock emulating PGP Desktop export without UID/subkey binding signatures.
- **Important symbols/config:** Header claims PGP Desktop style; README explains concatenation with `E657...asc` to form composite sample.
- **Dependencies/integration:** Validates import behavior for non-standard real-world export formats.
- **Risks/study notes:** Missing signatures are intentional; parser must degrade gracefully while preserving security checks.

### `pqc-sample-1.key.asc`
- **Purpose:** PQC public key sample (README: `ky768_cv25519`).
- **Important symbols/config:** Public armored block; paired private part exists under `../privkeys`.
- **Dependencies/integration:** Exercises post-quantum hybrid key packet support.
- **Risks/study notes:** Large packet sizes and novel algorithm IDs are likely breakpoints.

### `pqc-sample-2.key.asc`
- **Purpose:** PQC public key sample (README: `ky1024_cv448`).
- **Important symbols/config:** Public-only fixture with private counterpart externalized.
- **Dependencies/integration:** Adds cv448 hybrid coverage in PQC tests.
- **Risks/study notes:** Algorithm negotiation and preference handling are key study points.

### `pqc-sample-3.key.asc`
- **Purpose:** PQC public key sample (README: `ky768_bp256`).
- **Important symbols/config:** Public fixture; intended with private material in `../privkeys`.
- **Dependencies/integration:** Broadens hybrid matrix to Brainpool pairing.
- **Risks/study notes:** Ensure curve/PQC combo parsing doesn’t assume only cv25519/cv448 hybrids.

### `pqc-sample-4.key.asc`
- **Purpose:** PQC public key sample (README: `ky1024_bp384`).
- **Important symbols/config:** Very large armored payload, indicating heavy hybrid key material.
- **Dependencies/integration:** Stress case for import, key listing, and packet-size-safe processing.
- **Risks/study notes:** Good candidate for performance/memory regression checks.

### `pqc-sample-5.key.asc`
- **Purpose:** Additional PQC public key sample (README: also `ky1024_bp384`).
- **Important symbols/config:** Distinct key instance from sample 4 despite same algorithm family.
- **Dependencies/integration:** Verifies behavior across multiple keys within same PQC algorithm class.
- **Risks/study notes:** Useful to detect accidental key-specific assumptions in parser/selection code.

### `rsa-primary-auth-only.pub.asc`
- **Purpose:** RSA primary key constrained to cert/auth usage.
- **Important symbols/config:** Usage `[CA]`, no encryption subkey; UID is `ssh://host.example.net`.
- **Dependencies/integration:** Tests usage-policy enforcement and SSH-like identity UIDs.
- **Risks/study notes:** Ambiguous interpretation of `[CA]` across tooling can cause behavior drift.

### `rsa-primary-auth-only.sec.asc`
- **Purpose:** Secret counterpart of RSA primary-auth-only fixture.
- **Important symbols/config:** Header says no passphrase (“Passprase: none” typo retained in file).
- **Dependencies/integration:** Enables direct secret-key operations while validating auth-only policy.
- **Risks/study notes:** Unprotected secret key should remain test-only; audit accidental distribution paths.

### `rsa-rsa-sample-1.asc`
- **Purpose:** Classic RSA primary + RSA encryption subkey sample.
- **Important symbols/config:** Primary `[SC]`, subkey `[E]`; fingerprints/keygrips listed.
- **Dependencies/integration:** Baseline fixture for mainstream RSA OpenPGP workflows.
- **Risks/study notes:** Useful control sample when comparing ECC/EdDSA/PQC behavior.

### `silent-running.asc`
- **Purpose:** Collection of multiple secret keys in one armored block, reportedly no passphrases.
- **Important symbols/config:** Contains several UIDs/keys concatenated; mixed key types visible from packet patterns.
- **Dependencies/integration:** Exercises bulk import/list/selection logic and multi-secret keyring handling.
- **Risks/study notes:** Multi-key fixture can hide ordering/state bugs; test deterministic selection explicitly.

### `ssh-dsa.key`
- **Purpose:** Standalone OpenSSH-format DSA private key fixture.
- **Important symbols/config:** PEM `BEGIN DSA PRIVATE KEY`.
- **Dependencies/integration:** Used for SSH key import/conversion tests in GnuPG tooling paths.
- **Risks/study notes:** DSA is legacy/deprecated in many contexts; ensure tests treat it as compatibility only.

### `ssh-ecdsa.key`
- **Purpose:** OpenSSH ECDSA private key fixture.
- **Important symbols/config:** PEM `BEGIN EC PRIVATE KEY`; compact EC key encoding.
- **Dependencies/integration:** Validates EC SSH import and curve handling in non-OpenPGP input paths.
- **Risks/study notes:** EC parsing differences between OpenSSH/OpenSSL formats can cause subtle failures.

### `ssh-ed25519.key`
- **Purpose:** OpenSSH new-format Ed25519 private key fixture.
- **Important symbols/config:** `BEGIN OPENSSH PRIVATE KEY` (proprietary binary envelope in base64).
- **Dependencies/integration:** Tests modern SSH private key parser support.
- **Risks/study notes:** Format differs strongly from PEM PKCS#1/SEC1; decoder branch coverage is essential.

### `ssh-rsa.key`
- **Purpose:** OpenSSH/PEM RSA private key fixture.
- **Important symbols/config:** `BEGIN RSA PRIVATE KEY`; full CRT parameters included.
- **Dependencies/integration:** Baseline SSH RSA import path fixture.
- **Risks/study notes:** Large key material; ensure secure handling and no accidental plaintext persistence.

### `v5-sample-1-pub.asc`
- **Purpose:** OpenPGP v5 public key sample.
- **Important symbols/config:** ed25519 primary + cv25519 subkey; v5 fingerprint lengths visible in header block.
- **Dependencies/integration:** Critical for v5 packet/fingerprint parsing compatibility.
- **Risks/study notes:** v5 behavior diverges from v4 in fingerprint/keyid derivation; tests must assert expected IDs.

### `v5-sample-1-sec.asc`
- **Purpose:** Secret-key counterpart for v5 sample.
- **Important symbols/config:** Unprotected secret keyblock per README; same v5 primary/subkey identifiers.
- **Dependencies/integration:** Enables end-to-end v5 secret-key operations and migration-path testing.
- **Risks/study notes:** Unprotected secret material plus newer format makes this a high-value regression fixture.

### `whats-new-in-2.1.asc`
- **Purpose:** Public key collection used by GnuPG “what’s new in 2.1” documentation/examples.
- **Important symbols/config:** Multi-key armored bundle with mixed algorithms (RSA/ECC/EdDSA-style material) and multiple UIDs.
- **Dependencies/integration:** Demonstration corpus for broad feature coverage in tests and docs.
- **Risks/study notes:** Companion private keys live in `../privkeys` with passphrase `"abc"`; bundle complexity is useful but less isolated for pinpoint debugging.


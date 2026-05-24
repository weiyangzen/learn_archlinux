# Research: sources/multimedia/sof/keys/otc_private_key_3k.pem

Source group: `group-025691-373214e45037`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/keys/README`
- **Purpose:** Documents SOF firmware signing requirements and how key pairs are used for Intel audio DSP firmware.
- **Important symbols/configuration:** Platform split is explicit: no mandatory signing on Baytrail/Cherrytrail/Braswell/Haswell/Broadwell; mandatory from Skylake onward. `rimage` signing is noted for Apollolake/Cannonlake/Icelake during `make bin`.
- **Key generation config:** Uses OpenSSL RSA generation; `2048` bits for cAVS 1.5–2.0 and `3072` bits for cAVS 2.5+ (Tiger Lake), then `openssl rsa -pubout` for public key export.
- **Dependencies:** OpenSSL tooling, `rimage` build/sign flow, OEM BIOS key-manifest programming (`cavsManifest0`) via Intel board-maker tooling.
- **Integration role:** Connects build-time signing (private key) with boot-time verification (BIOS-embedded public key), defining trust chain expectations for SOF binaries.
- **Risks:** README explicitly warns the included OTC private key is public and unsuitable for production lock-down; production must use a newly generated private/public pair kept secret.

### `sources/multimedia/sof/keys/otc_private_key.pem`
- **Purpose:** Community development **private** key material (PEM) used to sign SOF firmware for compatible platforms.
- **Important symbols/configuration:** PKCS#8 PEM block (`BEGIN PRIVATE KEY`); filename aligns with the 2k key path described in README.
- **Dependencies:** Consumed by signing tooling (`rimage` per README); paired with `otc_public_key.pem`.
- **Integration role:** Signing input in firmware build pipeline; produces signatures expected to validate against BIOS-provisioned matching public key.
- **Risks:** High sensitivity secret in normal workflows, but intentionally published here for development; accidental production reuse would break security assumptions.
- **Study notes:** Treat as test/reference credential only; do not replicate this pattern for real deployment repos.

### `sources/multimedia/sof/keys/otc_private_key_3k.pem`
- **Purpose:** Community development **private** key for the 3k RSA path (Tiger Lake/cAVS 2.5+ per README guidance).
- **Important symbols/configuration:** PKCS#8 PEM private key; naming convention `_3k` indicates 3072-bit class.
- **Dependencies:** Used by signing tooling when target/signing profile expects 3k key strength; paired with `otc_public_key_3k.pem`.
- **Integration role:** Alternative signer credential for newer platform requirements, parallel to the 2k key flow.
- **Risks:** Same publication/production-risk profile as other OTC private key; inclusion in source tree requires strict environment separation from production signing.
- **Study notes:** Verify build target-to-key-size mapping in build scripts when reviewing signing failures across platform generations.

### `sources/multimedia/sof/keys/otc_public_key.pem`
- **Purpose:** Public key corresponding to `otc_private_key.pem`.
- **Important symbols/configuration:** PEM `BEGIN PUBLIC KEY` (SubjectPublicKeyInfo format); intended for verification side.
- **Dependencies:** BIOS/OEM key-manifest provisioning path described in README (`cavsManifest0`).
- **Integration role:** Trust anchor that must be stitched into platform firmware for signed image acceptance.
- **Risks:** Public key itself is non-secret, but trusting this community key on production devices weakens device-specific security posture.
- **Study notes:** Confirm modulus/exponent match with private key during audits; mismatch explains signature verification failures.

### `sources/multimedia/sof/keys/otc_public_key_3k.pem`
- **Purpose:** Public verification key matching `otc_private_key_3k.pem`.
- **Important symbols/configuration:** PEM public key, `_3k` variant for 3072-bit key flow.
- **Dependencies:** BIOS manifest integration for platforms expecting 3k signing keys.
- **Integration role:** Verification counterpart for newer-platform signing profile; completes the 3k trust chain.
- **Risks:** Non-secret material, but using shared OTC key in production undermines per-device/per-vendor root-of-trust practices.
- **Study notes:** Keep 2k vs 3k key pairs strictly aligned with platform generation and signing policy to avoid boot/authentication regressions.


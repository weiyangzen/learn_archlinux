### FILE: `sources/virtualization-containers/skopeo/integration/fixtures/data/keystore/softkeys/1F5825285B785E1DB13BF36D2D11A19ABA41C6AE.pgp`

- **Purpose:** Sequoia test secret key fixture for the **passphrase-protected** signing path in Skopeo integration tests.
- **Important symbols/configuration:**
  - Fingerprint (from filename and test constant): `1F5825285B785E1DB13BF36D2D11A19ABA41C6AE`
  - Primary key ID: `2D11A19ABA41C6AE`
  - User ID: `Skopeo Sequoia testing key with passphrase`
  - Created: `2025-07-07` (OpenPGP v4)
  - Primary algo: EdDSA/Ed25519; includes subkeys for signing (`flags 0x02`), auth (`0x20`), and encryption via cv25519 (`0x0C`).
  - Secret material is S2K-protected (iter+salt), unlike the no-passphrase key fixture.
- **Dependencies:** OpenPGP/Sequoia handling in `simplesequoia`; test env uses `SEQUOIA_HOME` and passphrase file.
- **Integration role:** Used by Sequoia signing tests via fingerprint constant in [fixtures_info_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/integration/fixtures_info_test.go) and copy flow in [copy_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/integration/copy_test.go). Public verification side is wired through [policy.json](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/integration/fixtures/policy.json) (`with-passphrase.pub`).
- **Risks:**
  - Regenerating/replacing this key changes fingerprint and breaks hardcoded test constants/policy fixtures.
  - Binary fixture is opaque in diffs; accidental corruption is hard to review.
  - Contains test private key material; must remain strictly non-production.
- **Study notes:** `gpg --list-packets` is the reliable way to inspect packet types, key flags, issuer fingerprints, and protection method.

### FILE: `sources/virtualization-containers/skopeo/integration/fixtures/data/keystore/softkeys/50DDE898DF4E48755C8C2B7AF6F908B6FA48A229.pgp`

- **Purpose:** Sequoia test secret key fixture for the **no-passphrase** signing path.
- **Important symbols/configuration:**
  - Fingerprint: `50DDE898DF4E48755C8C2B7AF6F908B6FA48A229`
  - Primary key ID: `F6F908B6FA48A229`
  - User ID: `Skopeo Sequoia testing key`
  - Created: `2025-07-07` (OpenPGP v4)
  - Same key shape as above: Ed25519 primary + Ed25519 subkeys (sign/auth) + cv25519 encryption subkey.
  - Secret packets are stored as raw secret+checksum (not passphrase-protected).
- **Dependencies:** Sequoia signer initialization with fingerprint-only flow (no `--sign-passphrase-file`).
- **Integration role:** Used in the non-passphrase Sequoia signing path in [copy_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/integration/copy_test.go), fingerprint defined in [fixtures_info_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/integration/fixtures_info_test.go), verified via `no-passphrase.pub` policy entry in [policy.json](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/integration/fixtures/policy.json).
- **Risks:**
  - Unencrypted test private key in repo is intentional for fixture convenience but high-risk if reused outside tests.
  - Any fingerprint drift breaks CLI args (`--sign-by-sq-fingerprint`) and policy expectations.
  - As a binary blob, reviewability and maintainability are lower than ASCII-armored fixtures.
- **Study notes:** Compare packet dump of this file vs the passphrase fixture to understand Sequoia behavior differences under protected vs unprotected secret-key storage.

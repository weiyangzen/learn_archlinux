### FILE: `sources/virtualization-containers/podman/test/e2e/testdata/data/keystore/softkeys/1F5825285B785E1DB13BF36D2D11A19ABA41C6AE.pgp`

- **Purpose**: Binary OpenPGP secret-key fixture in Sequoia’s on-disk keystore layout, used as local test signing material under `test/e2e/testdata/data/keystore/softkeys`.
- **Important symbols/config**:
  - Fingerprint is encoded in filename: `1F5825285B785E1DB13BF36D2D11A19ABA41C6AE`.
  - `file` identifies it as: OpenPGP Secret Key v4, EdDSA, created **2025-07-07 17:37:33**.
  - Embedded printable metadata includes `Skopeo Sequoia testing key with passphrase` and Sequoia notation domain text.
  - SHA-256: `9208b5861087134da891f13600e5e83737cb3ce392eabe7814b6e91d493b6626`.
- **Dependencies**:
  - Consumed via Sequoia keystore discovery, not direct Go source reference.
  - Depends on `SEQUOIA_HOME` test layout (`testdata/data/keystore`, `testdata/data/pgp.cert.d`, trust/writelock files).
- **Integration role**:
  - Companion key in the same fixture store as the actively referenced test fingerprint; supports realistic multi-key keystore state for Sequoia-based signing tests.
- **Risks**:
  - Binary fixture is opaque in review; accidental corruption is hard to spot without hash checks.
  - Regeneration/rotation changes fingerprint and may silently break keystore expectations.
- **Study notes**:
  - Track via hash + filename fingerprint together.
  - If Sequoia signing tests fail, verify this file and `pgp.cert.d/*` coherence first.

### FILE: `sources/virtualization-containers/podman/test/e2e/testdata/data/keystore/softkeys/50DDE898DF4E48755C8C2B7AF6F908B6FA48A229.pgp`

- **Purpose**: Primary OpenPGP secret-key fixture used by Podman e2e Sequoia signing path (`--sign-by-sq-fingerprint`).
- **Important symbols/config**:
  - Fingerprint in filename matches test constant in `push_test.go`: `50DDE898DF4E48755C8C2B7AF6F908B6FA48A229`.
  - `file` identifies it as: OpenPGP Secret Key v4, EdDSA, created **2025-07-07 17:35:18**.
  - Embedded printable metadata includes `Skopeo Sequoia testing key`.
  - SHA-256: `a7ba4633404107828d132b1f6f97f44490028b1d3383921cc151a0453ee48c1b`.
- **Dependencies**:
  - Directly tied to `testSequoiaKeyFingerprint` in `test/e2e/push_test.go`.
  - Activated when tests set `SEQUOIA_HOME` to `testdata` and run `podman push --sign-by-sq-fingerprint <fingerprint>`.
  - Also coupled with Sequoia availability check via `simplesequoia.NewSigner(WithSequoiaHome("testdata"), WithKeyFingerprint(...))`.
- **Integration role**:
  - Critical fixture for validating Podman’s Sequoia-backed signing integration and policy-verified pull flow in local-registry e2e.
- **Risks**:
  - Any mismatch between filename fingerprint, key material, and test constant causes signing-path failures.
  - Fixture contains secret key material (test-only); misuse outside tests is a security/process risk.
- **Study notes**:
  - This is the key to inspect first for failures in the `--sign-by-sq-fingerprint` test block.
  - Keep `SEQUOIA_HOME` structure intact; this file alone is not sufficient without matching `pgp.cert.d` entries.

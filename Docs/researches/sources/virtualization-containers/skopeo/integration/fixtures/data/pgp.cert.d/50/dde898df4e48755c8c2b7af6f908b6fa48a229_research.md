# Research: sources/virtualization-containers/skopeo/integration/fixtures/data/pgp.cert.d/50/dde898df4e48755c8c2b7af6f908b6fa48a229

Source group: `group-037219-888440d6876e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/integration/fixtures/data/pgp.cert.d/50/dde898df4e48755c8c2b7af6f908b6fa48a229`

**Purpose**
- Binary OpenPGP certificate fixture used by Skopeo integration tests for Sequoia-based signing/verification flows.
- It is the certificate object backing the test fingerprint constant `50DDE898DF4E48755C8C2B7AF6F908B6FA48A229` referenced in integration tests.

**Important symbols / configuration**
- Primary key fingerprint: `50DDE898DF4E48755C8C2B7AF6F908B6FA48A229`.
- UID embedded: `Skopeo Sequoia testing key`.
- Algorithm/profile (from key metadata): Ed25519 primary key, with signing/auth subkeys and a Cv25519 encryption subkey.
- File location follows Sequoia cert-store layout style: `pgp.cert.d/<2-hex-prefix>/<remaining-hex>`, here `50/dde8...a229`.

**Dependencies**
- Consumed indirectly by Sequoia tooling/library behavior when `SEQUOIA_HOME` points at `integration/fixtures`.
- Coupled to integration constants in `integration/fixtures_info_test.go` (`testSequoiaHome`, `testSequoiaKeyFingerprint`).
- Used in tests that require `simplesequoia.NewSigner(...)` and CLI `--sign-by-sq-fingerprint`.

**Integration role**
- Participates in `TestCopySequoiaSignatures` path in `integration/copy_test.go`, where signing and later policy-based verification are exercised.
- Works with sibling fixture store entries under `fixtures/data/pgp.cert.d` and `fixtures/data/keystore/softkeys` to provide a complete local Sequoia test key environment.

**Risks**
- Tight fingerprint coupling: replacing/regenerating cert without updating constants/tests will break signing tests.
- Fixture-store format sensitivity: moving/renaming path segments may break Sequoia key discovery.
- Binary fixture opacity: accidental corruption is hard to spot in review unless validated with `gpg --show-keys`/Sequoia tools.

**Study notes**
- Treat this as immutable test data; validate by fingerprint and UID, not by raw bytes.
- When debugging Sequoia test failures, verify:
  1. `SEQUOIA_HOME` points to the intended fixture home.
  2. fingerprint in test flags matches this cert.
  3. companion secret key material exists in `fixtures/data/keystore/softkeys/*.pgp`.



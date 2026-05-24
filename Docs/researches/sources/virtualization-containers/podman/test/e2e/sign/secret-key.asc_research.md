# Research: sources/virtualization-containers/podman/test/e2e/sign/secret-key.asc

Source group: `group-034859-95156d76fc5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/e2e/sign/key.gpg`

**Purpose**
- Binary OpenPGP **public keyring fixture** used by Podman e2e signing/verification tests.
- Provides the GPG public key material for policy-based signature verification (`keyType: GPGKeys`).

**Important symbols / configuration**
- Type: OpenPGP Public Key v4, RSA 2048.
- Primary key ID: `A9AA07032E8FD9B2`.
- Fingerprint: `4724F869CECB2E26C1C9E69BA9AA07032E8FD9B2`.
- User ID: `foobar <foo@bar.com>`.
- Subkey ID: `960C4F9795798082` (binding sig class `0x18`, key flags `0x0C`).
- Contains self-signatures including one created `2020-07-31` and another `2022-08-01`.
- Fixture checksum: `sha256 a52c32ffdb189305ab4ec1feaa8c4537d4703e607da9a69e4e3d5c07e274fc8c`.

**Dependencies**
- Consumed via GPG-compatible tooling and containers policy evaluation.
- Used alongside generated policy JSON in test helper `generatePolicyFile(...)` (points to temp-copied `key.gpg`).

**Integration role**
- Referenced in e2e flow where tests copy `sign/key.gpg` to temp and inject it into policy for signed-image pulls/verification.
- Complements `secret-key.asc` (private material) by providing verification-side public material.

**Risks**
- Filename `.gpg` is binary and expected; replacing with armored content or different key breaks deterministic tests.
- Key metadata includes expiry subpackets in signatures; future tool behavior around expired keys could affect flaky verification scenarios.
- Any UID/key-ID mismatch with `--sign-by foo@bar.com` flows can break signing/pull tests.

**Study notes**
- Header bytes (`99 01 0d...`) indicate binary packetized OpenPGP, not ASCII armor.
- Treat as opaque fixture; edit/regeneration should be deliberate and synchronized with tests/policies.

---

### FILE: `sources/virtualization-containers/podman/test/e2e/sign/secret-key.asc`

**Purpose**
- Binary OpenPGP **secret keyring fixture** imported during e2e tests to enable `podman image sign`/`podman push --sign-by`.
- Despite `.asc` name, content is not ASCII-armored.

**Important symbols / configuration**
- Type: OpenPGP Secret Key v4, RSA 2048 (primary + secret subkey).
- Primary key ID: `A9AA07032E8FD9B2`.
- Fingerprint (from issuer subpacket): `4724F869CECB2E26C1C9E69BA9AA07032E8FD9B2`.
- User ID: `foobar <foo@bar.com>`.
- Secret subkey ID: `960C4F9795798082`.
- Signature packets mirror public fixture (self-sig + later self-sig update).
- Fixture checksum: `sha256 80a86aa90b45460d32fa833d0f70d5ca6be46def79a0662e97732d160f122dbb`.

**Dependencies**
- Imported by `gpg --import sign/secret-key.asc` in e2e tests.
- Relies on per-test `GNUPGHOME` isolation and `gpg-agent` lifecycle handling in tests.

**Integration role**
- Directly used in:
  - `image_sign_test.go` (`podman image sign ... --sign-by foo@bar.com`)
  - `save_test.go` signing/push flow before verification/pull.
- Acts as signing-side counterpart to `sign/key.gpg`.

**Risks**
- Misleading `.asc` extension can cause incorrect assumptions (armor parsing, tooling expectations).
- Contains private key material (test-only); accidental reuse outside fixture scope is a security hygiene risk.
- GPG agent/state coupling means parallel test execution can fail without strict GNUPGHOME isolation (already handled via `Serial` and cleanup logic).

**Study notes**
- First bytes (`95 03 98 04...`) confirm binary secret-key packet, not ASCII armor block.
- Keep fixture immutable unless rotating the entire signing test setup (UID, policy key path use, sign-by identity, and expected signatures).


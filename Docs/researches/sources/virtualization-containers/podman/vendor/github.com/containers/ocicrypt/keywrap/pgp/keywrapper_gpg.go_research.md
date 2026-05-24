# Research: sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/keywrap/pgp/keywrapper_gpg.go

Source group: `group-035165-902406d237e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/keywrap/pgp/keywrapper_gpg.go`

**Purpose**
Implements the ocicrypt `keywrap.KeyWrapper` for PGP/GPG: it encrypts (`WrapKeys`) and decrypts (`UnwrapKey`) the layer key metadata (`optsData`) used by container image layer encryption.

**Important symbols and configuration**
- `type gpgKeyWrapper struct{}`: concrete wrapper implementation.
- `NewKeyWrapper()`: constructor returning `keywrap.KeyWrapper`.
- `GetAnnotationID()`: returns OCI annotation key `org.opencontainers.image.enc.keys.pgp`.
- `GPGDefaultEncryptConfig`: OpenPGP packet config:
  - RNG: `rand.Reader`
  - Hash: `SHA256`
  - Cipher: `AES256`
  - Compression: disabled (`Level: 0`)
  - `RSABits: 2048`
- `WrapKeys(ec, optsData)`:
  - Builds recipient `EntityList` via `createEntityList`.
  - Uses `openpgp.Encrypt` and writes `optsData` into armored packet bytes.
- `UnwrapKey(dc, pgpPacket)`:
  - Loads private keys/passwords from decrypt parameters.
  - Iterates keys, tries `openpgp.ReadMessage`, returns decrypted `optsData`.
- Recipient/key-id helpers:
  - `GetKeyIdsFromPacket`, `getKeyIDs`, `GetRecipients`.
- Parameter access helpers:
  - `GetPrivateKeys`, `NoPossibleKeys`, `getKeyParameters`.
- `createEntityList(ec)`:
  - Reads `gpg-pubkeyringfile` keyring bytes.
  - Filters entities by `gpg-recipients` against identity name/email.
  - Errors if any requested recipient has no matching key.

**Dependencies**
- Internal: `github.com/containers/ocicrypt/config`, `github.com/containers/ocicrypt/keywrap`.
- Crypto/OpenPGP: `golang.org/x/crypto/openpgp`, `.../packet`.
- Stdlib: bytes, crypto, encoding/base64, io, mail parsing, string/format utilities.

**Integration role**
This file is the PGP backend inside ocicrypt key wrapping. Higher-level image encryption flow passes encrypt/decrypt configs with parameter maps (keyrings, recipients, private keys/passwords). The returned wrapped key bytes are carried in image annotations identified by `GetAnnotationID`.

**Risks / caveats**
- Uses `golang.org/x/crypto/openpgp`, which is legacy/deprecated in Go ecosystem; long-term maintenance/security posture risk.
- Recipient matching depends on `mail.ParseAddress` over identity strings; malformed identity metadata can fail wrapping.
- Matching compares recipient text to either display name or email exactly; no normalization/canonicalization beyond direct string compare.
- `UnwrapKey` suppresses per-key decrypt/read errors and continues; good for fallback behavior but weak for diagnostics.
- Password prompt logic only effectively retries once per key (`responded` guard).

**Study notes**
- Required encrypt parameters: `gpg-pubkeyringfile`, `gpg-recipients`.
- Required decrypt parameters: `gpg-privatekeys` (optional `gpg-privatekeys-passwords`).
- Wrapped packet recipient discovery is packet-level (`packet.EncryptedKey`) and exposed as `0x...` key-id strings via `GetRecipients`.
- Behavior when no recipients/keyring is present in encrypt config: returns `(nil, nil)` from wrapper path (treated as “nothing to do”).


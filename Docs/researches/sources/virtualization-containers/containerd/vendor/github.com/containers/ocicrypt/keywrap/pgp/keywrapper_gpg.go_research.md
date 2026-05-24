# Research: sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/keywrap/pgp/keywrapper_gpg.go

Source group: `group-028822-bf0ba6cf0f5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/keywrap/pgp/keywrapper_gpg.go`

**Purpose**
- Implements an `ocicrypt` PGP key-wrapper (`gpgKeyWrapper`) for encrypting/decrypting layer key metadata (`optsData`) using OpenPGP recipients.
- Exposes recipient/key-id introspection helpers for wrapped PGP packets.

**Important symbols and configuration**
- `NewKeyWrapper()`: factory returning `keywrap.KeyWrapper`.
- `GetAnnotationID()`: returns OCI annotation key `org.opencontainers.image.enc.keys.pgp`.
- `GPGDefaultEncryptConfig`:
  - RNG: `rand.Reader`
  - Hash: `SHA256`
  - Cipher: `AES256`
  - Compression: disabled (`Level: 0`)
  - RSA bits: `2048`
- `WrapKeys(ec, optsData)`:
  - Builds recipient `EntityList` via `createEntityList`.
  - Returns `(nil, nil)` if no entities (no-op).
  - Uses `openpgp.Encrypt` and writes `optsData`.
- `UnwrapKey(dc, pgpPacket)`:
  - Reads private keyrings from decrypt config.
  - Tries each keyring and optional password entry until decryption succeeds.
- Packet helpers:
  - `GetKeyIdsFromPacket(b64csv)` decodes comma-separated base64 packets.
  - `getKeyIDs(packet)` extracts `packet.EncryptedKey.KeyId` until `SymmetricallyEncrypted`.
  - `GetRecipients(...)` formats IDs as hex (`0x...`).
- Config parameter keys used:
  - Encrypt: `gpg-pubkeyringfile`, `gpg-recipients`
  - Decrypt: `gpg-privatekeys`, `gpg-privatekeys-passwords`

**Dependencies**
- Internal: `github.com/containers/ocicrypt/config`, `github.com/containers/ocicrypt/keywrap`
- Crypto/PGP: `golang.org/x/crypto/openpgp`, `openpgp/packet`
- Parsing/utilities: `net/mail`, `encoding/base64`, `bytes`, `io`, `strings`, `strconv`

**Integration role**
- Acts as one keywrap backend selected by annotation ID in container image encryption/decryption flows.
- Bridges CLI/runtime-provided key material in `EncryptConfig/DecryptConfig.Parameters` with OpenPGP packet operations.

**Risks / edge cases**
- Uses `golang.org/x/crypto/openpgp` (legacy/deprecated ecosystem risk).
- `WrapKeys` silently no-ops when recipient/keyring config is absent (`nil,nil`), which can hide misconfiguration.
- Recipient matching is strict string compare against parsed identity `Name` or `Address`; formatting/casing differences may fail matches.
- `UnwrapKey` swallows per-key errors (`continue`), returning only final generic failure; debugging can be harder.
- Password prompt decrypt attempts ignore per-key decrypt errors (`_ = key.PrivateKey.Decrypt(...)`).

**Study notes**
- `createEntityList` builds a recipient hit-map and fails if any requested recipient has no matching key.
- Recipient matching uses identity strings from keyring user IDs parsed via `mail.ParseAddress`.
- `NoPossibleKeys` is a fast precheck: simply `len(gpg-privatekeys)==0`.


# Research: sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/keywrap/pgp/keywrapper_gpg.go

Source group: `group-037264-fcb144a9c8df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/keywrap/pgp/keywrapper_gpg.go`

**Purpose**
- Implements an `ocicrypt` PGP key-wrapper (`gpgKeyWrapper`) used to wrap and unwrap layer encryption options/session-key metadata.
- Bridges `ocicrypt` config parameters to `golang.org/x/crypto/openpgp` encryption/decryption flows.
- Exposes recipient/key-id introspection helpers for wrapped PGP packets.

**Important Symbols / Configuration**
- `type gpgKeyWrapper struct{}`: concrete `keywrap.KeyWrapper` implementation.
- `NewKeyWrapper()`: constructor returning this wrapper.
- `GetAnnotationID()`: returns OCI annotation key `org.opencontainers.image.enc.keys.pgp`.
- `GPGDefaultEncryptConfig`: shared OpenPGP packet config:
  - `DefaultHash: SHA256`
  - `DefaultCipher: AES256`
  - compression disabled (`Level: 0`)
  - `RSABits: 2048`
- `WrapKeys(ec, optsData)`: encrypts `optsData` for matched recipients from pubkeyring.
- `UnwrapKey(dc, pgpPacket)`: iterates provided private keys/passwords, attempts decrypt, returns plaintext options.
- `GetKeyIdsFromPacket` / `getKeyIDs`: parses encrypted-key packets and extracts recipient key IDs.
- `GetRecipients`: converts key IDs to hex `0x...` strings.
- Config keys used:
  - Encrypt side: `gpg-pubkeyringfile`, `gpg-recipients`
  - Decrypt side: `gpg-privatekeys`, `gpg-privatekeys-passwords`

**Dependencies**
- Internal: `github.com/containers/ocicrypt/config`, `github.com/containers/ocicrypt/keywrap`.
- Crypto/OpenPGP: `golang.org/x/crypto/openpgp`, `openpgp/packet`.
- Stdlib: `bytes`, `crypto`, `crypto/rand`, `encoding/base64`, `io`, `net/mail`, `strconv`, `strings`, `fmt`, `errors`.

**Integration Role**
- Vendor module in Skopeo’s ocicrypt stack for PGP-based recipient key wrapping.
- Called during image-layer encryption/decryption orchestration where multiple keywrapper backends may exist.
- Supports recipient reporting from wrapped payloads, likely for inspection/debug UX.

**Risks / Edge Cases**
- Uses deprecated `x/crypto/openpgp`; long-term maintenance/security posture risk.
- `createEntityList` parses identity keys via `mail.ParseAddress`; malformed identity strings cause hard error.
- Recipient matching compares only identity `Name` or `Address` string equality; can miss expected matches if formatting differs.
- `UnwrapKey` swallows per-key decrypt/read errors and continues, returning only generic failure at end.
- Prompt decrypt path ignores decrypt errors (`_ = key.PrivateKey.Decrypt(...)`), potentially obscuring wrong-password/key state.
- If pubring/recipient params are absent, `WrapKeys` returns `nil, nil` (no-op), which callers must treat correctly.

**Study Notes**
- Data flow is parameter-map driven (`map[string][][]byte`), so caller-side key naming is critical.
- `getKeyIDs` stops parsing at `*packet.SymmetricallyEncrypted`, indicating only recipient key packets before payload are inspected.
- The wrapper is intentionally minimal: no signing, no file hints, no verification of message signatures (`UnverifiedBody` read).


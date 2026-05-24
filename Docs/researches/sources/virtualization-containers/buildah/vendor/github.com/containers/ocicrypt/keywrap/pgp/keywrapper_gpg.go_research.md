# Research: sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/keywrap/pgp/keywrapper_gpg.go

Source group: `group-027652-c23d7ef30bd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/keywrap/pgp/keywrapper_gpg.go`

**Purpose**
- Implements a PGP-based `keywrap.KeyWrapper` for ocicrypt.
- Encrypts (`WrapKeys`) and decrypts (`UnwrapKey`) per-layer key metadata (`optsData`) using OpenPGP recipient keys.
- Exposes recipient/key-id introspection helpers for wrapped packets (`GetKeyIdsFromPacket`, `GetRecipients`).

**Important symbols and configuration**
- `type gpgKeyWrapper struct{}`: concrete wrapper implementation.
- `NewKeyWrapper() keywrap.KeyWrapper`: constructor used for registration/instantiation.
- `GetAnnotationID()`: returns `org.opencontainers.image.enc.keys.pgp` (OCI annotation key for this wrapper).
- `GPGDefaultEncryptConfig` (`packet.Config`):
  - RNG: `rand.Reader`
  - Hash: `SHA256`
  - Cipher: `AES256`
  - Compression: disabled (`Level: 0`)
  - RSA bits: `2048`
- Config parameter keys used:
  - Encrypt side: `gpg-pubkeyringfile`, `gpg-recipients`
  - Decrypt side: `gpg-privatekeys`, `gpg-privatekeys-passwords`

**Dependencies**
- Internal:
  - `github.com/containers/ocicrypt/config`
  - `github.com/containers/ocicrypt/keywrap`
- Crypto/PGP:
  - `golang.org/x/crypto/openpgp`
  - `golang.org/x/crypto/openpgp/packet`
- Parsing/util:
  - `net/mail` for identity parsing
  - `encoding/base64`, `bytes`, `io`, `strconv`, `strings`

**Integration role**
- Sits at the key-wrapping boundary for image/layer encryption in ocicrypt-compatible flows.
- Converts user-supplied keyring + recipients into an `openpgp.EntityList` (`createEntityList`) for encrypting session-key options.
- During decrypt, iterates provided private key blobs/passwords until one can decrypt the wrapped packet.
- Also supports tooling/UI paths that need recipient display from wrapped payloads.

**Risks / edge cases**
- Uses deprecated `golang.org/x/crypto/openpgp` package; long-term maintenance/security concerns.
- `createEntityList` matches recipients by identity `Name` or `Address`; ambiguous/multiple identities can produce duplicates or unexpected matches.
- Fails hard if `mail.ParseAddress` cannot parse identity string from keyring.
- `UnwrapKey` silently continues on many errors while trying keys; good for fallback, but weak for diagnosability.
- Password prompt closure decrypt-attempt behavior is coarse (`responded` guard, ignores decrypt errors on each key).
- `NoPossibleKeys` only checks presence of private key bytes, not key validity/usability.
- Key-id extraction stops at `SymmetricallyEncrypted` packet; assumes packet ordering as expected.

**Study notes**
- Trace call sites for how `EncryptConfig.Parameters` / `DecryptConfig.Parameters` are populated to understand expected binary formats (raw keyring bytes vs file paths).
- Verify whether duplicate recipient entities are tolerated downstream by `openpgp.Encrypt`.
- Check higher-level logging/error handling around `UnwrapKey` to ensure skipped errors remain observable in practice.
- Review other keywrapper implementations in the same vendor tree for consistent parameter conventions and fallback behavior.


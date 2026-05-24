# Research: sources/virtualization-containers/podman/vendor/github.com/secure-systems-lab/go-securesystemslib/encrypted/encrypted.go

Source group: `group-035469-09c830a42c7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/secure-systems-lab/go-securesystemslib/encrypted/encrypted.go`

**Purpose**
- Implements passphrase-based symmetric authenticated encryption for arbitrary bytes and JSON-serializable Go values.
- Encapsulates all decryption metadata (KDF, cipher, params, salt, nonce, ciphertext) into a JSON blob.

**Important Symbols / Configuration**
- `KDFParameterStrength` enum: `Legacy`, `Standard`, `OWASP`.
- Scrypt profiles:
  - `legacyParams`: `N=32768, r=8, p=1`
  - `standardParams` (default): `N=65536, r=8, p=1`
  - `owaspParams`: `N=131072, r=8, p=1`
- Constants:
  - `saltSize=32`, `boxKeySize=32`, `boxNonceSize=24`
  - Algorithm identifiers: `nameScrypt="scrypt"`, `nameSecretBox="nacl/secretbox"`
- Core APIs:
  - `Encrypt`, `EncryptWithCustomKDFParameters`
  - `Decrypt`
  - `Marshal`, `MarshalWithCustomKDFParameters`, `Unmarshal`
- Validation guard:
  - `(*scryptKDF).CheckParams()` only accepts the three known scrypt parameter sets.

**Dependencies**
- `golang.org/x/crypto/scrypt` for passphrase KDF.
- `golang.org/x/crypto/nacl/secretbox` for authenticated encryption (`XSalsa20-Poly1305` via NaCl secretbox).
- `crypto/rand` + `io.ReadFull` for salt/nonce entropy.
- `encoding/json` for on-wire format.

**Integration Role**
- Acts as a portable encrypted payload codec in vendored securesystemslib code.
- Provides backward compatibility via `Legacy` profile while defaulting to `Standard`.
- Suitable for storing encrypted metadata/config blobs where decryption needs embedded KDF/cipher metadata.

**Risks / Edge Cases**
- `Encrypt`/`Decrypt` panic on incorrect key sizes internally; `Decrypt` handles nonce-size mismatch as an error (user input path), but key-size panics remain programmer-error traps.
- `secretBoxCipher.Encrypt` is single-use per instance; re-use triggers panic to prevent nonce reuse.
- No explicit memory zeroization of derived keys/passphrases after use.
- `MarshalWithCustomKDFParameters` uses `json.MarshalIndent`, which changes plaintext formatting (stable for JSON semantics, not byte-for-byte original).
- Param whitelist blocks attacker-chosen expensive scrypt settings (DoS mitigation), but also rejects unknown future profiles unless code is updated.

**Study Notes**
- Design intentionally stores `salt`, `nonce`, and KDF/cipher names in cleartext JSON; security relies on passphrase secrecy + AEAD integrity.
- Defaults prioritize compatibility/performance (`Standard`) over highest-cost KDF (`OWASP`).
- Error model distinguishes tampering/wrong passphrase (`decryption failed`) from format/algorithm mismatches.


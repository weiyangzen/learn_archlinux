# Research: sources/virtualization-containers/skopeo/vendor/github.com/secure-systems-lab/go-securesystemslib/encrypted/encrypted.go

Source group: `group-037395-db7436b9b3d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/secure-systems-lab/go-securesystemslib/encrypted/encrypted.go`

### Purpose
Implements passphrase-based symmetric encryption/decryption for arbitrary bytes and JSON values.  
Format is a JSON envelope containing:
- KDF metadata (`scrypt` name, params, salt)
- Cipher metadata (`nacl/secretbox` name, nonce)
- Ciphertext bytes

### Important Symbols and Configuration
- `KDFParameterStrength`:
  - `Legacy` (`N=2^15, r=8, p=1`)
  - `Standard` (`N=2^16, r=8, p=1`) default
  - `OWASP` (`N=2^17, r=8, p=1`)
- Constants:
  - `saltSize=32`
  - `boxKeySize=32`, `boxNonceSize=24`
  - algorithm name guards: `nameScrypt`, `nameSecretBox`
- `newScryptKDF(level)`:
  - Generates random salt
  - Selects allowed scrypt params (fallback to `defaultParams` for unknown level)
- `scryptKDF.CheckParams()`:
  - Strict allowlist to prevent attacker-controlled expensive params (DoS mitigation)
- `secretBoxCipher.Encrypt`:
  - Panics on invalid key/nonce size
  - Single-use guard (`encrypted` flag) to avoid nonce reuse within one cipher instance
- Public API:
  - `Encrypt` / `Decrypt`
  - `EncryptWithCustomKDFParameters`
  - `Marshal` / `Unmarshal`
  - `MarshalWithCustomKDFParameters`

### Dependencies
- `golang.org/x/crypto/scrypt` for key derivation
- `golang.org/x/crypto/nacl/secretbox` for authenticated encryption
- `crypto/rand` + `io.ReadFull` for salt/nonce randomness
- `encoding/json` for envelope and object serialization

### Integration Role
This vendored helper provides a self-describing encrypted payload format compatible with this library’s own decrypt path.  
Callers can encrypt raw data or JSON-serializable structs without managing salts/nonces/KDF metadata manually.

### Risks / Caveats
- Error-handling asymmetry:
  - `Encrypt` panics on malformed key/nonce lengths (internal invariant)
  - `Decrypt` returns error for nonce-size issues (user input path)
- KDF strength/backward compatibility:
  - `Legacy` still accepted for decryption; weaker than current recommendations
- Envelope interoperability is tightly bound to exact algorithm name strings and allowed param tuples.
- Randomness source failure bubbles up directly from `rand.Reader` path.

### Study Notes
- Security model is “passphrase + scrypt + XSalsa20-Poly1305 (`secretbox`)”.
- Nonce reuse prevention is local to one `secretBoxCipher` instance; global safety relies on fresh random nonce creation per encryption call.
- JSON envelope includes binary fields (`salt`, `nonce`, `ciphertext`) as base64 via Go JSON encoding behavior.



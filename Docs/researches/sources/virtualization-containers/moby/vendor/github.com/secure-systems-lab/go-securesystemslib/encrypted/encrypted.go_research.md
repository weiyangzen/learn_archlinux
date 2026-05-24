# Research: sources/virtualization-containers/moby/vendor/github.com/secure-systems-lab/go-securesystemslib/encrypted/encrypted.go

Source group: `group-033918-d980ef3a72bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/secure-systems-lab/go-securesystemslib/encrypted/encrypted.go`

### Purpose
Provides passphrase-based symmetric encryption/decryption utilities with authenticated encryption, plus JSON-wrapping helpers for arbitrary Go values (`Marshal`/`Unmarshal`).

### Important symbols and configuration
- `KDFParameterStrength` enum:
  - `Legacy` (`N=2^15, r=8, p=1`)
  - `Standard` (`N=2^16, r=8, p=1`) and used as default
  - `OWASP` (`N=2^17, r=8, p=1`)
- Constants:
  - `saltSize=32`, `boxKeySize=32`, `boxNonceSize=24`
  - KDF/cipher identifiers: `"scrypt"` and `"nacl/secretbox"`
- Serialized envelope type:
  - `data { KDF, Cipher, Ciphertext }` (JSON)
- Core APIs:
  - `Encrypt`, `EncryptWithCustomKDFParameters`
  - `Decrypt`
  - `Marshal`, `MarshalWithCustomKDFParameters`
  - `Unmarshal`
- Safety checks:
  - `scryptKDF.CheckParams()` whitelists only known parameter sets to prevent attacker-driven expensive KDF settings (DoS mitigation).
  - `secretBoxCipher.Encrypt` enforces one-time nonce use per cipher instance via `encrypted` flag.

### Dependencies
- Standard library: `crypto/rand`, `encoding/json`, `errors`, `fmt`, `io`
- External crypto:
  - `golang.org/x/crypto/scrypt` (key derivation)
  - `golang.org/x/crypto/nacl/secretbox` (authenticated encryption)

### Integration role
- Acts as a small crypto envelope layer for any component needing local, passphrase-based secret storage/transport.
- Encodes algorithm metadata + params alongside ciphertext, enabling self-describing decryption.
- Vendored under Moby tree, so likely consumed indirectly by higher-level secure metadata/key handling paths rather than direct Docker runtime primitives.

### Risks and edge cases
- Panic paths:
  - `secretBoxCipher.Encrypt` panics on wrong key/nonce length or second use.
  - `Decrypt` returns error for nonce length mismatch (user-controlled input), but key length panic remains an internal invariant.
- Backward compatibility tradeoff:
  - `Legacy` allowed for old data; weaker than newer profiles.
- Passphrase handling:
  - No complexity policy or memory wiping for passphrase/key material in this file.
- Nonce management is safe per object, but callers must not reuse serialized nonce/key pairs outside intended workflow.

### Study notes
- `Decrypt` validates both algorithm names and KDF params before derivation/decryption; this is a key integrity gate beyond AEAD tag checks.
- `MarshalWithCustomKDFParameters` uses `json.MarshalIndent` (stable human-readable plaintext before encryption), which may impact ciphertext size and deterministic plaintext formatting.
- Default path (`Encrypt`/`Marshal`) uses `Standard`, not `OWASP`; tuning choice is explicit via custom API.


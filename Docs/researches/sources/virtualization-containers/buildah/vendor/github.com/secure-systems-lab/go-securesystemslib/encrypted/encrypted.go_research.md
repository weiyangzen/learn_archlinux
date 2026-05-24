# Research: sources/virtualization-containers/buildah/vendor/github.com/secure-systems-lab/go-securesystemslib/encrypted/encrypted.go

Source group: `group-027824-8b98ea9e86d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/secure-systems-lab/go-securesystemslib/encrypted/encrypted.go`

**Purpose**
- Implements passphrase-based symmetric authenticated encryption for arbitrary bytes and JSON-serializable values.
- Output format is a self-describing JSON envelope containing KDF metadata, cipher metadata, and ciphertext so decryption can be performed later with only passphrase + blob.

**Important symbols / configuration**
- `KDFParameterStrength` enum:
  - `Legacy` (`N=2^15, r=8, p=1`)
  - `Standard` (`N=2^16, r=8, p=1`) and default for new encryption
  - `OWASP` (`N=2^17, r=8, p=1`)
- Constants:
  - `saltSize=32`, `boxKeySize=32`, `boxNonceSize=24`
  - Algorithm identifiers embedded in payload: `nameScrypt`, `nameSecretBox`
- Data model:
  - `data{KDF, Cipher, Ciphertext}` is marshaled/unmarshaled JSON envelope.
  - `scryptKDF` carries `name`, `params`, `salt`.
  - `secretBoxCipher` carries `name`, `nonce` (+ internal `encrypted` guard).

**Crypto flow**
- Encrypt path:
  1. Generate random salt (`fillRandom`).
  2. Derive 32-byte key with `scrypt.Key(...)`.
  3. Generate random nonce.
  4. Encrypt with NaCl `secretbox.Seal` (authenticated encryption).
  5. Marshal envelope JSON.
- Decrypt path:
  1. Unmarshal envelope.
  2. Validate KDF/cipher names and whitelist KDF params (`CheckParams`).
  3. Re-derive key from passphrase + stored salt.
  4. Decrypt/authenticate with `secretbox.Open`.

**Dependencies**
- Stdlib: `crypto/rand`, `encoding/json`, `errors`, `fmt`, `io`.
- External:
  - `golang.org/x/crypto/scrypt` for passphrase KDF.
  - `golang.org/x/crypto/nacl/secretbox` for AEAD-like authenticated encryption.

**Integration role**
- Vendored utility used by higher-level code needing encrypted-at-rest blobs/config/secrets with password unlock semantics.
- Provides both byte-level (`Encrypt`/`Decrypt`) and object-level (`Marshal`/`Unmarshal`) APIs.
- Backward compatibility maintained via accepted legacy scrypt parameters.

**Risks / edge cases**
- `Encrypt`/`Decrypt` panic on incorrect key length in internal methods; assumes internal invariants hold.
- `secretBoxCipher.Encrypt` panics if same cipher instance reused (nonce-reuse protection), so misuse at lower-level API boundary could crash process.
- `MarshalWithCustomKDFParameters` uses `json.MarshalIndent`, which changes plaintext bytes (formatting/whitespace) vs compact JSON.
- DoS hardening exists (`CheckParams`), but only for known parameter sets; unknown future params are rejected by design.
- Security posture is tied to passphrase quality and scrypt cost selection tradeoff (performance vs resistance).

**Study notes**
- Good example of “algorithm agility with strict allowlist”: names are encoded for format clarity, but accepted params are constrained.
- Nonce lifecycle is enforced with an internal one-shot flag plus fresh random nonce generation.
- Envelope structure is simple and portable; useful pattern for interoperable encrypted payload formats.


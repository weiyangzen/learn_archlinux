## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ed25519/ed25519.go`

### Purpose
Thin compatibility wrapper around Go’s standard `crypto/ed25519` package, preserving the older `golang.org/x/crypto/ed25519` import path while delegating all functionality.

### Important symbols / configuration
- Constants re-exported with fixed sizes:
  - `PublicKeySize = 32`
  - `PrivateKeySize = 64`
  - `SignatureSize = 64`
  - `SeedSize = 32`
- Type aliases (not new types):
  - `type PublicKey = ed25519.PublicKey`
  - `type PrivateKey = ed25519.PrivateKey`
- Wrapper functions:
  - `GenerateKey(rand io.Reader)` → delegated key generation (`nil` uses `crypto/rand.Reader` per stdlib behavior)
  - `NewKeyFromSeed(seed []byte)` → panics on wrong seed length
  - `Sign(privateKey, message)` → panics on wrong private key length
  - `Verify(publicKey, message, sig)` → panics on wrong public key length

### Dependencies
- `crypto/ed25519` (core implementation)
- `io` (`io.Reader` for entropy source)

No local cryptographic logic exists in this file.

### Integration role
- In vendored Moby tree, this file maintains API compatibility for code importing `golang.org/x/crypto/ed25519`.
- Acts as a stable facade while runtime behavior tracks stdlib `crypto/ed25519`.

### Risks / caveats
- Panic-based input validation (`len(seed/privateKey/publicKey)`), so callers must pre-validate untrusted or variable-length data.
- Being a frozen wrapper means no feature evolution here; behavior changes come from underlying Go stdlib implementation/version.
- Potential confusion between RFC 8032 “private key” (seed) vs package `PrivateKey` (64-byte expanded form with public suffix).

### Study notes
- This file is effectively an alias bridge, not an independent crypto implementation.
- Security/performance characteristics should be studied in `crypto/ed25519`, not here.
- For interoperability workflows, remember seed/key conversion boundary (`SeedSize` vs `PrivateKeySize`).

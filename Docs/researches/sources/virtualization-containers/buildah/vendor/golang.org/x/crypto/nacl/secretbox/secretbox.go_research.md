# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/nacl/secretbox/secretbox.go

Source group: `group-028071-21ced7018adc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/nacl/secretbox/secretbox.go`

**Purpose**
- Implements NaCl-compatible `secretbox` authenticated encryption for small messages using XSalsa20 (encryption) + Poly1305 (MAC).
- Provides high-level APIs:
  - `Seal`: encrypt + authenticate
  - `Open`: verify + decrypt
- Enforces API-level guardrails around buffer overlap and authentication-before-release of plaintext.

**Important symbols / configuration**
- `const Overhead = poly1305.TagSize`: ciphertext expansion size (MAC tag bytes).
- `setup(subKey, counter, nonce, key)`: derives per-message XSalsa20 subkey with `HSalsa20`; maps 24-byte nonce into:
  - first 16 bytes for HSalsa20 input
  - last 8 bytes into Salsa20 counter/nonce area.
- `sliceForAppend(in, n)`: append helper that reuses capacity when possible, minimizing allocations.
- `Seal(out, message, nonce, key)`:
  - derives Poly1305 one-time key from first Salsa20 block (`firstBlock[:32]`)
  - encrypts first up-to-32 plaintext bytes using remaining first-block keystream (`firstBlock[32:]`)
  - continues stream encryption with `counter[8] = 1` for subsequent blocks
  - computes Poly1305 over ciphertext and prepends tag.
- `Open(out, box, nonce, key)`:
  - rejects if `len(box) < Overhead`
  - recomputes Poly1305 key and verifies tag before decryption
  - same first-block/remaining-block split as `Seal`
  - returns `([]byte, bool)` success flag.

**Dependencies**
- `golang.org/x/crypto/salsa20/salsa`: `HSalsa20`, `XORKeyStream`.
- `golang.org/x/crypto/internal/poly1305`: tag generation/verification.
- `golang.org/x/crypto/internal/alias`: overlap detection (`AnyOverlap`) to prevent unsafe in-place aliasing.

**Integration role**
- Vendored cryptographic primitive under Buildah’s dependency tree, likely consumed indirectly by higher-level protocols/components needing symmetric authenticated encryption.
- Interoperability target is NaCl `secretbox`, so behavior and wire format are expected to match external implementations.

**Risks / pitfalls**
- Nonce uniqueness is caller responsibility; nonce reuse with same key is catastrophic.
- Message length is not hidden (no length confidentiality).
- API panics on invalid output/input overlap; callers must manage buffers carefully.
- Designed for “small messages”; large payload usage should be chunked externally.
- Security depends on correct caller sequencing and nonce management, not enforced by type system.

**Study notes**
- Useful pattern: derive MAC key from stream cipher keystream block 0, then start bulk stream at next block.
- `Open` verifies tag before decrypting remainder, reducing misuse risk in constrained implementations.
- The first 32-byte special handling is a performance/compatibility detail tied to Poly1305 key derivation from block 0.


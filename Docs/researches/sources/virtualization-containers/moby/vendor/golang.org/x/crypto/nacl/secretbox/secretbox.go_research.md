# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/nacl/secretbox/secretbox.go

Source group: `group-034247-8f49ca5dff87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/nacl/secretbox/secretbox.go`

### Purpose
Implements NaCl-compatible `secretbox` authenticated encryption for small messages using XSalsa20 (encryption) + Poly1305 (MAC). Provides two public operations:
- `Seal`: encrypt + authenticate
- `Open`: verify + decrypt

It is symmetric-key AE (shared 32-byte key), with a required unique 24-byte nonce per message.

### Important symbols / configuration
- `const Overhead = poly1305.TagSize`
  - Ciphertext expansion is fixed: 16 bytes (Poly1305 tag).
- `setup(subKey, counter, nonce, key)`
  - Derives XSalsa20 subkey via `HSalsa20` from first 16 nonce bytes.
  - Uses final 8 nonce bytes as stream counter nonce portion.
- `sliceForAppend(in, n)`
  - Append helper preserving existing bytes; may allocate if capacity insufficient.
- `Seal(out, message, nonce, key) []byte`
  - Generates first Salsa block, uses first 32 bytes as Poly1305 key.
  - Encrypts first up-to-32 bytes with remaining bytes from first block.
  - Sets `counter[8] = 1` before encrypting remainder with `XORKeyStream`.
  - Prepends MAC tag over ciphertext.
- `Open(out, box, nonce, key) ([]byte, bool)`
  - Rejects if `len(box) < Overhead`.
  - Recomputes Poly1305 key and verifies tag before decryption.
  - Decrypt flow mirrors `Seal`.

### Dependencies
- `golang.org/x/crypto/salsa20/salsa`
  - `HSalsa20`, `XORKeyStream`, constant `Sigma`.
- `golang.org/x/crypto/internal/poly1305`
  - `TagSize`, `Sum`, `Verify`.
- `golang.org/x/crypto/internal/alias`
  - `AnyOverlap` overlap checks to prevent unsafe aliasing between input/output buffers.

### Integration role
Vendored crypto primitive used by higher-level code needing NaCl secretbox interoperability. This file is low-level and policy-light: callers must manage nonce uniqueness, message sizing/chunking, and key lifecycle externally.

### Risks / gotchas
- Nonce reuse with same key is catastrophic (stream reuse + forgery risk).
- API panics on overlapping `out` and input buffers (`alias.AnyOverlap`), so caller buffer management must be correct.
- `Open` returns `(nil, false)` on auth failure; callers must check `bool` and never use plaintext on failure.
- Designed for small messages; large-message handling should be chunked by caller.

### Study notes
- Auth key derivation from first XSalsa20 block matches NaCl construction.
- Tag authenticates ciphertext (`box[TagSize:]`), not plaintext.
- Decrypt is strictly verify-then-decrypt (good misuse resistance against unauthenticated plaintext processing).
- Counter handling (`counter[8]=1`) aligns with consuming block 0 material for Poly1305 key + first message bytes, then continuing stream for remaining bytes.


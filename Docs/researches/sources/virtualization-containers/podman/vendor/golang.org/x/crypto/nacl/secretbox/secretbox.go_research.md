# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/nacl/secretbox/secretbox.go

Source group: `group-035801-286d9290f2b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/nacl/secretbox/secretbox.go`

**Purpose**
- Implements NaCl-compatible `secretbox` authenticated encryption for small messages.
- Uses XSalsa20 for encryption and Poly1305 for authentication (encrypt-then-MAC behavior via NaCl construction).
- Exposes two primary APIs: `Seal` (encrypt+tag) and `Open` (verify+decrypt).

**Important Symbols / Configuration**
- `const Overhead = poly1305.TagSize`: fixed per-message expansion (auth tag length).
- `setup(subKey, counter, nonce, key)`: derives XSalsa20 subkey via `HSalsa20`; maps 24-byte nonce into HSalsa20 nonce + 8-byte stream nonce.
- `sliceForAppend(in, n)`: append helper minimizing reallocations and returning writable tail.
- `Seal(out, message, nonce, key) []byte`:
  - Derives Poly1305 one-time key from first Salsa20 block.
  - Prepends tag, encrypts plaintext, computes tag over ciphertext, writes tag first.
  - Panics on invalid overlap between destination tail and `message`.
- `Open(out, box, nonce, key) ([]byte, bool)`:
  - Rejects short input (`len(box) < Overhead`).
  - Re-derives Poly1305 key, verifies tag before decrypting.
  - Returns `(nil, false)` on auth failure, panics on invalid overlap with `box`.

**Dependencies**
- `golang.org/x/crypto/salsa20/salsa`: `HSalsa20`, `XORKeyStream`.
- `golang.org/x/crypto/internal/poly1305`: tag generation/verification.
- `golang.org/x/crypto/internal/alias`: overlap detection safety checks.

**Integration Role**
- Vendored cryptographic primitive likely used by higher-level Podman/vendor components needing symmetric authenticated message protection.
- Low-level, allocation-conscious API intended for protocol/message layer use, not stream/file-at-once encryption.

**Risks / Constraints**
- Nonce uniqueness is mandatory per `(key, nonce)`; reuse breaks confidentiality/integrity.
- Message length is not hidden.
- API is for small chunked messages; large payload handling should be external chunking logic.
- Overlap misuse triggers panic (caller buffer management requirement).
- No associated data support in this API shape.

**Study Notes**
- First Salsa20 block is split: first 32 bytes become Poly1305 key, next bytes start payload keystream.
- `counter[8] = 1` advances to subsequent block for remaining payload.
- `Open` authenticates before decrypting, reducing unauthenticated plaintext exposure.


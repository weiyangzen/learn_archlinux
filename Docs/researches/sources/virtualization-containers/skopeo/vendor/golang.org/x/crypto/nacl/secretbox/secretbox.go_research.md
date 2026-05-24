# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/nacl/secretbox/secretbox.go

Source group: `group-037600-36a4453d4939`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/nacl/secretbox/secretbox.go`

**Purpose**
- Implements NaCl-compatible `secretbox` authenticated encryption for small messages using XSalsa20 (confidentiality) + Poly1305 (integrity/authenticity).
- Exposes `Seal` (encrypt+MAC) and `Open` (verify+decrypt) with fixed overhead (`16` bytes tag).

**Important symbols / configuration**
- `const Overhead = poly1305.TagSize`: ciphertext expansion per message.
- `setup(...)`: derives per-message `subKey` via `HSalsa20` from 24-byte nonce + 32-byte key; uses nonce tail as Salsa20 counter nonce.
- `sliceForAppend(...)`: append helper that reuses capacity when possible; central to allocation behavior.
- `Seal(...)`:
  - Derives Poly1305 one-time key from first Salsa20 block.
  - Encrypts first up-to-32 message bytes from leftover keystream bytes in that block.
  - Sets `counter[8] = 1` and encrypts remaining bytes via `XORKeyStream`.
  - Computes Poly1305 tag over ciphertext and prefixes tag.
- `Open(...)`:
  - Rejects short input (`len(box) < Overhead`).
  - Re-derives Poly1305 key, verifies tag before decryption.
  - Decrypts first partial block then remainder (same counter progression).
  - Returns `([]byte, bool)` success flag, no error type.
- Overlap safety: `alias.AnyOverlap` panic guards for invalid output/input aliasing.

**Dependencies**
- `golang.org/x/crypto/salsa20/salsa`: `HSalsa20`, `XORKeyStream`.
- `golang.org/x/crypto/internal/poly1305`: tag size, `Sum`, `Verify`.
- `golang.org/x/crypto/internal/alias`: overlap detection.
- No external state; all per-call local stack arrays.

**Integration role**
- Vendored crypto primitive likely used by higher-level secure transport/storage code in `skopeo` dependency tree.
- Provides a low-level building block where caller must manage nonce uniqueness and message chunking policy.

**Risks / sharp edges**
- Nonce reuse with same key is catastrophic (confidentiality/integrity break); library does not enforce uniqueness.
- Panics on overlapping buffers instead of returning errors.
- API shape (`bool` failure only) can hide failure reasons if callers do weak error handling.
- Designed for small messages; large-message use can create memory/processing pressure if caller ignores chunking guidance.

**Study notes**
- First 64-byte Salsa20 block is dual-purpose: first 32 bytes = Poly1305 key, next 32 bytes = early payload keystream.
- Authentication is ciphertext-based (Encrypt-then-MAC style in effect), and verification happens before decryption in `Open`.
- Counter jump via `counter[8] = 1` is important: block 0 consumed for key/initial bytes; remaining stream starts at block 1.


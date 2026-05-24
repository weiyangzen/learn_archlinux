# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/xts/xts.go

Source group: `group-035818-397ad67b226f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/xts/xts.go`

**Purpose**
- Implements XTS block-cipher mode (IEEE P1619-style) for sector-oriented storage encryption.
- Provides confidentiality only; explicitly no authentication/integrity protection.

**Important symbols / configuration**
- `type Cipher struct { k1, k2 cipher.Block }`: two-key XTS construction (`k1` for data blocks, `k2` for tweak derivation).
- `const blockSize = 16`: hard requirement; XTS here is only for 128-bit block ciphers.
- `NewCipher(cipherFunc, key)`:
  - Splits `key` into two halves and builds `k1`, `k2`.
  - Verifies `k1.BlockSize()==16`; returns error otherwise.
- `Encrypt(ciphertext, plaintext, sectorNum)` / `Decrypt(...)`:
  - Require full overlap or no overlap.
  - Require data length multiple of 16.
  - Derive initial tweak from little-endian `sectorNum`, encrypted under `k2`.
  - Per block: XOR with tweak -> block cipher op under `k1` -> XOR tweak; then `mul2(tweak)`.
- `mul2(tweak)`:
  - GF(2^128) doubling with reduction polynomial `x^128 + x^7 + x^2 + x + 1`.
- `tweakPool sync.Pool`:
  - Reuses `[16]byte` tweak buffers to reduce allocations.

**Dependencies**
- Standard: `crypto/cipher`, `encoding/binary`, `errors`, `sync`.
- Internal: `golang.org/x/crypto/internal/alias` for overlap safety checks.

**Integration role**
- Vendored crypto primitive for storage-layer encryption paths in Podman’s dependency tree.
- Acts as a low-level mode wrapper around a caller-supplied 16-byte-block cipher (commonly AES).

**Risks / constraints**
- No AE/authentication: ciphertext tampering can corrupt/randomize plaintext blocks.
- No ciphertext stealing: caller must pass sector sizes that are exact 16-byte multiples.
- API uses `panic` for misuse (size/overlap errors), so callers must pre-validate inputs.
- Comment says sectors must be `< 2^24` bytes, but this limit is documented rather than enforced in code.
- Key-size validation is delegated to `cipherFunc`; `NewCipher` does not independently enforce “double-key-length” beyond split-and-call behavior.
- Package marked frozen upstream; minimal expectation of future feature evolution.

**Study notes**
- Good file to understand XEX/XTS mechanics: tweak derivation (`k2`) and per-block tweak progression (`mul2`).
- Pay attention to little-endian sector encoding and byte-order assumptions in `mul2`, since interoperability depends on this exact layout.


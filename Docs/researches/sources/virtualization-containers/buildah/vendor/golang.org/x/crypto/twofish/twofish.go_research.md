# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/twofish/twofish.go

Source group: `group-028086-254a313e9a4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/twofish/twofish.go`

**Purpose**
- Implements the Twofish block cipher (16-byte block) in pure Go, vendored from `golang.org/x/crypto`.
- Provides key schedule generation plus single-block `Encrypt`/`Decrypt`.
- Explicitly marked **deprecated/legacy** in comments; included for compatibility, not new design use.

**Important symbols and configuration**
- Constants:
- `BlockSize = 16`
- `mdsPolynomial = 0x169`, `rsPolynomial = 0x14d` (GF polynomials used by MDS/RS math).
- Types:
- `type Cipher struct { s [4][256]uint32; k [40]uint32 }`  
  Precomputed keyed S-box tables (`s`) and round/pre/post-whitening subkeys (`k`).
- `type KeySizeError int` for invalid key lengths.
- Constructor:
- `NewCipher(key []byte) (*Cipher, error)` accepts only 16/24/32-byte keys.
- Core helpers:
- `gfMult`, `mdsColumnMult`, `h` implement finite-field operations and Twofish key-dependent S-box/subkey derivation.
- Block ops:
- `Encrypt(dst, src []byte)` and `Decrypt(dst, src []byte)` implement 16-round (8 loop iterations × 2 half-rounds) Twofish structure with whitening and rotations.

**Dependencies**
- Standard library only: `math/bits` (rotations), `strconv` (error formatting).
- Internal static tables in-file: `rs`, `sbox`.

**Integration role**
- Acts as a vendored `cipher.Block`-style primitive (has `BlockSize`, `Encrypt`, `Decrypt`) for code paths that still require Twofish.
- Likely consumed by higher-level modes in Go’s `crypto/cipher` ecosystem (CBC/CFB/etc.) elsewhere; this file itself is strictly primitive-level.

**Risks / caveats**
- Deprecated legacy algorithm path (project comment recommends AES-GCM or XChaCha20-Poly1305 instead).
- Not optimized; table-heavy implementation may be slower.
- Side-channel hardening is not claimed; table lookups are typically timing-sensitive on some platforms.
- `Encrypt`/`Decrypt` do not validate slice lengths; short buffers will panic.
- Raw block encryption misuse risk if callers process multiple blocks without a secure mode.

**Study notes**
- Key schedule path: RS-matrix compression of key bytes -> `S` words -> round subkeys (`k`) via `h` -> keyed S-box tables (`s`), with distinct logic for 128/192/256-bit keys.
- Round function uses byte-indexed lookups over four 32-bit tables plus rotations and additions; decryption inverts by reversing round key order and inverse rotation/XOR sequence.


# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/cast5/cast5.go

Source group: `group-035794-5d2461ab6599`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/cast5/cast5.go`

- **Purpose**
  - Implements the CAST5 (CAST-128) block cipher from RFC 2144.
  - Exposes a `Cipher` type with `NewCipher`, `Encrypt`, `Decrypt`, and `BlockSize`.
  - File-level docs explicitly mark CAST5 as legacy/insecure for new designs (64-bit block / Sweet32 risk).

- **Important Symbols / Configuration**
  - `const BlockSize = 8`, `const KeySize = 16`.
  - `type Cipher struct { masking [16]uint32; rotate [16]uint8 }`: precomputed round subkeys.
  - `NewCipher(key []byte)`: requires exactly 16-byte key, else error.
  - `Encrypt`/`Decrypt`: 16-round Feistel structure using `f1/f2/f3` in RFC-defined order.
  - `keySchedule(...)`: derives 32 words; first 16 become masking keys, next 16 (masked with `0x1f`) become rotation keys.
  - `schedule`, `keyScheduleA`, `keyScheduleB`: data-driven encoding of RFC key-schedule equations.
  - `sBox [8][256]uint32`: static S-box tables used by both key schedule and round functions.

- **Dependencies**
  - Standard library only: `errors` (key-length validation), `math/bits` (`RotateLeft32`).
  - No external runtime dependencies inside this file; self-contained crypto primitive logic and tables.

- **Integration Role**
  - Vendored `golang.org/x/crypto/cast5` implementation inside Podman’s tree.
  - Likely a compatibility-only primitive consumed indirectly by higher-level legacy crypto flows in vendored code.
  - `Cipher` methods match Go block-cipher shape (`BlockSize`, `Encrypt`, `Decrypt`) for use with block modes elsewhere.

- **Risks / Caveats**
  - **Security posture**: legacy cipher with 64-bit block size; unsafe for modern high-volume encryption.
  - **Hard-coded key length**: only 128-bit keys accepted, so variable CAST5 key sizes are not supported here.
  - **Side-channel profile**: table lookups indexed by secret-dependent data (typical non-constant-time software S-box design).
  - **API sharp edges**: `Encrypt`/`Decrypt` assume at least 8-byte `src` and `dst`; short buffers panic (caller responsibility).

- **Study Notes**
  - Read `Encrypt` and `Decrypt` together to see exact reverse round ordering.
  - Focus on `keySchedule` + `schedule` tables: they compactly implement RFC formulas without handwritten per-round code.
  - `f1`, `f2`, `f3` directly map to RFC 2144 §2.2; good anchor points for correctness tracing.
  - The largest maintenance burden is correctness of `schedule` metadata and `sBox` constants, not control flow logic.


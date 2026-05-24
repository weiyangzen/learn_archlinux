# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/cast5/cast5.go

Source group: `group-037595-e9b5e953f42e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/cast5/cast5.go`

- **Purpose**
  - Implements the CAST5 block cipher (RFC 2144) as a vendored Go package.
  - Exposes a `Cipher` type compatible with Go’s block-cipher pattern (`BlockSize()`, `Encrypt()`, `Decrypt()`).
  - File-level docs explicitly mark CAST5 as legacy/insecure for new designs (64-bit block, Sweet32 risk).

- **Important symbols / configuration**
  - `const BlockSize = 8`, `const KeySize = 16`: fixed 64-bit block, fixed 128-bit key input.
  - `type Cipher struct { masking [16]uint32; rotate [16]uint8 }`: expanded round keys (16 masking subkeys + 16 rotation subkeys).
  - `NewCipher(key []byte)`: enforces exactly 16-byte keys; returns error otherwise.
  - `Encrypt` / `Decrypt`: fully unrolled 16-round Feistel flow using `f1/f2/f3`; decrypt reverses round order.
  - `keySchedule(...)`: table-driven key expansion via `schedule` (`keyScheduleA`/`keyScheduleB`) and `sBox`.
  - `f1`, `f2`, `f3`: CAST5 round functions using `bits.RotateLeft32`.
  - `sBox`: 8 static 256-entry S-box tables (core algorithm constants).

- **Dependencies**
  - Standard library only: `errors`, `math/bits`.
  - No external runtime deps in this file; all crypto constants are embedded.

- **Integration role**
  - Vendored under Skopeo’s dependency tree to pin `golang.org/x/crypto/cast5` behavior/version.
  - Likely used only by legacy-compatible code paths in transitive deps; this file itself is a low-level primitive, not protocol logic.

- **Risks / caveats**
  - **Security**: 64-bit block cipher is vulnerable to birthday-bound traffic attacks in long sessions; unsuitable for new secure systems.
  - **Side-channel profile**: heavy table lookups (`sBox[...]`) are not constant-time on typical CPUs.
  - **API misuse risk**: `Encrypt`/`Decrypt` assume `src`/`dst` are at least 8 bytes; short slices will panic.
  - **Interoperability constraint**: implementation accepts only 16-byte keys, while CAST5 historically allowed shorter keys.

- **Study notes**
  - Good file for learning Feistel ciphers with explicit round unrolling and endian packing/unpacking.
  - Key schedule is encoded as data tables instead of symbolic formulas from RFC text; map comments to table indices when auditing.
  - Note the split of subkeys: first 16 words for masking, next 16 words reduced to 5-bit rotates (`& 0x1f`).


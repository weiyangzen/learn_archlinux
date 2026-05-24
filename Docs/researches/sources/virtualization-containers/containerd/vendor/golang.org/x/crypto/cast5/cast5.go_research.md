# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/cast5/cast5.go

Source group: `group-029106-3bd23e284fec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/cast5/cast5.go`

- **Purpose**
  - Implements the CAST5 block cipher (RFC 2144) as a Go `cipher.Block`-style type (`Cipher` with `BlockSize`, `Encrypt`, `Decrypt`).
  - Includes explicit deprecation/security warning: legacy-only, 64-bit block cipher vulnerable to Sweet32-class birthday attacks.

- **Important symbols / configuration**
  - `const BlockSize = 8`: 64-bit block size.
  - `const KeySize = 16`: requires exactly 128-bit keys in this implementation.
  - `type Cipher struct { masking [16]uint32; rotate [16]uint8 }`: round subkeys.
  - `NewCipher(key []byte)`: validates key length and runs key schedule.
  - `Encrypt` / `Decrypt`: 16-round Feistel structure using `f1`, `f2`, `f3` in fixed round order (reverse order for decrypt).
  - `keySchedule(...)`: derives 32 intermediate subkeys (`k`), then maps first 16 to masking keys and low 5 bits of last 16 to rotation amounts.
  - `schedule` (`keyScheduleA`/`keyScheduleB`): data-driven encoding of RFC key expansion equations.
  - `sBox [8][256]uint32`: static CAST5 S-box tables.

- **Dependencies**
  - Standard library only: `errors` (key length error), `math/bits` (`RotateLeft32`).
  - No runtime external I/O or platform hooks; pure computation on byte/word arrays.

- **Integration role**
  - Core primitive implementation within vendored `golang.org/x/crypto/cast5`.
  - Likely consumed indirectly by higher-level legacy crypto code that needs CAST5 compatibility (inference from vendor path and package role).

- **Risks / caveats**
  - Cryptographic risk: 64-bit block size; not suitable for modern high-volume secure encryption.
  - No authentication: block cipher primitive only; misuse without secure mode/MAC is dangerous.
  - Table lookups are data-dependent (`sBox[...]`), so constant-time behavior is not guaranteed.
  - API assumes caller provides full 8-byte `src`/`dst`; short slices will panic.
  - Interop limitation: fixed 16-byte key here, while CAST5 variants may allow shorter keys.

- **Study notes**
  - The key schedule is the hardest part; `schedule` compresses RFC formulas into index tables.
  - `x := []byte{6, 7, 4, 5}` controls which S-box is used for one term in schedule step A.
  - Round functions differ only in combine ops around the rotated intermediate `I`:
    - `f1`: `((S1 ^ S2) - S3) + S4`
    - `f2`: `((S1 - S2) + S3) ^ S4`
    - `f3`: `((S1 + S2) ^ S3) - S4`


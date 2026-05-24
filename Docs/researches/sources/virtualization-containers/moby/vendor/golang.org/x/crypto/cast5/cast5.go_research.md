# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/cast5/cast5.go

Source group: `group-034237-a9ab9dfd93e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/cast5/cast5.go`

### Purpose
Implements the CAST5 (RFC 2144) block cipher in Go as a `cipher.Block`-style type (`Cipher`), with explicit deprecation warnings: this is legacy crypto kept for compatibility, not modern security.

### Important symbols / configuration
- `const BlockSize = 8`: 64-bit block size (core reason for Sweet32/birthday-bound weakness).
- `const KeySize = 16`: this implementation requires exactly 16-byte keys.
- `type Cipher struct { masking [16]uint32; rotate [16]uint8 }`: stores 16 round subkeys (masking + rotate).
- `NewCipher(key []byte)`: validates fixed key length, runs key schedule.
- `Encrypt` / `Decrypt`: 16-round Feistel network using `f1`, `f2`, `f3` in RFC order (reverse order for decrypt).
- `keySchedule(...)`: derives 32 intermediate words, maps first 16 to `masking`, last 16 low 5 bits to rotation counts.
- `schedule` + `keyScheduleA/B`: encoded “magic” indices for key expansion steps.
- `sBox [8][256]uint32`: static S-box tables used by both round functions and key schedule.

### Dependencies
- Standard library only: `errors`, `math/bits`.
- No external runtime dependency besides Go primitives; heavy reliance on table lookups.

### Integration role
- Vendored crypto primitive that supplies CAST5 block encryption for legacy protocol compatibility inside the broader Moby vendor tree.
- Self-contained implementation: key expansion + block transform live in this file (with embedded constants).

### Risks / caveats
- Cryptographic risk: CAST5 is legacy; 64-bit blocks are vulnerable at scale (Sweet32 class issues).
- API safety risk: `Encrypt`/`Decrypt` do not check `src`/`dst` lengths; short slices will panic.
- Side-channel risk: S-box indexing is data-dependent (not constant-time behavior).
- Interop constraint: only accepts 16-byte keys, so non-128-bit CAST5 variants are unsupported by this API.

### Study notes
- Good reference implementation of a Feistel cipher with distinct round functions and reversed decryption schedule.
- Key schedule encoding (`schedule`, `keyScheduleA/B`) is compact but hard to read; map comments directly to RFC key-expansion equations when auditing.
- Rotation subkeys are intentionally masked with `& 0x1f` (0–31), matching 32-bit rotate semantics.


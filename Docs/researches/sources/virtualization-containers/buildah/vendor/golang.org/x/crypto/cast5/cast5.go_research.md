# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/cast5/cast5.go

Source group: `group-028064-a7a530a56ad2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/cast5/cast5.go`

### Purpose
Implements the legacy CAST5 (CAST-128) block cipher core in Go: key setup, 8-byte block encrypt/decrypt, round functions, and embedded S-box constants per RFC 2144.

### Important symbols / configuration
- `const BlockSize = 8`: CAST5 operates on 64-bit blocks.
- `const KeySize = 16`: this implementation only accepts 128-bit keys.
- `type Cipher struct { masking [16]uint32; rotate [16]uint8 }`: expanded round subkeys.
- `NewCipher(key []byte)`: validates fixed key length and runs `keySchedule`.
- `Encrypt(dst, src []byte)` / `Decrypt(dst, src []byte)`: 16-round Feistel network with `f1/f2/f3`.
- `keySchedule(...)` + `schedule` tables: data-driven translation of RFC key expansion equations.
- `f1/f2/f3`: CAST5 nonlinear round functions using rotate/add/xor/sub patterns.
- `sBox [8][256]uint32`: static lookup tables used in key schedule and rounds.

### Dependencies
- Standard library only: `errors`, `math/bits`.
- No dynamic config, no external IO/state.
- Implicitly intended for `crypto/cipher.Block` consumers (method set matches block cipher interface behavior).

### Integration role
Vendored crypto primitive for compatibility with systems/protocols that still require CAST5. Other code can wrap it in block modes (CBC/CFB/etc.) via `crypto/cipher`.

### Risks / caveats
- Security risk by design: 64-bit block size is vulnerable to Sweet32-style birthday attacks at moderate traffic volumes.
- API safety: `Encrypt/Decrypt` do not check `len(src)`/`len(dst)`; short buffers panic.
- Fixed 16-byte key requirement may reject valid CAST5 deployments using shorter keys.
- Table-based implementation is not constant-time; potential side-channel exposure on shared hardware.
- Vendor drift risk: local copy may miss upstream fixes unless manually updated.

### Study notes
- Read this in three passes: `NewCipher`/`Encrypt`/`Decrypt` flow, then `keySchedule`, then `f1/f2/f3`.
- The key schedule’s `schedule` arrays are the critical “spec mapping” artifact; understanding byte-index addressing (`a[i]`, `b[i]`) makes the rest straightforward.
- Validate behavior with RFC 2144 known-answer tests before any refactor/perf change.


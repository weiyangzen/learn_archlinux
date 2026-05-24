# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_amd64.go

Source group: `group-035810-ffd68503c93f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/salsa20/salsa/hsalsa20.go`
- **Purpose**: Implements HSalsa20 core (20 rounds) to derive a 32-byte subkey from `(key, 16-byte input, 16-byte constant)`. Exposes low-level primitive in `package salsa`.
- **Important symbols/config**:
  - `Sigma`: fixed Salsa20 constant `"expand 32-byte k"`.
  - `HSalsa20(out, in, k, c)`: loads little-endian words, runs double-round loop (`i += 2` up to 20), writes selected state words (not full 64-byte block).
- **Dependencies**: `math/bits.RotateLeft32` for word rotation.
- **Integration role**: Subkey-derivation building block used by higher-level Salsa-family constructions (not an end-user API by itself).
- **Risks**:
  - Low-level API is easy to misuse (nonce/counter layout mistakes, wrong constant).
  - Package-level deprecation warning indicates safer AEAD alternatives should be preferred.
- **Study notes**:
  - Compare output word selection (`x0,x5,x10,x15,x6,x7,x8,x9`) vs Salsa20 core output to understand HSalsa20’s role.
  - Endianness is explicit byte packing/unpacking throughout.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/salsa20/salsa/salsa208.go`
- **Purpose**: Implements Salsa20/8 core (`Core208`) on a 64-byte input state, returning 64-byte output.
- **Important symbols/config**:
  - `Core208(out, in)`: 8-round variant (`for i := 0; i < 8; i += 2`), with feed-forward add (`x += j`) before serialization.
  - Supports in-place operation (`out` and `in` may alias).
- **Dependencies**: `math/bits.RotateLeft32`.
- **Integration role**: Utility primitive for components that require reduced-round Salsa core; separate from the normal Salsa20/20 stream path.
- **Risks**:
  - Reduced rounds are a security/performance tradeoff; callers must intentionally choose this variant.
  - Same endianness/counter-layout sensitivity as other low-level crypto code.
- **Study notes**:
  - Structurally mirrors Salsa20 core but with `8` rounds instead of `20`.
  - Useful reference for testing round-count-dependent behavior.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_amd64.go`
- **Purpose**: amd64 fast-path Go wrapper for assembly Salsa20/20 XOR keystream.
- **Important symbols/config**:
  - Build tag: `amd64 && !purego && gc`.
  - `salsa2020XORKeyStream(...)` declared with `//go:noescape`, implemented in `.s`.
  - `XORKeyStream(out, in, counter, key)` checks zero-length, bounds-check-hints `out`, then calls assembly.
- **Dependencies**: Requires matching symbol in `salsa20_amd64.s`.
- **Integration role**: Public `XORKeyStream` entrypoint on supported amd64 builds.
- **Risks**:
  - Requires strict overlap contract (“entirely overlap or not at all”).
  - Architecture/compiler gated; behavior parity with generic path is critical.
- **Study notes**:
  - Minimal wrapper; all algorithmic complexity is in assembly file.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_amd64.s`
- **Purpose**: Generated SSE2 assembly implementation of Salsa20/20 stream XOR for amd64.
- **Important symbols/config**:
  - Generated file (`DO NOT EDIT`), build tag matches amd64 Go wrapper.
  - Entry: `TEXT ·salsa2020XORKeyStream(SB), $456-40`.
  - Uses SIMD (`X0..X15`, `PADDL`, `PXOR`, `PSLLL/PSRLL`, `PSHUFL`) and processes:
    - Large blocks path (`>=256` bytes, 4 blocks/iteration).
    - Tail paths (`1..255`, `>=64`, `<64`) with copy handling.
  - Embeds Salsa constants and updates counter words in state.
- **Dependencies**: Called only via `salsa20_amd64.go`; relies on SSE2-capable amd64 runtime.
- **Integration role**: Performance-critical backend for `XORKeyStream`.
- **Risks**:
  - Hard to audit/modify manually; generated-source pipeline must be trusted.
  - Subtle bugs possible around tail handling, counter increment, or aliasing assumptions.
  - Portability limited to tagged platform/compiler conditions.
- **Study notes**:
  - Read alongside `salsa20_ref.go` to map SIMD operations to round function.
  - Keep generator (`salsa20_amd64_asm.go`) as source of truth for maintenance.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_noasm.go`
- **Purpose**: Non-amd64 / purego / non-gc fallback entrypoint.
- **Important symbols/config**:
  - Build tag: `!amd64 || purego || !gc`.
  - `XORKeyStream` delegates directly to `genericXORKeyStream`.
- **Dependencies**: `genericXORKeyStream` in `salsa20_ref.go`.
- **Integration role**: Ensures functional availability when assembly fast-path is unavailable.
- **Risks**:
  - Slower than assembly; could matter for high-throughput workloads.
- **Study notes**:
  - Clean separation of API from implementation by build tags.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_ref.go`
- **Purpose**: Reference/pure-Go Salsa20/20 implementation and generic stream-XOR loop.
- **Important symbols/config**:
  - `const rounds = 20`.
  - `core(...)`: Salsa20 block function (16-word state, 20 rounds, feed-forward, LE serialize).
  - `genericXORKeyStream(...)`: block-by-block XOR; copies `counter` to local `counterCopy`; increments bytes `8..15` as block counter.
- **Dependencies**: `math/bits.RotateLeft32`; `Sigma` constant from package.
- **Integration role**: Correctness baseline and fallback implementation used by `salsa20_noasm.go`; logical spec mirror for assembly.
- **Risks**:
  - Counter management is byte-level and easy to misuse if caller provides malformed initial counter/nonce layout.
  - No built-in authentication; stream cipher misuse (nonce reuse) is catastrophic at call-site level.
- **Study notes**:
  - `counter` argument is treated as raw 16-byte nonce+counter; increment occurs only in local copy, not written back to caller.
  - Good anchor for test-vector validation against assembly path.


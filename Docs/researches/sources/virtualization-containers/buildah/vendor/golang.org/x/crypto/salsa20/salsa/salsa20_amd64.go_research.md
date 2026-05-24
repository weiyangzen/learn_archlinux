# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_amd64.go

Source group: `group-028080-be9d5dababf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/salsa20/salsa/hsalsa20.go`
- **Purpose**: Implements HSalsa20 core transform (20 rounds) to derive a 32-byte subkey from a 32-byte key, 16-byte input, and 16-byte constant.
- **Important symbols/config**:
  - `Sigma`: Salsa20 256-bit key constant (`"expand 32-byte k"`).
  - `HSalsa20(out, in, k, c)`: little-endian load of 16 state words, Salsa quarter-round schedule, outputs selected words (`x0,x5,x10,x15,x6,x7,x8,x9`) as 32 bytes.
- **Dependencies**: `math/bits.RotateLeft32`; no external package coupling beyond stdlib.
- **Integration role**: Low-level primitive used by higher-level Salsa-family constructions (notably extended-nonce designs) rather than direct application code.
- **Risks**:
  - Package is explicitly deprecated for new applications; misuse risk is high if called directly.
  - Very sensitive to endian/layout correctness; any modification can silently break compatibility/security.
- **Study notes**: Output is *not* full Salsa block output; it is a subkey extraction mapping specific state positions after rounds.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/salsa20/salsa/salsa208.go`
- **Purpose**: Implements Salsa20/8 core (`Core208`) on a 64-byte block.
- **Important symbols/config**:
  - `Core208(out, in)`: runs 8 rounds (`for i := 0; i < 8; i += 2`), then adds original state (`j*`) back (feed-forward), serializes 64-byte output.
- **Dependencies**: `math/bits.RotateLeft32`.
- **Integration role**: Exposes reduced-round core primitive; separate from full Salsa20 stream function.
- **Risks**:
  - Reduced-round variant has different security/performance tradeoff; incorrect substitution for Salsa20/20 would be a cryptographic regression.
  - Byte-order/state-index handling must stay exact for test-vector compatibility.
- **Study notes**: Structurally mirrors `core` in `salsa20_ref.go` but with fixed 8 rounds and 64-byte in/out-only API.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_amd64.go`
- **Purpose**: amd64+gc non-purego dispatch wrapper to assembly Salsa20 keystream XOR.
- **Important symbols/config**:
  - Build tag: `amd64 && !purego && gc`.
  - External symbol: `salsa2020XORKeyStream` (implemented in `.s`).
  - `XORKeyStream(out, in, counter, key)`: empty-input fast return, bounds check `_ = out[len(in)-1]`, assembly call.
- **Dependencies**: ABI contract with `salsa20_amd64.s`.
- **Integration role**: Platform-optimized entrypoint chosen by Go build constraints.
- **Risks**:
  - Assumes caller obeys overlap rule (“entirely or not at all”); partial overlap is unsafe.
  - Correctness/security depend on exact asm ABI and counter semantics.
- **Study notes**: This file is glue only; cryptographic logic lives in assembly.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_amd64.s`
- **Purpose**: Generated SSE2 assembly implementation of Salsa20/20 `XORKeyStream` for amd64.
- **Important symbols/config**:
  - Generated file (`go run salsa20_amd64_asm.go ...`), marked “DO NOT EDIT”.
  - Build tag: `amd64 && !purego && gc`.
  - Function: `·salsa2020XORKeyStream(out, in, n, nonce, key)`.
  - Uses `"expand 32-byte k"` constants, vectorized round operations, and separate paths for:
    - `>=256` bytes (4 blocks parallel),
    - `1..255` bytes,
    - `<64` bytes with temporary copy handling.
  - Increments 64-bit block counter in nonce/counter state (bytes 8..15 equivalent state words).
- **Dependencies**: Go assembler, SSE2 instruction set, Go calling convention.
- **Integration role**: Performance-critical backend for amd64 runtime path.
- **Risks**:
  - Hand/auto-generated vector asm is hard to audit; subtle counter or shuffle bugs are catastrophic.
  - CPU feature assumption (SSE2) must hold for target runtime.
  - Regeneration workflow must be preserved; manual edits can be lost or diverge.
- **Study notes**: Keep in sync with reference algorithm/tests; treat as derived artifact from generator source.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_noasm.go`
- **Purpose**: Non-amd64/purego/non-gc fallback dispatcher.
- **Important symbols/config**:
  - Build tag: `!amd64 || purego || !gc`.
  - `XORKeyStream(...)` delegates directly to `genericXORKeyStream`.
- **Dependencies**: `genericXORKeyStream` from `salsa20_ref.go`.
- **Integration role**: Portability path when assembly backend is unavailable.
- **Risks**: Performance-only risk versus asm path; behavior must remain byte-for-byte identical.
- **Study notes**: Minimal shim ensures API parity across build targets.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_ref.go`
- **Purpose**: Reference Go implementation of Salsa20/20 core and generic stream XOR routine.
- **Important symbols/config**:
  - `const rounds = 20`.
  - `core(out, in, k, c)`: Salsa20 core with feed-forward addition and 64-byte serialization.
  - `genericXORKeyStream(out, in, counter, key)`:
    - Copies `counter` into local `counterCopy`.
    - Generates 64-byte keystream blocks via `core(..., &Sigma)`.
    - XORs into output.
    - Increments counter bytes `8..15` little-endian after each full block.
- **Dependencies**: `math/bits`; `Sigma` from `hsalsa20.go`.
- **Integration role**: Canonical logic and fallback implementation; also behavioral reference for asm.
- **Risks**:
  - Counter is incremented on local copy; caller’s `counter` is not updated by this function, which can surprise integrators expecting in-place advancement.
  - Raw stream cipher API is misuse-prone (nonce/counter reuse is fatal).
- **Study notes**: This file defines the semantics the assembly path must match, including byte layout and counter increment behavior.


# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_amd64.go

Source group: `group-037608-a740806d5b11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/salsa20/salsa/hsalsa20.go`

- **Purpose**: Implements `HSalsa20`, the HSalsa20 core transform (20 rounds) producing a 32-byte subkey from `(16-byte input, 32-byte key, 16-byte constant)`. Also defines `Sigma` (`"expand 32-byte k"`).
- **Important symbols/config**:
  - `Sigma`: standard Salsa20 constant for 256-bit keys.
  - `HSalsa20(out, in, k, c)`: loads little-endian words, runs Salsa quarter-round schedule, outputs selected state words (`x0,x5,x10,x15,x6,x7,x8,x9`) as 32 bytes.
- **Dependencies**: `math/bits.RotateLeft32`.
- **Integration role**: Low-level primitive used for key derivation/subkeying in Salsa-family constructions (e.g., XSalsa-style flows), not a full encrypt/decrypt API by itself.
- **Risks**:
  - Package-level deprecation warns this is unsafe low-level crypto surface for new apps.
  - No misuse resistance/authentication; caller must supply correct constants/nonces and composition.
- **Study notes**:
  - State mapping is manual and little-endian throughout.
  - Unlike Salsa20 core output (64 bytes with feed-forward), HSalsa20 exports selected internal words only.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/salsa20/salsa/salsa208.go`

- **Purpose**: Implements `Core208`, the Salsa20/8 core on a 64-byte state.
- **Important symbols/config**:
  - `Core208(out, in)`: 8 rounds (`for i := 0; i < 8; i += 2`), then feed-forward add original state (`x += j`), serialize 64-byte output.
- **Dependencies**: `math/bits.RotateLeft32`.
- **Integration role**: Exposes reduced-round Salsa core for consumers needing Salsa20/8 specifically; separate from the normal `XORKeyStream` Salsa20/20 path.
- **Risks**:
  - Reduced-round primitive can be misapplied if caller assumes Salsa20/20 strength.
  - Raw core function has no nonce/counter management or AEAD guarantees.
- **Study notes**:
  - Quarter-round schedule matches Salsa structure; only round count differs.
  - Input/output may alias safely by API contract.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_amd64.go`

- **Purpose**: amd64 Go wrapper selecting assembly fast path for Salsa20 stream XOR.
- **Important symbols/config**:
  - Build tags: `amd64 && !purego && gc`.
  - `salsa2020XORKeyStream(...)` declared with `//go:noescape`, implemented in `.s`.
  - `XORKeyStream(out, in, counter, key)` performs empty check, bounds hint `_ = out[len(in)-1]`, then calls asm.
- **Dependencies**: Depends on `salsa20_amd64.s` symbol and Go compiler/runtime ABI expectations.
- **Integration role**: Architecture-specific dispatch target replacing generic implementation on supported builds.
- **Risks**:
  - Correctness depends on assembly ABI and overlap assumptions (“overlap entirely or not at all”).
  - Any mismatch between wrapper and asm calling convention would be critical.
- **Study notes**:
  - Wrapper is intentionally minimal; all cryptographic work is in assembly.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_amd64.s`

- **Purpose**: Generated SSE2 assembly implementation of `salsa2020XORKeyStream` for amd64 performance.
- **Important symbols/config**:
  - Generated file (`DO NOT EDIT`), build tags match amd64 Go wrapper.
  - Requires SSE2.
  - Two main paths:
    - `BYTESATLEAST256`: vectorized multi-block processing (4x64-byte blocks per iteration).
    - `BYTESBETWEEN1AND255`: smaller-size handling with 64-byte block loop/tail logic.
  - Maintains counter in state words and increments across blocks.
- **Dependencies**:
  - Go assembler toolchain/ABI.
  - CPU SSE2 support.
  - Called only through `salsa20_amd64.go`.
- **Integration role**: High-throughput backend for package `XORKeyStream` on eligible platforms.
- **Risks**:
  - Complex handwritten/generated SIMD code is hard to audit and maintain manually.
  - Platform- and assembler-specific behavior can regress with toolchain/ABI changes.
  - No authenticity/integrity; stream cipher XOR only.
- **Study notes**:
  - Uses stack-aligned workspace and shuffle-heavy lane arrangement to parallelize Salsa rounds.
  - Handles short tails by temporary-copy strategy when `<64` bytes.

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_noasm.go`

- **Purpose**: Fallback `XORKeyStream` entrypoint when asm is unavailable.
- **Important symbols/config**:
  - Build tags: `!amd64 || purego || !gc`.
  - `XORKeyStream` delegates directly to `genericXORKeyStream`.
- **Dependencies**: `genericXORKeyStream` from `salsa20_ref.go`.
- **Integration role**: Ensures portable behavior across non-amd64, purego, or non-gc builds.
- **Risks**:
  - Performance-only downside versus asm path; functional behavior should match.
- **Study notes**:
  - Clear separation of dispatch (this file) vs algorithm (reference file).

## `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_ref.go`

- **Purpose**: Reference Salsa20/20 core and generic stream-XOR implementation.
- **Important symbols/config**:
  - `const rounds = 20`.
  - `core(out, in, k, c)`: Salsa20 core (20 rounds + feed-forward).
  - `genericXORKeyStream(out, in, counter, key)`:
    - Copies `counter` into local `counterCopy` (does not mutate caller’s counter).
    - Generates 64-byte keystream blocks via `core(..., &Sigma)`.
    - XORs block with input.
    - Increments counter bytes `8..15` little-endian (nonce+block-counter layout expected by caller).
- **Dependencies**: `math/bits`, `Sigma` constant.
- **Integration role**: Canonical portable implementation and semantic baseline for asm path equivalence.
- **Risks**:
  - API misuse risk: stream cipher without authentication; nonce/counter reuse is catastrophic.
  - Non-obvious behavior: passed-in `counter` isn’t updated externally due to local copy.
- **Study notes**:
  - `core` and `HSalsa20` share quarter-round structure but differ in output construction/use case.
  - Counter increment logic is byte-wise carry propagation over upper 8 bytes.


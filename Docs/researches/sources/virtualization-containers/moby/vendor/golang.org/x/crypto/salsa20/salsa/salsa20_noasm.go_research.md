# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_noasm.go

Source group: `group-034253-3683d7decfd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/salsa20/salsa/hsalsa20.go`
- **Purpose:** Implements `HSalsa20`, the 20-round HSalsa20 core that maps `(16-byte input, 32-byte key, 16-byte constant)` to a 32-byte output subkey material.
- **Important symbols/config:**
  - `Sigma`: fixed Salsa20 constant `"expand 32-byte k"`.
  - `HSalsa20(...)`: loads little-endian words, runs Salsa quarter-round schedule for 20 rounds, emits selected state words (`x0,x5,x10,x15,x6,x7,x8,x9`) as 32 bytes.
- **Dependencies:** `math/bits.RotateLeft32`; no external runtime deps.
- **Integration role:** Low-level primitive for higher-level Salsa-family constructions (not AEAD by itself). In vendored `x/crypto`, this is a building block, not an end-user API.
- **Risks:** Package header marks this API as deprecated/unsafe for new apps; misuse (wrong nonce/input domain separation) can break security. Endianness and word-position mapping are correctness-critical.
- **Study notes:** HSalsa20 differs from Salsa20 block core by output selection and no final feed-forward addition to original state words.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/salsa20/salsa/salsa208.go`
- **Purpose:** Implements `Core208`, the Salsa20/8 core on a 64-byte state (8 rounds total).
- **Important symbols/config:**
  - `Core208(out, in *[64]byte)`.
  - Executes 8-round schedule (`for i := 0; i < 8; i += 2`) then does feed-forward (`x += j`) and serializes little-endian.
- **Dependencies:** `math/bits.RotateLeft32`.
- **Integration role:** Exposes reduced-round core for callers that need Salsa20/8 specifically; separate from full Salsa20 stream `XORKeyStream`.
- **Risks:** Reduced-round variant is not interchangeable with full Salsa20/20; accidental substitution weakens security margin.
- **Study notes:** Structure mirrors full core logic in `salsa20_ref.go`, with only round-count difference and full 64-byte output.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_amd64.go`
- **Purpose:** amd64 Go wrapper that routes `XORKeyStream` to assembly implementation.
- **Important symbols/config:**
  - Build tag: `amd64 && !purego && gc`.
  - `salsa2020XORKeyStream(...)` declared with `//go:noescape`, implemented in `.s`.
  - `XORKeyStream(...)` fast-path returns on empty input; performs bounds-check idiom `_ = out[len(in)-1]`.
- **Dependencies:** Go assembler symbol from `salsa20_amd64.s`.
- **Integration role:** Architecture-specific dispatch point for high-performance Salsa20/20 stream XOR.
- **Risks:** Caller must satisfy overlap contract (“entirely overlap or not at all”); `out` shorter than `in` panics via bounds check.
- **Study notes:** Counter passed as raw 16 bytes (nonce + block counter), consistent with generic path semantics.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_amd64.s`
- **Purpose:** Auto-generated SSE2-optimized Salsa20/20 keystream XOR kernel for amd64.
- **Important symbols/config:**
  - Entry: `TEXT ·salsa2020XORKeyStream(SB), $456-40`.
  - Requires SSE2; has two major paths:
    - `BYTESATLEAST256`: vectorized multi-block processing (4×64-byte blocks).
    - `BYTESBETWEEN1AND255`: smaller-buffer path with optional temporary copy for `<64` bytes.
  - Hardcodes Salsa constants (`0x61707865`, etc.) and performs quarter-round rotations via shifts/xors.
- **Dependencies:** Go assembler + x86 SIMD instructions; called by `salsa20_amd64.go`.
- **Integration role:** Performance-critical backend replacing generic Go loop on supported builds.
- **Risks:** High complexity and low readability; correctness relies on generator and exact register/shuffle choreography. Tail-copy logic and overlap handling are subtle.
- **Study notes:** File is generated (`DO NOT EDIT`); safest maintenance path is generator changes + regeneration, not manual patching.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_noasm.go`
- **Purpose:** Non-amd64 / purego / non-gc fallback entrypoint for `XORKeyStream`.
- **Important symbols/config:**
  - Build tag: `!amd64 || purego || !gc`.
  - `XORKeyStream(...)` delegates directly to `genericXORKeyStream(...)`.
- **Dependencies:** `genericXORKeyStream` in `salsa20_ref.go`.
- **Integration role:** Ensures functional portability when assembly path is unavailable.
- **Risks:** Slower than SIMD path; behavior should remain wire-compatible with asm implementation.
- **Study notes:** This file is minimal by design; semantic source of truth is the generic implementation.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/salsa20/salsa/salsa20_ref.go`
- **Purpose:** Reference/generic Salsa20/20 implementation and generic stream XOR routine.
- **Important symbols/config:**
  - `const rounds = 20`.
  - `core(...)`: Salsa20 core over key/counter/constant with feed-forward and 64-byte serialization.
  - `genericXORKeyStream(...)`: generates 64-byte keystream blocks, XORs with input, increments counter bytes `8..15` (little-endian block counter region), handles tail block.
  - Uses `Sigma` as constant.
- **Dependencies:** `math/bits.RotateLeft32`; internal `Sigma`.
- **Integration role:** Canonical portable implementation; fallback target for `salsa20_noasm.go` and baseline for asm parity.
- **Risks:** Counter is incremented on an internal copy (`counterCopy`), not written back to caller; callers needing progressive streaming must manage next counter externally. Incorrect nonce/counter management remains the main misuse hazard.
- **Study notes:** Good file for algorithm comprehension and test-vector reasoning; structure is clear and mirrors Salsa specification directly.


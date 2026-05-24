# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blake2b/blake2bAVX2_amd64.go

Source group: `group-034235-8f704234085d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blake2b/blake2b.go`
- **Purpose:** Core BLAKE2b API and state machine (`hash.Hash`) for fixed-size digests (1..64 bytes), keyed MAC mode, checksum helpers, and digest state marshal/unmarshal.
- **Important symbols/config:**
  - Constants: `BlockSize=128`, `Size=64`, `Size384=48`, `Size256=32`.
  - Constructors: `New`, `New256`, `New384`, `New512`; one-shot helpers: `Sum256/384/512`.
  - Validation errors: `errKeySize`, `errHashSize`.
  - IV constant `iv` and counter handling via `c[2]uint64`.
  - `digest` fields track chaining state, block buffer, key material, and offset.
  - State serialization: `MarshalBinary`/`UnmarshalBinary` with `magic="b2b"` and fixed `marshaledSize`.
- **Dependencies:** `encoding/binary`, `errors`, `hash`; low-level compression delegated to `hashBlocks(...)`.
- **Integration role:** Main entrypoint all higher-level callers hit; platform-specific compression is abstracted behind `hashBlocks`.
- **Risks/edge cases:**
  - Keyed mode cannot be marshaled (`MarshalBinary` rejects MAC state).
  - Invalid digest sizes/keys are runtime errors.
  - Finalization relies on careful counter subtraction of padded bytes; mistakes here would break compatibility.
- **Study notes:** Track flow `Reset -> Write -> finalize/Sum`; compare `checkSum` one-shot path vs streaming path to understand identical final block handling.

---

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blake2b/blake2bAVX2_amd64.go`
- **Purpose:** CPU feature detection and runtime dispatch to optimized amd64 compression implementations.
- **Important symbols/config:**
  - Build tag: `amd64 && gc && !purego`.
  - Feature flags: `useAVX2`, `useAVX`, `useSSE4` set from `golang.org/x/sys/cpu`.
  - Dispatch order in `hashBlocks`: AVX2 -> AVX -> SSE4 -> generic.
  - Declares noescape assembly entry points: `hashBlocksAVX2`, `hashBlocksAV`, `hashBlocksSSE4`.
- **Dependencies:** `golang.org/x/sys/cpu`; ties directly to assembly files and generic fallback.
- **Integration role:** Performance gatekeeper on amd64; keeps API code architecture-neutral.
- **Risks/edge cases:** Incorrect CPU gating would crash on unsupported instructions; ordering affects perf and correctness under mixed CPU capabilities.
- **Study notes:** This file is the control plane; data plane is in `.s` files.

---

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blake2b/blake2bAVX2_amd64.s`
- **Purpose:** Generated AVX2 and AVX compression routines processing BLAKE2b message blocks with SIMD.
- **Important symbols/config:**
  - Build tag: `amd64 && gc && !purego`.
  - Functions: `hashBlocksAVX2`, `hashBlocksAV`.
  - Uses constants tables (`AVX2_c40/c48`, `AVX*_iv*`) and per-block loop with counter update (`R8/R9`).
  - Ends with `VZEROUPPER` for AVX/SSE transition hygiene.
- **Dependencies:** Called via Go stubs; relies on register conventions from Go assembler ABI and constants in same file.
- **Integration role:** High-throughput backend for hashing large payloads.
- **Risks/edge cases:**
  - File is generated and very low-level; manual edits are brittle.
  - Any mismatch with Go-side block/counter semantics would silently corrupt hashes.
  - Portability limited to amd64 with required instruction sets.
- **Study notes:** Treat as generated artifact; verify behavior with test vectors rather than line-by-line reasoning.

---

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blake2b/blake2b_amd64.s`
- **Purpose:** Generated SSE4.1/SSSE3/SSE2 compression routine (`hashBlocksSSE4`) as optimized fallback when AVX/AVX2 unavailable.
- **Important symbols/config:**
  - Build tag: `amd64 && gc && !purego`.
  - Extensive round schedule implemented with vector shuffles/add/xor/rotations.
  - Includes constants (`iv*`, `c40`, `c48`) and block loop with counter carry handling.
- **Dependencies:** Dispatched from `blake2bAVX2_amd64.go`; ABI-coupled with Go runtime assembler rules.
- **Integration role:** Mid-tier optimized backend before generic Go implementation.
- **Risks/edge cases:** Same generated-assembly maintenance risks; correctness depends on exact instruction sequence and endianness/shuffle masks.
- **Study notes:** Useful to know existence and capability requirements, not for routine manual modification.

---

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blake2b/blake2b_generic.go`
- **Purpose:** Portable reference-like compression implementation in Go used as fallback and correctness baseline.
- **Important symbols/config:**
  - `precomputed [12][16]byte`: sigma-derived message index schedule for 12 rounds.
  - `hashBlocksGeneric` loads 16 little-endian words per block, runs 12 rounds using `bits.RotateLeft64`.
  - Maintains 128-bit byte counter (`c0/c1`) with overflow carry.
- **Dependencies:** `encoding/binary`, `math/bits`, shared `iv`, `BlockSize`.
- **Integration role:** Universal backend (`purego`, non-amd64, or runtime fallback); also conceptual spec reference for asm parity.
- **Risks/edge cases:** Performance is lower than SIMD; correctness is sensitive to rotation constants and message schedule.
- **Study notes:** Best file for understanding algorithm semantics; map each operation group to BLAKE2b G-function structure.

---

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blake2b/blake2b_ref.go`
- **Purpose:** Build-tagged fallback wrapper binding `hashBlocks` to `hashBlocksGeneric`.
- **Important symbols/config:** Build tag `!amd64 || purego || !gc`.
- **Dependencies:** Only generic implementation.
- **Integration role:** Ensures package compiles and works on unsupported architectures/toolchains or forced pure-Go builds.
- **Risks/edge cases:** No functional risk beyond generic-path performance.
- **Study notes:** Small but important for cross-platform behavior.

---

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blake2b/blake2x.go`
- **Purpose:** Implements BLAKE2Xb XOF (extendable output) on top of BLAKE2b with optional keying.
- **Important symbols/config:**
  - `XOF` interface (`Write`, `Read`, `Clone`, `Reset`), with note to prefer stdlib `hash.XOF`.
  - Output-length controls: `OutputLengthUnknown=0`, internal `magicUnknownOutputLength=2^32-1`, `maxOutputLength=(2^32)*64` (256 GiB).
  - `NewXOF(size,key)` validates key and output length, initializes `xof` state.
  - `xof` tracks root hash, per-node config block, remaining bytes, node counter, and read/write mode.
  - `Read` lazily finalizes root digest, then derives output blocks via `initConfig + hash(root)`.
- **Dependencies:** `encoding/binary`, `errors`, `io`, and `digest` internals from `blake2b.go`.
- **Integration role:** Provides variable-length output for protocols needing more than 64 bytes.
- **Risks/edge cases:**
  - `Write` after `Read` panics by design.
  - Unknown-length mode capped at 256 GiB.
  - Key length comment says 32 bytes, but code enforces `len(key) <= Size` (64); worth verifying against spec/intended API contract.
- **Study notes:** Focus on tree/XOF config fields (`cfg[0]`, `cfg[4:]`, `cfg[8:]`, `cfg[12:]`, `cfg[17]`) and read-mode transition.

---

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blake2b/go125.go`
- **Purpose:** Go 1.25+ compatibility assertion that `*xof` satisfies `hash.XOF`.
- **Important symbols/config:** Build tag `go1.25`; compile-time assertion `var _ hash.XOF = (*xof)(nil)`.
- **Dependencies:** `hash` package type definition.
- **Integration role:** Guards API conformance as stdlib evolves.
- **Risks/edge cases:** Build-break risk on interface drift is intentional (early signal).
- **Study notes:** Minimal file, but useful indicator of forward-compat maintenance.

---

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blake2b/register.go`
- **Purpose:** Registers BLAKE2b hash constructors in `crypto` package registry during init.
- **Important symbols/config:**
  - Registers `crypto.BLAKE2b_256`, `crypto.BLAKE2b_384`, `crypto.BLAKE2b_512`.
  - Constructor closures ignore errors because nil-key fixed sizes are always valid.
- **Dependencies:** `crypto`, `hash`, and `New256/New384/New512`.
- **Integration role:** Enables lookup/usage through generic `crypto.Hash` mechanisms.
- **Risks/edge cases:** If constructor behavior changes to error for nil-key defaults, current ignored errors would become unsafe.
- **Study notes:** Mostly plumbing; confirms package participates in Go crypto hash registry.


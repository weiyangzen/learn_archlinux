# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/sha3/legacy_keccakf.go

Source group: `group-034255-6427c5898ca5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/sha3/hashes.go`
- **Purpose**: Exposes SHA3 fixed-length hash constructors and one-shot sum helpers (`224/256/384/512`) for this vendored package.
- **Important symbols/config**:
  - `New224/New256/New384/New512` return `hash.Hash`.
  - `Sum224/Sum256/Sum384/Sum512` return fixed-size digest arrays.
  - `//go:fix inline` hints these wrappers should be inlined during tool-assisted maintenance.
- **Dependencies**: Pure wrappers over standard library `crypto/sha3`; uses `hash` interface only.
- **Integration role**: Keeps `golang.org/x/crypto/sha3` API surface available in vendored code while delegating implementation/security maintenance to stdlib.
- **Risks**:
  - Very low algorithmic risk here (no local crypto logic), but behavior is tied to Go stdlib version semantics.
  - Callers might confuse SHA3 functions with legacy Keccak functions in sibling files.
- **Study notes**:
  - This file is API glue; real custom behavior for this package is in legacy Keccak and SHAKE wrappers.
  - Good entry point to map exported surface before diving into implementation-heavy files.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/sha3/legacy_hash.go`
- **Purpose**: Implements legacy Keccak sponge state machine for `NewLegacyKeccak256` and `NewLegacyKeccak512` (non-FIPS SHA-3 padding compatibility).
- **Important symbols/config**:
  - Constants: `dsbyteKeccak`, `rateK256/rateK512/rateK1024`.
  - Constructors: `NewLegacyKeccak256`, `NewLegacyKeccak512`.
  - Core type: `state` (`a` 200-byte sponge state, `n`, `rate`, `dsbyte`, `outputLen`, absorbing/squeezing mode).
  - Lifecycle/IO: `Write`, `Read`, `Sum`, `Reset`, `padAndPermute`, `permute`.
  - Serialization: `MarshalBinary`, `AppendBinary`, `UnmarshalBinary`, `magicKeccak`, `marshaledSize`.
- **Dependencies**:
  - `crypto/subtle.XORBytes` for absorption.
  - `encoding/binary` + `unsafe` + `golang.org/x/sys/cpu` for endian-aware lane conversion.
  - Local permutation `keccakF1600` from `legacy_keccakf.go`.
- **Integration role**:
  - Fills gap not provided by `crypto/sha3` (legacy Keccak variants), preserving compatibility with ecosystems expecting old padding.
  - Implements `hash.Hash` plus binary marshaling contracts for state checkpoint/restore.
- **Risks**:
  - Panic-based misuse guards (`Write`/`Sum` after `Read`) can crash callers if lifecycle is mishandled.
  - Uses `unsafe.Pointer`; correctness depends on strict memory layout assumptions.
  - Serialized state is format/version-sensitive (`magic`, `rate`, exact length), fragile across incompatible changes.
  - Cryptographic confusion risk: legacy Keccak is intentionally not standard SHA-3.
- **Study notes**:
  - Track state transitions (`absorbing -> squeezing`) to understand all panic paths.
  - `Sum` clones before squeezing, preserving appendable hash semantics expected by `hash.Hash`.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/sha3/legacy_keccakf.go`
- **Purpose**: Provides the Keccak-f[1600] permutation core used by legacy Keccak hashing state.
- **Important symbols/config**:
  - `rc [24]uint64`: round constants for iota step.
  - `keccakF1600(a *[25]uint64)`: fully unrolled/optimized 24-round permutation (processed as 6 loop iterations × 4 rounds).
  - Heavy use of `bits.RotateLeft64` and bitwise ops (`^`, `&^`) for theta/rho/pi/chi/iota-composed flow.
- **Dependencies**: Only `math/bits`; called by `state.permute()` in `legacy_hash.go`.
- **Integration role**:
  - Performance-critical primitive; all legacy absorb/squeeze operations rely on this exact transformation.
  - Isolated from API layer to keep cryptographic core separate from IO/state logic.
- **Risks**:
  - High maintenance risk due to dense, hand-unrolled code; easy to introduce subtle breakage.
  - Hard to audit manually; correctness depends on faithful translation from reference implementation.
- **Study notes**:
  - Treat as “do not casually edit”; validate any change with known-answer tests/official vectors.
  - Best read with Keccak round-step mapping beside code comments (“combines 5 steps”, “unrolls 4 rounds”).

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/sha3/shake.go`
- **Purpose**: Wraps stdlib SHAKE/cSHAKE to expose `ShakeHash` interface with `hash.Hash`-style `Size`/`Sum` plus cloning behavior.
- **Important symbols/config**:
  - Interface `ShakeHash` = `hash.Hash` + `io.Reader` + `Clone()`.
  - Constructors: `NewShake128`, `NewShake256`, `NewCShake128`, `NewCShake256`.
  - Helpers: `ShakeSum128`, `ShakeSum256` for one-shot variable-length output.
  - `shakeWrapper` fields: underlying `*sha3.SHAKE`, `outputLen` (32/64 default), `squeezing` guard, `newSHAKE` factory closure.
- **Dependencies**:
  - Standard `crypto/sha3` (`SHAKE` type, SHAKE/cSHAKE constructors, marshal/unmarshal support).
  - `hash`, `io` interfaces.
- **Integration role**:
  - Bridges XOF semantics to common hash usage patterns in callers expecting `Sum` and `Size`.
  - Adds safe cloning so `Sum` can derive default-length output without mutating writeable state.
- **Risks**:
  - Lifecycle misuse: `Sum` after `Read` panics (enforced via `squeezing`), mirroring sponge state constraints.
  - cSHAKE domain parameters `N/S` are caller-controlled; incorrect domain separation choices can create protocol-level collisions.
- **Study notes**:
  - `Sum` semantics here are “minimum full-strength output” (32 or 64 bytes), not full XOF output.
  - Clone path uses binary marshal/unmarshal; practical for deterministic state duplication across calls.


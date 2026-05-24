# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/internal/sha3/xor_unaligned.go

Source group: `group-033090-7e096589bfdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/internal/sha3/doc.go`
- **Purpose**: Package-level design/security guidance for SHA-3/SHAKE implementation (FIPS-202 sponge + Keccak-f[1600]).
- **Important symbols/config**: No code symbols; documents domain split (`SHA3` vs `SHAKE`), security-strength math, and preferred usage (`SHAKE256` with sufficient output).
- **Dependencies**: Conceptual dependency on FIPS-202/Keccak spec.
- **Integration role**: Sets expectations for callers in vendored `circl` internals, especially output-length/security tradeoffs and MAC-style key-prefix guidance.
- **Risks**: Guidance text can drift from actual implementation/features (e.g., TurboSHAKE exists in code but not prominently documented here).
- **Study notes**: Treat this as normative intent; verify implementation details in `sha3.go`, `shake.go`, and permutation files.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/internal/sha3/hashes.go`
- **Purpose**: Constructors and one-shot digest helpers for fixed-output SHA3-224/256/384/512.
- **Important symbols/config**:
  - `New224/New256/New384/New512` configure `State{rate, outputLen, dsbyte:0x06}`.
  - `Sum224/Sum256/Sum384/Sum512` perform write + sum without exposing state transitions.
- **Dependencies**: `State` methods from `sha3.go` (`Write`, `Sum`).
- **Integration role**: Hash.Hash-like entry points for callers needing SHA-2-style fixed-length digests.
- **Risks**: Constructors return `State` by value; accidental copies are possible (usually fine, but can surprise when stateful use is expected).
- **Study notes**: Rate values correspond to capacity/security choices; `dsbyte=0x06` is SHA-3 domain separator + padding bit.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/internal/sha3/keccakf.go`
- **Purpose**: Core Keccak-f[1600] permutation, heavily unrolled for performance.
- **Important symbols/config**:
  - `KeccakF1600(a *[25]uint64, turbo bool)`.
  - `turbo=true` starts at round index 12 (12-round variant), else full 24 rounds.
  - Uses `RC` round constants from `rc.go`.
- **Dependencies**: `RC` table; Go uint64 bitwise/rotate operations.
- **Integration role**: Cryptographic primitive used by absorb/squeeze paths in `sha3.go`.
- **Risks**:
  - High-maintenance/unrolled code: easy to break with edits.
  - Turbo mode is nonstandard relative to base SHAKE/SHA3; misuse could violate expected security margins.
- **Study notes**: Maps Keccak round steps (`θ, ρ, π, χ, ι`) into fused operations; best validated via known-answer tests/fuzzing, not manual inspection alone.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/internal/sha3/rc.go`
- **Purpose**: Stores 24 Keccak `ι` step round constants.
- **Important symbols/config**: Global `var RC = [24]uint64{...}`.
- **Dependencies**: Consumed by `KeccakF1600`.
- **Integration role**: Immutable cryptographic constants required for correct permutation.
- **Risks**: Any mutation/corruption is catastrophic for correctness/security; should effectively be treated read-only.
- **Study notes**: Values should match Keccak spec exactly; easy candidate for regression tests.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/internal/sha3/sha3.go`
- **Purpose**: Implements sponge state machine (absorb, pad, permute, squeeze) for SHA-3/SHAKE family.
- **Important symbols/config**:
  - `State` fields: `a`, `rate`, buffer offsets, `dsbyte`, `outputLen`, `state`, `turbo`.
  - State phases: `spongeAbsorbing`, `spongeSqueezing`.
  - Core methods: `Write`, `Read`, `Sum`, `Reset`, `permute`, `padAndPermute`, `IsAbsorbing`.
- **Dependencies**:
  - `KeccakF1600` permutation.
  - Arch-dependent `xorIn` / `copyOut` (`xor_generic.go` or `xor_unaligned.go`).
  - `storageBuf` type from `xor.go`/`xor_unaligned.go`.
- **Integration role**: Central engine used by both fixed-output SHA3 constructors and variable-output SHAKE/TurboSHAKE APIs.
- **Risks**:
  - `Write` after `Read` panics (API misuse risk).
  - `SwitchDS` in `shake.go` can alter domain separation mid-state if misused.
  - `turbo` flag changes round count; mixing with standard expectations needs care.
- **Study notes**: `Sum` clones state to preserve streamability; padding logic embeds first pad bit into `dsbyte` and final `1` via `^=0x80`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/internal/sha3/sha3_s390x.s`
- **Purpose**: IBM Z (`s390x`) assembly wrappers for hardware hash instructions.
- **Important symbols/config**:
  - `kimd` and `klmd` assembly entry points.
  - Build tags: `!gccgo,!appengine`.
  - Loop retries on interruption (`BVS continue`).
  - Commented limitation: `TODO: SHAKE support` for `klmd` path.
- **Dependencies**: s390x instruction set (`KIMD`, `KLMD`), Go assembler ABI.
- **Integration role**: Architecture-optimized backend likely called by s390x-specific Go files (not shown in this chunk).
- **Risks**:
  - Partial feature parity (explicit TODO).
  - Assembly portability/ABI fragility across toolchain changes.
- **Study notes**: Confirm call sites and feature gating in other platform files before assuming active usage.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/internal/sha3/shake.go`
- **Purpose**: SHAKE/TurboSHAKE API surface, interface definition, constructors, and one-shot helpers.
- **Important symbols/config**:
  - `ShakeHash` interface (`io.Writer`, `io.Reader`, `Clone`, `Reset`).
  - Constants: `dsbyteShake=0x1f`, `rate128=168`, `rate256=136`.
  - Constructors: `NewShake128/256`, `NewTurboShake128/256(D byte)` with `D in [0x01,0x7f]`.
  - Helpers: `ShakeSum*`, `TurboShakeSum*`.
  - `SwitchDS(D byte)` mutates domain separator.
- **Dependencies**: `State` from `sha3.go`, `io`.
- **Integration role**: Variable-output hashing/XOF entry points for consumers; extends base sponge with Turbo domain variants.
- **Risks**:
  - Invalid Turbo `D` panics.
  - `SwitchDS` has no validation and can set unsafe/invalid domain values.
- **Study notes**: TurboSHAKE security/performance assumptions depend on reduced rounds in `keccakf.go`; verify protocol compatibility before use.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/internal/sha3/xor.go`
- **Purpose**: Non-optimized `storageBuf` definition for architectures using generic XOR path.
- **Important symbols/config**:
  - Build tag excludes `amd64/386/ppc64le` unless `appengine`.
  - `type storageBuf [maxRate]byte` and `asBytes()`.
- **Dependencies**: `maxRate` from `sha3.go`.
- **Integration role**: Provides aligned byte storage abstraction for sponge buffer management.
- **Risks**: None major; mostly structural.
- **Study notes**: Selected only under specific build constraints; not active on common optimized targets.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/internal/sha3/xor_generic.go`
- **Purpose**: Portable absorb/extract primitives without unsafe assumptions.
- **Important symbols/config**:
  - Build tags choose this when optimized unaligned path unavailable.
  - `xorIn` uses `binary.LittleEndian.Uint64`.
  - `copyOut` writes state lanes via `binary.LittleEndian.PutUint64`.
- **Dependencies**: `encoding/binary`, `State`.
- **Integration role**: Safe fallback backend for sponge I/O into permutation state.
- **Risks**: Slower than unsafe path; performance-sensitive workloads may degrade on these targets.
- **Study notes**: Semantics define canonical little-endian mapping of bytes to lanes.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/internal/sha3/xor_unaligned.go`
- **Purpose**: Fast absorb/extract using unaligned `unsafe` loads/stores on selected architectures.
- **Important symbols/config**:
  - Build tags: `(amd64 || 386 || ppc64le) && !appengine`.
  - `storageBuf` as `uint64` array for alignment/perf.
  - `xorIn` manually unrolls lane XOR by size thresholds (`72/104/136/144/168`).
  - `copyOut` byte-copies state via unsafe pointer.
- **Dependencies**: `unsafe`, `State`, `maxRate`.
- **Integration role**: Hot-path performance implementation for mainstream platforms.
- **Risks**:
  - Unsafe pointer use relies on memory layout assumptions.
  - Threshold-based unrolling is brittle if rate set changes beyond known values.
- **Study notes**: Thresholds align with supported SHA3/SHAKE rates; audit needed if adding new sponge parameters.


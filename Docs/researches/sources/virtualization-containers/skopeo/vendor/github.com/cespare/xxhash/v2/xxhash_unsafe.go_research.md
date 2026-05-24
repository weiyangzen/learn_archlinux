# Research: sources/virtualization-containers/skopeo/vendor/github.com/cespare/xxhash/v2/xxhash_unsafe.go

Source group: `group-037244-a208c88e3963`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/cespare/xxhash/v2/LICENSE.txt`
- **Purpose:** MIT license for vendored `cespare/xxhash/v2`.
- **Important terms:** Broad rights to use/modify/distribute/sublicense/sell; requires preserving copyright + license notice.
- **Integration role:** Establishes legal reuse conditions inside Skopeo’s vendored tree.
- **Risks:** Compliance risk if notice is removed from redistributed substantial portions.
- **Study notes:** Standard MIT warranty/liability disclaimer (“AS IS”).

## `sources/virtualization-containers/skopeo/vendor/github.com/cespare/xxhash/v2/README.md`
- **Purpose:** Package-level overview, API surface, performance claims, compatibility notes.
- **Important symbols/config:** `Sum64`, `Sum64String`, `Digest`, `New`; `purego` build tag disables asm paths.
- **Dependencies:** Go toolchain/module support; references upstream xxHash spec and benchmark tooling (`benchstat`, `go test`).
- **Integration role:** Developer-facing contract for how Skopeo’s vendored hash package is expected to behave/perf.
- **Risks:** Benchmark numbers are environment/version specific; can be misread as universal.
- **Study notes:** Confirms dual implementation strategy (pure Go + arch asm) and hash.Hash64 compatibility.

## `sources/virtualization-containers/skopeo/vendor/github.com/cespare/xxhash/v2/testall.sh`
- **Purpose:** Convenience script to run test matrix across tags/architectures.
- **Important symbols/config:** `set -eu -o pipefail`; runs default + `-tags purego`; also `GOARCH=arm64`.
- **Dependencies:** `go test`; arm64 cross-exec assumptions via qemu (stated in comment).
- **Integration role:** Quick local validation of behavior parity across implementation variants.
- **Risks:** Fails in environments without arm64/qemu setup; script assumes amd64 host.
- **Study notes:** Good signal that maintainers care about asm/purego consistency.

## `sources/virtualization-containers/skopeo/vendor/github.com/cespare/xxhash/v2/xxhash.go`
- **Purpose:** Core `Digest` state machine and pure-Go XXH64 algorithm pieces shared by all builds.
- **Important symbols/config:** primes (`prime1..prime5`, `primes` array), `Digest` fields (`v1..v4`, `total`, `mem`, `n`), `ResetWithSeed`, `Write`, `Sum64`, marshal constants (`magic`, `marshaledSize`).
- **Dependencies:** `encoding/binary`, `errors`, `math/bits`; `writeBlocks` and `Sum64` may be asm-backed depending on build.
- **Integration role:** Streaming/incremental hashing, state serialization (`MarshalBinary`/`UnmarshalBinary`), and finalization logic used by consumers through `hash.Hash64`.
- **Risks:** Zero-value `Digest` is invalid until `Reset`/`New`; misuse can produce wrong hashes. Marshal format is strict (`magic` and exact size) so incompatible bytes fail unmarshal.
- **Study notes:** Tail processing and avalanche steps match standard XXH64 structure; internal buffer is 32-byte block oriented.

## `sources/virtualization-containers/skopeo/vendor/github.com/cespare/xxhash/v2/xxhash_amd64.s`
- **Purpose:** amd64 assembly fast path for `Sum64` and block update routine.
- **Important symbols/config:** build tags `!appengine && gc && !purego`; macros `round`, `round0`, `mergeRound`, `blockLoop`; exported asm funcs `·Sum64`, `·writeBlocks`.
- **Dependencies:** Go assembler ABI, global `·primes`, and `Digest` in-memory field layout.
- **Integration role:** Performance-critical implementation selected on amd64 in non-purego builds.
- **Risks:** Tight coupling to struct layout/ABI; subtle assembly bugs would be hard to diagnose and architecture-specific.
- **Study notes:** Uses register-heavy loop and staged tail handling (8/4/1-byte paths) mirroring Go algorithm.

## `sources/virtualization-containers/skopeo/vendor/github.com/cespare/xxhash/v2/xxhash_arm64.s`
- **Purpose:** arm64 assembly fast path for `Sum64`/`writeBlocks`.
- **Important symbols/config:** same build constraints as amd64 asm; macroized rounds; uses `TBZ` bit-tests for tail-size dispatch.
- **Dependencies:** Go arm64 assembler conventions, `primes`, and contiguous `Digest` accumulator fields.
- **Integration role:** High-throughput hashing on arm64 while preserving algorithm parity with pure-Go.
- **Risks:** Architecture-specific maintenance burden; correctness depends on exact register sequencing and data-path equivalence.
- **Study notes:** Includes a micro-optimization comment on EOR sequencing for small-input speed.

## `sources/virtualization-containers/skopeo/vendor/github.com/cespare/xxhash/v2/xxhash_asm.go`
- **Purpose:** Go declarations for asm-provided symbols.
- **Important symbols/config:** build tags gate amd64/arm64 asm usage; `//go:noescape` on `Sum64` and `writeBlocks`.
- **Dependencies:** Matching assembly implementations and signatures.
- **Integration role:** Bridge file letting Go callers invoke architecture-optimized routines.
- **Risks:** Signature mismatch vs asm would cause compile/runtime breakage.
- **Study notes:** Minimal but critical for build selection and escape-analysis expectations.

## `sources/virtualization-containers/skopeo/vendor/github.com/cespare/xxhash/v2/xxhash_other.go`
- **Purpose:** Fallback pure-Go implementations of `Sum64` and `writeBlocks` when asm path is disabled/unavailable.
- **Important symbols/config:** build tags `(!amd64 && !arm64) || appengine || !gc || purego`; uses full-slice expressions like `b[0:8:len(b)]`.
- **Dependencies:** Shared helpers/constants from `xxhash.go` (`round`, `rol*`, `primes`, etc.).
- **Integration role:** Functional portability baseline across unsupported targets/toolchains.
- **Risks:** Lower performance than asm on supported CPUs; must stay algorithmically in sync with asm variants.
- **Study notes:** Uses same block/tail/final avalanche flow as main algorithm for deterministic parity.

## `sources/virtualization-containers/skopeo/vendor/github.com/cespare/xxhash/v2/xxhash_safe.go`
- **Purpose:** App Engine-safe string helpers without `unsafe`.
- **Important symbols/config:** build tag `appengine`; `Sum64String`/`WriteString` implemented via `[]byte(s)` conversion.
- **Dependencies:** `Sum64` and `(*Digest).Write`.
- **Integration role:** Safety/compatibility fallback where unsafe operations are disallowed.
- **Risks:** Potential allocation/copy overhead on string conversion.
- **Study notes:** Explicitly paired with unsafe file; behavior should remain identical.

## `sources/virtualization-containers/skopeo/vendor/github.com/cespare/xxhash/v2/xxhash_unsafe.go`
- **Purpose:** Non-App Engine optimized string hashing/writing via `unsafe` no-copy conversions.
- **Important symbols/config:** build tag `!appengine`; `sliceHeader` trick; `Sum64String`, `(*Digest).WriteString`; comments reference inliner-cost rationale.
- **Dependencies:** `unsafe`, assumptions about string/slice header layout.
- **Integration role:** Reduces copy/allocation overhead for string inputs in common builds.
- **Risks:** Relies on low-level representation assumptions; fragile if runtime/compiler internals change (though common Go pattern).
- **Study notes:** Designed to keep functions inlineable; returns fixed values in `WriteString` to reduce inliner cost.


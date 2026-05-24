# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/internal/poly1305/sum_generic.go

Source group: `group-037599-8767ef0c3ecf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/internal/poly1305/mac_noasm.go`
- **Purpose:** Fallback type definition selecting generic MAC implementation on unsupported/non-asm targets.
- **Important symbols/config:** `type mac struct{ macGeneric }`; build tag `(!amd64 && !loong64 && !ppc64le && !ppc64 && !s390x) || !gc || purego`.
- **Dependencies:** Relies on `macGeneric` from `sum_generic.go`.
- **Integration role:** Compile-time dispatch layer; keeps higher-level `MAC` API stable while swapping backend by architecture/toolchain flags.
- **Risks:** Performance-only risk on fallback targets; correctness delegates to generic path.
- **Study notes:** This is the “no assembly available” switch, not algorithm logic.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/internal/poly1305/poly1305.go`
- **Purpose:** Public/internal package-facing API: one-shot `Sum`, `Verify`, streaming `MAC` object lifecycle.
- **Important symbols/config:** `TagSize=16`, `Sum`, `Verify`, `New`, `MAC.Write`, `MAC.Sum`, `MAC.Verify`, `finalized` panic guard.
- **Dependencies:** `crypto/subtle` for constant-time compare; backend `mac` type selected by build tags in other files; `initialize`/state functions from generic core.
- **Integration role:** Security boundary and ergonomic wrapper over platform-specific core math.
- **Risks:** Key reuse is catastrophic (explicitly documented); post-`Sum`/`Verify` write panics; caller must provide 32-byte one-time key.
- **Study notes:** `MAC.Sum`/`Verify` finalize state and enforce one-time usage semantics unlike typical reusable hash APIs.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/internal/poly1305/sum_amd64.s`
- **Purpose:** Hand-optimized amd64 `update` routine for block absorption/multiplication/reduction.
- **Important symbols/config:** `TEXT ·update(SB)`; paths for `loop`, `multiply`, `bytes_between_0_and_15`; handles full 16-byte blocks and final partial block with appended `1`.
- **Dependencies:** Called by `sum_asm.go` `mac.Write`/`mac.Sum`; operates on `macState` layout (`h0,h1,h2,r0,r1`).
- **Integration role:** Fast-path arithmetic engine under `gc && !purego`.
- **Risks:** Assembly maintenance risk and architecture-specific correctness hazards; must stay layout-compatible with Go struct fields.
- **Study notes:** Mirrors generic algorithm: add message chunk, multiply by `r`, partial reduction mod `2^130-5`.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/internal/poly1305/sum_asm.go`
- **Purpose:** Go wrapper binding `update` assembly routine for amd64/loong64/ppc64/ppc64le.
- **Important symbols/config:** `//go:noescape func update(...)`; `type mac struct{ macGeneric }`; overridden `Write` and `Sum`.
- **Dependencies:** Assembly `update`; `finalize`; inherited buffering/state from `macGeneric`.
- **Integration role:** Avoids function-pointer overhead while substituting update kernel only.
- **Risks:** Subtle divergence risk if wrapper behavior drifts from `macGeneric` buffering semantics.
- **Study notes:** Design intentionally keeps logic nearly identical to generic `Write`/`Sum`, changing only update backend.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/internal/poly1305/sum_generic.go`
- **Purpose:** Reference constant-time Poly1305 implementation in pure Go; also correctness baseline for asm ports.
- **Important symbols/config:** `macState`, `macGeneric`, `initialize`, `updateGeneric`, `finalize`, masks `rMask0/rMask1`, prime constants `p0..p2`, helper `select64`.
- **Dependencies:** `encoding/binary`, `math/bits`; consumed by API layer and some arch fallbacks.
- **Integration role:** Universal implementation and shared logic (`initialize`, `finalize`) even when asm update exists.
- **Risks:** Security-sensitive arithmetic invariants; panic checks (`unexpected overflow`) indicate assumptions that must hold under clamping/reduction math.
- **Study notes:** Key concepts: clamped `r`, 130-bit accumulator in 64-bit limbs, Crandall-prime reduction trick (`2^130 == 5 mod p`), constant-time final conditional subtraction.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/internal/poly1305/sum_loong64.s`
- **Purpose:** Loong64 assembly `update` implementation equivalent to generic/amd64 logic.
- **Important symbols/config:** `TEXT ·update(SB)` with block loop, `multiply`, partial-byte `flush_buffer` path.
- **Dependencies:** Selected via `sum_asm.go` build tags; same `macState` memory contract.
- **Integration role:** Architecture-specific acceleration for loong64 in `gc && !purego`.
- **Risks:** Portability/maintainability risk; carry/overflow handling must exactly preserve modular arithmetic.
- **Study notes:** Structure is very close to amd64 algorithmic flow, adapted to LoongArch instructions and carry tests (`SGTU`).

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/internal/poly1305/sum_ppc64x.s`
- **Purpose:** PPC64/PPC64LE assembly `update` implementation.
- **Important symbols/config:** Endianness macros (`LE_MOVD`, etc.), macroized arithmetic blocks `POLY1305_ADD` and `POLY1305_MUL`, partial-block parser.
- **Dependencies:** Build-tagged for `ppc64 || ppc64le`; called through `sum_asm.go`.
- **Integration role:** High-performance backend while preserving shared state format/API.
- **Risks:** Dual-endian complexity increases bug surface; macro-heavy assembly is harder to audit.
- **Study notes:** Explicit comment says ported from amd64 implementation, useful when diffing behavior across arches.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/internal/poly1305/sum_s390x.go`
- **Purpose:** s390x Go-side dispatcher choosing vector asm (`updateVX`) or generic path; uses larger buffer for vector amortization.
- **Important symbols/config:** `updateVX` declaration, custom `mac` with `buffer [16*TagSize]byte`, runtime gate `cpu.S390X.HasVX`.
- **Dependencies:** `golang.org/x/sys/cpu`; `updateGeneric`; `finalize`.
- **Integration role:** Runtime feature detection layer specific to s390x; unlike other arches, selection is partly runtime, not only compile-time.
- **Risks:** Performance tuning thresholds (`>2*TagSize` in `Sum`) could affect throughput but not correctness; must keep behavior equivalent across VX/non-VX paths.
- **Study notes:** Good example of mixed compile-time + runtime dispatch in crypto code.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/internal/poly1305/sum_s390x.s`
- **Purpose:** Vector-facility (`vx`) accelerated s390x Poly1305 update (`updateVX`) processing up to 2 blocks per iteration with SIMD lanes.
- **Important symbols/config:** Extensive macros `MULTIPLY`, `REDUCE`, `EXPAND`; constants table `·constants<>`; lane recombination in `finish`; special tail handlers `b2`/`b1`.
- **Dependencies:** Invoked only when `cpu.S390X.HasVX`; shares `macState` contract and final reduction expectations with generic code.
- **Integration role:** Highest-complexity performance path for s390x, including two-lane accumulation and coefficient switching (`r²`/`r`) for final blocks.
- **Risks:** Most intricate implementation in group; high audit burden for constant-time and carry correctness; comments include TODOs indicating optimization/proof opportunities.
- **Study notes:** The file documents algorithmic rationale in detail; it is effectively a SIMD reformulation of the same polynomial recurrence used in generic code.


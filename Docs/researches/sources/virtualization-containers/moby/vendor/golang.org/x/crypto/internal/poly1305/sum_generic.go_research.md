# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/internal/poly1305/sum_generic.go

Source group: `group-034246-388d6ad5c338`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/internal/poly1305/mac_noasm.go`
- Purpose: Defines the non-assembly `mac` type for unsupported arches or `purego`/non-`gc` builds.
- Important symbols/configuration: Build tag `(!amd64 && !loong64 && !ppc64le && !ppc64 && !s390x) || !gc || purego`; `type mac struct{ macGeneric }`.
- Dependencies: Relies entirely on `macGeneric` from the generic implementation.
- Integration role: Satisfies the platform-dependent `mac` field used by `MAC` in `poly1305.go`.
- Risks: No functional risk apparent; primary downside is performance vs asm paths.
- Study notes: This is the architecture-selection fallback shim, not algorithm logic.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/internal/poly1305/poly1305.go`
- Purpose: Public package API for Poly1305 (one-shot and streaming MAC).
- Important symbols/configuration: `TagSize=16`, `Sum`, `Verify`, `New`, `MAC` struct, `finalized` guard, panic on write-after-finalization.
- Dependencies: `crypto/subtle.ConstantTimeCompare`; internal `initialize`, platform `mac` implementation.
- Integration role: Entry point used by callers; normalizes behavior regardless of asm/generic backend.
- Risks: Key reuse is catastrophic by design; `Write` after `Sum`/`Verify` panics; misuse risk is mostly API-level.
- Study notes: `MAC` intentionally diverges from `hash.Hash` lifecycle semantics for security.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/internal/poly1305/sum_amd64.s`
- Purpose: amd64 assembly implementation of `update(state, msg)` for fast block absorption/multiplication.
- Important symbols/configuration: Generated file; loops on 16-byte blocks; explicit tail path (`bytes_between_0_and_15`); in-register multiply/reduction.
- Dependencies: Invoked by `sum_asm.go` on supported builds.
- Integration role: Replaces `updateGeneric` hot path for amd64 while sharing generic init/finalize.
- Risks: Low readability/maintainability; correctness is tightly coupled to limb/reduction invariants.
- Study notes: Read alongside `updateGeneric` to map each arithmetic stage to the same math.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/internal/poly1305/sum_asm.go`
- Purpose: Go wrapper selecting assembly `update` while keeping generic buffering/Sum structure.
- Important symbols/configuration: Build tag `gc && !purego && (amd64 || loong64 || ppc64 || ppc64le)`; `//go:noescape func update`.
- Dependencies: `macGeneric` layout/state, arch-specific `update` symbol from `.s` files, `finalize`.
- Integration role: Bridges high-level `MAC` methods to asm update function without function-pointer overhead.
- Risks: Logic duplication with `macGeneric.Write/Sum` can drift if one changes without the other.
- Study notes: Useful file to inspect for backend-swapping mechanics and buffer semantics parity.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/internal/poly1305/sum_generic.go`
- Purpose: Full portable Poly1305 implementation (state, update, finalize, key clamping).
- Important symbols/configuration: `macState`, `macGeneric`, `rMask0/rMask1`, `initialize`, `updateGeneric`, `finalize`, `select64`, modulus constants `p0/p1/p2`.
- Dependencies: `encoding/binary`, `math/bits`.
- Integration role: Canonical reference algorithm and fallback path; also supplies shared helpers (`initialize`, `finalize`) used by asm-backed variants.
- Risks: Arithmetic invariants are subtle; panic guards indicate “should never happen” overflow paths if invariants break.
- Study notes: This is the best source for auditing correctness and constant-time reduction logic.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/internal/poly1305/sum_loong64.s`
- Purpose: loong64 assembly `update` fast path equivalent to other asm backends.
- Important symbols/configuration: 16-byte block loop + tail flush; manual carry handling (`SGTU`) and multiply/reduction sequence.
- Dependencies: Called through `sum_asm.go`.
- Integration role: Provides optimized backend for loong64 while preserving shared API/state semantics.
- Risks: Architecture-specific arithmetic/carry code is hard to validate and review.
- Study notes: Compare register-level flow with amd64 version; algorithmic structure is intentionally similar.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/internal/poly1305/sum_ppc64x.s`
- Purpose: ppc64/ppc64le assembly `update` implementation, ported from amd64 approach.
- Important symbols/configuration: Endianness macros (`LE_MOVD`, etc.), macroized add/mul steps (`POLY1305_ADD`, `POLY1305_MUL`), tail-byte assembly.
- Dependencies: `textflag.h`; selected via `sum_asm.go` build tags.
- Integration role: Optimized Poly1305 absorption for PowerPC variants.
- Risks: Endianness-conditional loads are a key correctness surface; macro-heavy assembly increases review burden.
- Study notes: Macro expansion understanding is essential before changing behavior.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/internal/poly1305/sum_s390x.go`
- Purpose: s390x-specific Go wrapper that conditionally uses vector assembly (`updateVX`) and a larger buffer.
- Important symbols/configuration: Runtime gate `cpu.S390X.HasVX`; `buffer [16*TagSize]byte`; `Sum` uses generic for small remainders (`<=2` blocks).
- Dependencies: `golang.org/x/sys/cpu`, `updateVX`, `updateGeneric`, `finalize`.
- Integration role: Adds runtime CPU-feature dispatch (not just compile-time arch dispatch) for s390x.
- Risks: Performance heuristics (`buffer` size, remainder threshold) may be workload-sensitive; correctness relies on exact parity between VX and generic paths.
- Study notes: This file explains why s390x deviates from the simpler `sum_asm.go` model.

### `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/internal/poly1305/sum_s390x.s`
- Purpose: Vector-facility (VX) s390x implementation of Poly1305 update with SIMD lane parallelism.
- Important symbols/configuration: Extensive macros (`MULTIPLY`, `REDUCE`, `EXPAND`), 26-bit limb representation, two-lane accumulation, special handling for final 1–2 blocks (`b2`, `b1`).
- Dependencies: `textflag.h`; called by `updateVX` declaration in `sum_s390x.go`.
- Integration role: High-throughput backend for s390x when VX is available; writes back to shared `macState`.
- Risks: Highest complexity in this group; tail-case/key-coefficient switching is delicate; embedded TODOs note potential but unproven simplifications.
- Study notes: Start with comments describing lane math and `r`/`r²` strategy, then trace macro invocations through `loop`/`finish`/`b2`/`b1`.


# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/internal/poly1305/sum_generic.go

Source group: `group-035800-4740c4b4025b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/internal/poly1305/mac_noasm.go`
- **Purpose:** Fallback type wiring for platforms/toolchains that do not use assembly acceleration.
- **Important symbols/configuration:** Build tag `(!amd64 && !loong64 && !ppc64le && !ppc64 && !s390x) || !gc || purego`; `type mac struct{ macGeneric }`.
- **Dependencies:** Relies entirely on `macGeneric` from `sum_generic.go`.
- **Integration role:** Provides the `mac` concrete type expected by `MAC` in `poly1305.go` when optimized backends are unavailable.
- **Risks:** Performance-only impact on fallback paths; correctness inherits generic implementation.
- **Study notes:** This file is dispatch glue; security properties are defined in generic logic, not here.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/internal/poly1305/poly1305.go`
- **Purpose:** Package-level API and stateful MAC interface for Poly1305.
- **Important symbols/configuration:** `TagSize=16`; `Sum`, `Verify`, `New`; `MAC` struct with `finalized` guard; panic on `Write` after `Sum/Verify`.
- **Dependencies:** Uses `initialize`, `mac.Write`, `mac.Sum` from backend files; `crypto/subtle.ConstantTimeCompare` for verification.
- **Integration role:** Stable entrypoint used by callers; abstracts platform-specific implementations behind `mac`.
- **Risks:** Misuse risk is explicit: key reuse breaks security; post-finalization write panics can surface at runtime if caller lifecycle is wrong.
- **Study notes:** `MAC` is intentionally not hash-like reusable state; finalize-once semantics are part of safety model.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/internal/poly1305/sum_amd64.s`
- **Purpose:** amd64 assembly implementation of `update(state, msg)` for high-throughput block absorption/multiplication.
- **Important symbols/configuration:** Generated file (`sum_amd64_asm.go`); build context `gc && !purego`; processes 16-byte blocks and tail path `bytes_between_0_and_15`.
- **Dependencies:** Called from `sum_asm.go` wrapper; operates on `macState` layout (`h`, `r`).
- **Integration role:** Replaces `updateGeneric` in hot path for supported amd64 builds.
- **Risks:** Architecture-specific arithmetic invariants are fragile; any state-layout mismatch would corrupt MACs.
- **Study notes:** Tail handling inserts the required Poly1305 “1” bit via buffer-folding before shared multiply/reduce path.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/internal/poly1305/sum_asm.go`
- **Purpose:** Go wrapper that routes buffered writes to assembly `update`.
- **Important symbols/configuration:** Build tag `gc && !purego && (amd64 || loong64 || ppc64 || ppc64le)`; `//go:noescape func update(...)`.
- **Dependencies:** Uses shared `macState`, `buffer`, `offset`, and `finalize`; assembly symbol provided per-arch (`sum_amd64.s`, `sum_loong64.s`, `sum_ppc64x.s`).
- **Integration role:** Keeps buffering/finalization behavior identical to generic while swapping only block-update core.
- **Risks:** Must stay behaviorally aligned with `macGeneric` (buffer boundary logic and partial block treatment).
- **Study notes:** Design avoids function-pointer indirection for speed; duplication is deliberate for performance.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/internal/poly1305/sum_generic.go`
- **Purpose:** Reference constant-time Go implementation of Poly1305 math, plus shared init/finalize routines.
- **Important symbols/configuration:** `macState` (`h`,`r`,`s`); clamping masks `rMask0/rMask1`; `updateGeneric`; `finalize`; modulus constants `p0,p1,p2`; constant-time selector `select64`.
- **Dependencies:** `encoding/binary`, `math/bits`; consumed by fallback backend and s390x non-VX path.
- **Integration role:** Correctness baseline and portable implementation; also shared by optimized wrappers for init/finalize semantics.
- **Risks:** Security depends on invariant preservation and constant-time finalize selection; panic checks mark “should-never-happen” overflow assumptions.
- **Study notes:** Core reduction uses Crandall-prime identity for `2^130-5`; comments are a strong guide for auditing limb arithmetic.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/internal/poly1305/sum_loong64.s`
- **Purpose:** loong64 assembly implementation of `update(state, msg)`.
- **Important symbols/configuration:** Build context `gc && !purego`; same functional structure as amd64 (full blocks loop, tail flush, multiply/reduce).
- **Dependencies:** Invoked via `sum_asm.go`; assumes shared `macState` memory layout.
- **Integration role:** Architecture-tuned hot path for loong64 builds.
- **Risks:** Carry/overflow choreography is intricate; maintenance risk if generic invariants evolve without synchronized asm updates.
- **Study notes:** Useful to compare directly against amd64 algorithmic phases to confirm semantic parity.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/internal/poly1305/sum_ppc64x.s`
- **Purpose:** ppc64/ppc64le assembly `update` implementation, ported from amd64 version.
- **Important symbols/configuration:** Build tag `gc && !purego && (ppc64 || ppc64le)`; endian-adaptive macros (`LE_MOVD`, `LE_MOVWZ`, `LE_MOVHZ`); macroized `POLY1305_ADD` and `POLY1305_MUL`.
- **Dependencies:** Called from `sum_asm.go`; uses `textflag.h`.
- **Integration role:** Provides optimized backend across both big-endian and little-endian ppc64 variants.
- **Risks:** Endianness branches are correctness-critical, especially partial-block assembly in `less8/less4/less2` paths.
- **Study notes:** Macro structure mirrors conceptual Poly1305 steps and is easier to audit than raw repeated instruction blocks.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/internal/poly1305/sum_s390x.go`
- **Purpose:** s390x-specific `mac` implementation with runtime vector-facility dispatch.
- **Important symbols/configuration:** `cpu.S390X.HasVX`; larger buffer `[16*TagSize]byte`; `updateVX` vs `updateGeneric` choice; Sum threshold uses generic for `<=2` blocks.
- **Dependencies:** `golang.org/x/sys/cpu`; assembly symbol `updateVX` from `sum_s390x.s`.
- **Integration role:** Balances throughput and call overhead on s390x by batching and dynamic capability detection.
- **Risks:** Runtime feature detection path-splitting can hide bugs if VX/non-VX paths diverge semantically.
- **Study notes:** Unlike other asm paths, buffer size is a deliberate performance policy, not just compatibility glue.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/internal/poly1305/sum_s390x.s`
- **Purpose:** Vector-facility (`vx`) accelerated s390x Poly1305 update using SIMD lanes and 26-bit limb arithmetic.
- **Important symbols/configuration:** Extensive macros (`MULTIPLY`, `REDUCE`, `EXPAND`); constants table for byte permutation; dual-lane processing with `r^2` strategy; special final handling for 1–2 remaining blocks.
- **Dependencies:** Called by `updateVX` declaration in `sum_s390x.go`; assumes same `macState` layout and generic-compatible output bounds.
- **Integration role:** Highest-performance backend for s390x when VX is available, including lane-summation back into generic state form.
- **Risks:** Extremely complex control/data flow; tail-case coefficient rewrites (`b2`, `b1`) are high-risk for subtle correctness regressions.
- **Study notes:** The top-of-file algorithm notes are essential for audit; implementation intentionally trades readability for SIMD throughput.


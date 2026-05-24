# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/internal/poly1305/sum_generic.go

Source group: `group-028070-cd1699178ae4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/internal/poly1305/mac_noasm.go`
- **Purpose:** Defines `type mac struct{ macGeneric }` fallback when optimized arch-specific implementations are unavailable.
- **Important symbols/config:** Build tag `(!amd64 && !loong64 && !ppc64le && !ppc64 && !s390x) || !gc || purego` forces generic path for unsupported arch, non-`gc`, or `purego`.
- **Dependencies:** Relies entirely on `macGeneric` from `sum_generic.go`.
- **Integration role:** Acts as compile-time selector to keep `poly1305.MAC` API stable while swapping internals.
- **Risks:** Performance-only risk; functional risk mainly if build tags are mis-set and wrong backend is selected.
- **Study notes:** Good anchor for understanding architecture dispatch strategy in Go crypto packages.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/internal/poly1305/poly1305.go`
- **Purpose:** Public/internal package API surface for Poly1305 (`Sum`, `Verify`, `New`, `MAC` methods).
- **Important symbols/config:** `TagSize=16`; `MAC.finalized` enforces one-shot semantics after `Sum`/`Verify`; constant-time compare via `crypto/subtle.ConstantTimeCompare`.
- **Dependencies:** Calls `initialize`, backend `mac.Write/Sum`, and `subtle` for side-channel-safe equality.
- **Integration role:** Front door for callers; hides arch-specific implementation and enforces misuse protections.
- **Risks:** Security-critical misuse if key reused across messages (explicitly warned); panic on write-after-finalize can surprise callers if object lifecycle is mishandled.
- **Study notes:** `Sum` convenience wraps streaming API; `Verify` recomputes tag then constant-time compares.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/internal/poly1305/sum_amd64.s`
- **Purpose:** Hand-optimized amd64 assembly for `update(state, msg)` block absorption and multiply/reduce loop.
- **Important symbols/config:** Processes 16-byte chunks; handles tail (`0..15` bytes) by constructing padded block with appended `1` bit semantics.
- **Dependencies:** ABI-coupled with `macState` layout (`h[0..2], r[0..1]`) from Go code; called by `sum_asm.go`.
- **Integration role:** Hot path acceleration for amd64 in non-`purego` builds.
- **Risks:** High maintenance/portability risk from subtle arithmetic invariants and register-level carry logic; divergence from generic logic could cause silent tag mismatch.
- **Study notes:** Generated file (`sum_amd64_asm.go`), so source-of-truth is generator, not this assembly artifact.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/internal/poly1305/sum_asm.go`
- **Purpose:** Go wrapper that routes `mac.Write`/`mac.Sum` to assembly `update` while preserving generic buffering semantics.
- **Important symbols/config:** Build tag `gc && !purego && (amd64 || loong64 || ppc64 || ppc64le)`; `//go:noescape` on `update`.
- **Dependencies:** Uses `macGeneric` state fields (`buffer`, `offset`, `macState`) and `finalize`.
- **Integration role:** Bridge layer between platform-neutral API and arch-specific assembly updates.
- **Risks:** Correctness depends on strict equivalence with generic chunking and tail handling; any mismatch between asm/go backends affects interoperability tests.
- **Study notes:** Avoids function-pointer dispatch for performance; duplicates generic control flow intentionally.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/internal/poly1305/sum_generic.go`
- **Purpose:** Reference constant-time limb arithmetic implementation of Poly1305, including key setup, update, reduction, and finalize.
- **Important symbols/config:** `macState`, `rMask0/rMask1` clamping, `updateGeneric`, `finalize`, modulus constants `p0/p1/p2`, helper masks and `select64`.
- **Dependencies:** `encoding/binary`, `math/bits`; consumed by fallback builds and as correctness baseline for optimized paths.
- **Integration role:** Canonical algorithm implementation; also reused by s390x fallback decisions.
- **Risks:** Security-critical arithmetic assumptions (overflow bounds) guarded by panics; any change to limb invariants can break constant-time/correctness properties.
- **Study notes:** Comments are unusually explanatory and map directly to RFC-style math; best file for onboarding and verification against asm backends.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/internal/poly1305/sum_loong64.s`
- **Purpose:** loong64 assembly `update` implementation equivalent to generic block absorb/multiply/reduce flow.
- **Important symbols/config:** Uses explicit carry tracking (`SGTU` etc.), 16-byte block loop, and partial-tail reconstruction with inserted `1`.
- **Dependencies:** Same `macState` memory layout contract as other assembly backends.
- **Integration role:** Performance backend selected through `sum_asm.go` build tags on loong64.
- **Risks:** Newer architecture backend (copyright 2025) may have less ecosystem burn-in; carry-chain or tail-edge bugs are hard to detect without strong test vectors.
- **Study notes:** Structure closely mirrors amd64 routine, useful for cross-arch diffing of algorithm invariants.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/internal/poly1305/sum_ppc64x.s`
- **Purpose:** ppc64/ppc64le assembly `update` path ported from amd64, with endian-aware loads.
- **Important symbols/config:** Macros `POLY1305_ADD`/`POLY1305_MUL`; LE abstraction via `LE_MOV*` macros to support both endian variants.
- **Dependencies:** Includes `textflag.h`; relies on macro-expanded carry behavior and same Go-side state layout.
- **Integration role:** Optimized backend for PowerPC builds under non-`purego`.
- **Risks:** Endianness handling is a key correctness risk area; macro-heavy style can obscure subtle carry/shift bugs.
- **Study notes:** Tail-handling branches (`>8`, `==8`, `<8`) are explicit and worth targeted test coverage.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/internal/poly1305/sum_s390x.go`
- **Purpose:** s390x-specific Go wrapper choosing between vector assembly (`updateVX`) and generic update; uses larger buffering for vector efficiency.
- **Important symbols/config:** Runtime feature gate `cpu.S390X.HasVX`; `buffer [16*TagSize]byte`; in `Sum`, vector used only when remainder `> 2*TagSize`.
- **Dependencies:** `golang.org/x/sys/cpu`, `updateVX` from assembly, `updateGeneric`, `finalize`.
- **Integration role:** Hybrid dispatcher balancing startup overhead vs throughput on s390x.
- **Risks:** Runtime CPU-feature detection path split can hide backend-specific bugs; heuristic thresholds impact performance predictability.
- **Study notes:** Only backend with runtime dispatch (not just compile-time dispatch), so behavior differs across machines with same binary.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/internal/poly1305/sum_s390x.s`
- **Purpose:** Vector-facility (VX) accelerated s390x Poly1305 update routine processing up to two blocks per iteration with SIMD lanes.
- **Important symbols/config:** Extensive macros (`MULTIPLY`, `REDUCE`, `EXPAND`), constants table `·constants<>`, dual-lane accumulation with `r²` strategy, special handling for 1- or 2-block tail (`b1`, `b2`).
- **Dependencies:** Tight contract with `updateVX` declaration and `macState` layout; used only when `HasVX`.
- **Integration role:** Highest-throughput backend for large messages on capable s390x CPUs.
- **Risks:** Most complex implementation in set; correctness risk concentrated in lane recombination, tail coefficient switching (r² vs r), and reduction steps; TODO comments indicate known optimization/proof gaps.
- **Study notes:** Comments provide algorithm rationale and are essential for maintenance; this file is best studied alongside generic `updateGeneric` to validate equivalent math.


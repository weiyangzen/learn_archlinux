# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20poly1305/chacha20poly1305_generic.go

Source group: `group-034239-7490c4ca5985`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20poly1305/chacha20poly1305.go`
- **Purpose:** Public/core AEAD wrapper for ChaCha20-Poly1305 (RFC 8439) with shared constants, constructor, size checks, and top-level `Seal`/`Open` validation.
- **Important symbols/config:** `KeySize=32`, `NonceSize=12`, `NonceSizeX=24`, `Overhead=16`, `New`, `errOpen`, `sliceForAppend`.
- **Dependencies:** `crypto/cipher`, `errors`; delegates crypto work to internal `seal/open` methods implemented per platform.
- **Integration role:** Entry point used by callers; enforces nonce/message limits before dispatching to asm/generic backend.
- **Risks:** Misuse panics on nonce length; strict size panics for oversized messages; random 96-bit nonce reuse risk called out in comments.
- **Study notes:** `sliceForAppend` is central for allocation/alias behavior and is reused across all implementations.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20poly1305/chacha20poly1305_amd64.go`
- **Purpose:** amd64 fast-path glue between Go API and assembly implementations.
- **Important symbols/config:** build tag `gc && !purego`; `useAVX2 = HasAVX2 && HasBMI2`; `setupState`; asm entrypoints `chacha20Poly1305Open/Seal`.
- **Dependencies:** `golang.org/x/sys/cpu` for feature detection, `internal/alias` for overlap safety, `encoding/binary`.
- **Integration role:** Chooses asm vs generic (`HasSSSE3` gate), prepares ChaCha state, validates overlap constraints, zeroes output on auth failure.
- **Risks:** CPU-feature gating correctness is critical; overlap panics must match API expectations.
- **Study notes:** Counter starts at 0 in `setupState`; backend handles Poly1305 key derivation and block counter progression.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20poly1305/chacha20poly1305_amd64.s`
- **Purpose:** Generated hand-optimized amd64 assembly for ChaCha20-Poly1305 `Seal`/`Open` and Poly1305 hashing.
- **Important symbols/config:** build tag `gc && !purego`; `polyHashADInternal<>`; `chacha20Poly1305Open`; `chacha20Poly1305Seal`; AVX2/SSE split; constants (`chacha20Constants`, `polyClampMask`, `sseIncMask`, `avx2IncMask`, `rol8/rol16`, `andMask`).
- **Dependencies:** Consumed via Go declarations in `chacha20poly1305_amd64.go`; relies on x86 SIMD/bitmanip features.
- **Integration role:** Performance-critical engine for amd64, including specialized tails (short/medium/large buffers), tag generation/verification, and constant-time compare on open.
- **Risks:** Extremely high maintenance complexity; correctness/security regressions are easy if manually edited. File is generated and marked DO NOT EDIT.
- **Study notes:** Read as two pipelines: ChaCha keystream generation + interleaved Poly1305 accumulation; focus on control-flow labels for tail handling and auth finalize blocks.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20poly1305/chacha20poly1305_generic.go`
- **Purpose:** Portable pure-Go ChaCha20-Poly1305 implementation.
- **Important symbols/config:** `writeWithPadding`, `writeUint64`, `sealGeneric`, `openGeneric`; Poly1305 tag size usage and counter jump to 1.
- **Dependencies:** `golang.org/x/crypto/chacha20`, `internal/poly1305`, `internal/alias`, `encoding/binary`.
- **Integration role:** Fallback backend for non-asm builds/CPUs and correctness reference behavior for asm parity.
- **Risks:** Still panics on invalid overlap via `alias`; decryption only after `Verify` to avoid releasing unauthenticated plaintext; output zeroed on auth failure.
- **Study notes:** Authentication input order is AAD || pad || ciphertext || pad || len(AAD) || len(ciphertext), matching RFC 8439.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20poly1305/chacha20poly1305_noasm.go`
- **Purpose:** Build-tag shim forcing generic implementation when amd64 asm path is unavailable.
- **Important symbols/config:** build tag `!amd64 || !gc || purego`; methods `seal`/`open` forward directly.
- **Dependencies:** Internal generic functions only.
- **Integration role:** Keeps API shape identical while selecting portable backend at compile time.
- **Risks:** Performance-only tradeoff; behavior should remain identical.
- **Study notes:** Minimal but important for deterministic build selection across toolchains/architectures.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20poly1305/fips140only_compat.go`
- **Purpose:** Pre-Go1.26 compatibility stub for FIPS enforcement check.
- **Important symbols/config:** build tag `!go1.26`; `fips140Enforced() bool { return false }`.
- **Dependencies:** None.
- **Integration role:** Lets constructors compile on older Go without `crypto/fips140`.
- **Risks:** On older Go versions, package never self-disables for FIPS-only mode.
- **Study notes:** This is a version-gated policy hook, not cryptographic logic.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20poly1305/fips140only_go1.26.go`
- **Purpose:** Go1.26+ FIPS enforcement hook.
- **Important symbols/config:** build tag `go1.26`; imports `crypto/fips140`; returns `fips140.Enforced()`.
- **Dependencies:** Standard library `crypto/fips140` (newer Go).
- **Integration role:** Used by `New`/`NewX` to reject ChaCha20-Poly1305 in FIPS-only mode.
- **Risks:** Behavior differs by toolchain version/build mode; callers may see runtime constructor errors where older builds allowed usage.
- **Study notes:** Security-policy gate is centralized, making constructor behavior version-sensitive by design.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/chacha20poly1305/xchacha20poly1305.go`
- **Purpose:** XChaCha20-Poly1305 AEAD wrapper with 24-byte nonce support.
- **Important symbols/config:** `xchacha20poly1305` type; `NewX`; `NonceSize() -> 24`; HChaCha20 subkey derivation; derived 12-byte nonce with first 4 bytes reserved counter space.
- **Dependencies:** `golang.org/x/crypto/chacha20` (`HChaCha20`), base `chacha20poly1305` implementation.
- **Integration role:** Reuses standard ChaCha20-Poly1305 engine by deriving per-message subkey/nonce from extended nonce.
- **Risks:** Same panic/error patterns as base type; still enforces ~256GB size bound due to reused 32-bit counter path despite XChaCha’s theoretical larger counter support.
- **Study notes:** Good example of “construction layering”: XChaCha key schedule wrapper + unchanged AEAD core.


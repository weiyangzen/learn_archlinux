# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x25519/curve_generic.go

Source group: `group-033086-97490968dbf6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x25519/curve.go`
- **Purpose:** Core scalar-multiplication orchestration for X25519, with `ladderJoye` (fixed-base public key generation) and `ladderMontgomery` (variable-base shared secret).
- **Important symbols/config:** `ladderJoye`, `ladderMontgomery`, `toAffine`, `lowOrderPoints`; constants `n=255`, `h=3`; work arrays with strict element ordering comments.
- **Dependencies:** `github.com/cloudflare/circl/math/fp25519` for field ops; package-level `tableGenerator`; helper ops `double`, `diffAdd`, `ladderStep` (resolved to asm or generic by build tags).
- **Integration role:** Implements the arithmetic engine called by `KeyGen` and `Shared` in `key.go`; writes affine x-coordinate bytes back into `Key`.
- **Risks:** Correctness depends on preserving work-array slot order and constant-time swap/move semantics; `toAffine` inverts `z` (edge-case behavior if invalid/projective zero depends on fp layer); subtle mistakes here break interoperability/security.
- **Study notes:** Joye ladder uses precomputed table entries (`tableGenerator[s*Size:(s+1)*Size]`) and a trailing `h` doublings; Montgomery ladder scans bits high-to-low with branchless transition via `move^bit`.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x25519/curve_amd64.go`
- **Purpose:** amd64 dispatch layer mapping package-level primitives to assembly implementations.
- **Important symbols/config:** Build tag `amd64 && !purego`; `hasBmi2Adx = cpu.X86.HasBMI2 && cpu.X86.HasADX`; wrappers `double`, `diffAdd`, `ladderStep`, `mulA24`; `//go:noescape` asm declarations.
- **Dependencies:** `golang.org/x/sys/cpu` for runtime feature detection; fp type from `fp25519`.
- **Integration role:** Selected on supported builds, giving optimized execution without changing higher-level ladder logic.
- **Risks:** CPU feature detection and asm macro gating must stay consistent; ABI/signature mismatches between Go and asm are high-impact failures.
- **Study notes:** `var _ = hasBmi2Adx` keeps symbol referenced in Go, while actual path selection is handled in asm via macros from included headers.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x25519/curve_amd64.h`
- **Purpose:** Assembly macro composition for ladder/diff-add/double operation sequences in legacy and BMI2/ADX variants.
- **Important symbols/config:** Macros `ladderStepLeg`, `ladderStepBmi2Adx`, `difAddLeg`, `difAddBmi2Adx`, `doubleLeg`, `doubleBmi2Adx`.
- **Dependencies:** Relies on low-level arithmetic macros from `fp_amd64.h` (`integerMul*`, `reduceFromDouble*`, `addSub`, `cselect`, etc.).
- **Integration role:** Shared instruction templates used by `curve_amd64.s` entrypoints, ensuring algorithm parity across CPU capability paths.
- **Risks:** Macro ordering is algorithmically sensitive; any reordering can break ladder invariants or constant-time properties.
- **Study notes:** Clear one-to-one structure between Leg and Adx variants helps diff-based auditing for functional equivalence.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x25519/curve_amd64.s`
- **Purpose:** Hand-written amd64 implementations for `mulA24`, ladder step, differential add, and point doubling.
- **Important symbols/config:** Build tag `amd64 && !purego`; constant `CTE_A24=121666`; macros `multiplyA24Leg`, `multiplyA24Adx`; entrypoints `mulA24Amd64`, `ladderStepAmd64`, `diffAddAmd64`, `doubleAmd64`; runtime `CHECK_BMI2ADX(...)`.
- **Dependencies:** Includes `../../math/fp25519/fp_amd64.h` and local `curve_amd64.h`; uses x86 instructions including `MULQ`/`MULXQ`, `CMOV`, ADX/BMI2 path.
- **Integration role:** Performance-critical backend used transparently by Go wrappers in `curve_amd64.go`.
- **Risks:** High complexity and register/stack discipline sensitivity; constant-time guarantees depend on macro correctness and no accidental secret-dependent branching.
- **Study notes:** Comments document work/stack layout for each function; useful anchor for verifying correspondence with generic formulas.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x25519/curve_generic.go`
- **Purpose:** Pure-Go reference/fallback implementations of ladder primitives and `A24` multiply.
- **Important symbols/config:** `doubleGeneric`, `diffAddGeneric`, `ladderStepGeneric`, `mulA24Generic`; `A24=121666`; limb width logic via 4x `uint64`.
- **Dependencies:** `fp25519` ops (`AddSub`, `Sqr`, `Mul`, `Sub`, `Cswap`, `Cmov`, `Add`), plus `encoding/binary` and `math/bits`.
- **Integration role:** Used by non-amd64 or `purego`; also serves as readable spec-equivalent for auditing asm behavior.
- **Risks:** Temporary allocations (`&fp.Elt{}`) in hot paths can affect performance; arithmetic carry/reduction sequence in `mulA24Generic` must remain exact.
- **Study notes:** `mulA24Generic` explicitly performs 256-bit multiply-by-constant and reduction mod `2^255-19` using the `*38` fold trick.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x25519/curve_noasm.go`
- **Purpose:** Build-tag bridge selecting generic implementations when asm is unavailable or disabled.
- **Important symbols/config:** Build tag `!amd64 || purego`; function aliases `double`, `diffAdd`, `ladderStep`, `mulA24` -> generic versions.
- **Dependencies:** `fp25519` type only.
- **Integration role:** Keeps upper-layer code architecture identical regardless of platform, changing only primitive backend.
- **Risks:** Minimal; primarily correctness coupling to generic functions.
- **Study notes:** Simple indirection file; good starting point to understand backend selection behavior.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x25519/doc.go`
- **Purpose:** Package-level protocol/security contract documentation for X25519 usage.
- **Important symbols/config:** States RFC7748 compatibility and low-order public key validation expectations for contributory behavior.
- **Dependencies:** References external specs/papers only.
- **Integration role:** Explains why `Shared` performs low-order checks and returns boolean validity.
- **Risks:** If behavior/documentation diverge, callers may misuse API assumptions.
- **Study notes:** Useful context for interpreting `key.go` validation path and `lowOrderPoints` table in `curve.go`.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x25519/key.go`
- **Purpose:** Public API surface for key clamping, key generation, shared secret derivation, and public-key validation.
- **Important symbols/config:** `Size=32`, `type Key [32]byte`, methods `clamp`, `isValidPubKey`; funcs `KeyGen`, `Shared`.
- **Dependencies:** `crypto/subtle` for constant-time compare; `fp25519.Modp`; ladder funcs from `curve.go`.
- **Integration role:** Entry points used by consumers; enforces clamping and low-order rejection semantics before/after ladder operations.
- **Risks:** `isValidPubKey` mutates receiver via `fp.Modp((*fp.Elt)(k))`; safe in current usage (`validPk` copy) but hazardous if reused differently; `Shared` still computes ladder even when `ok=false`, so callers must check return value.
- **Study notes:** `Shared` masks top unused bit before validation (`validPk[31] &= (1<<(255%8))-1`) to canonicalize input domain.

## `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x25519/table.go`
- **Purpose:** Fixed-base precomputation table backing Joye ladder for fast public-key generation.
- **Important symbols/config:** `tableGenerator [256*fp25519.Size]byte`; comment defines entries `t[i]=(x_i+1)/(x_i-1)` for `(x_i,y_i)=2^i G`.
- **Dependencies:** `fp25519.Size`.
- **Integration role:** Read by `ladderJoye` (`curve.go`) as 32-byte slices per step.
- **Risks:** Data integrity critical; any corruption silently yields incorrect keys. Large static blob increases audit difficulty and vendor diff noise.
- **Study notes:** Table size comment says 8192 bytes and matches `256*32`; verify generation provenance when updating vendored CIRCL versions.


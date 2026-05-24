# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x448/curve_generic.go

Source group: `group-033087-e8380beed245`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x448/curve.go`
- **Purpose:** Core X448 scalar multiplication flows: fixed-base (`ladderJoye`) for key generation and variable-base (`ladderMontgomery`) for shared secret computation.
- **Important symbols/config:**
  - `ladderJoye(k *Key)`: right-to-left Joye ladder with precomputed `tableGenerator`.
  - `ladderMontgomery(k, xP *Key)`: left-to-right Montgomery ladder over 448 bits.
  - `toAffine(k, x, z)`: inversion + multiplication to convert projective to affine x-coordinate bytes.
  - `lowOrderPoints`: hardcoded low-order/twist points used by public-key validation.
  - Constants: `n=448`, `h=2` in Joye ladder.
- **Dependencies:** `github.com/cloudflare/circl/math/fp448` field ops (`Inv`, `Mul`, `SetOne`, `ToBytes`); helper ops (`double`, `diffAdd`, `ladderStep`) resolved by asm/generic backends.
- **Integration role:** Mathematical engine called by `KeyGen` and `Shared` in `key.go`; bridges high-level key API with low-level field arithmetic and precomputation.
- **Risks/attention points:**
  - Mutates input `k` buffer to store output (in-place behavior is subtle).
  - Correctness depends on strict ordering of `w` tuple comments (“order must be preserved”).
  - Constant-time behavior depends on backend implementations of `diffAdd/ladderStep` and conditional swaps/moves.
- **Study notes:** Compare Joye fixed-base flow vs Montgomery generic flow; trace how bit extraction drives ladder state transitions and final affine conversion.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x448/curve_amd64.go`
- **Purpose:** amd64 non-pure-Go dispatch layer that binds Go symbols to assembly implementations.
- **Important symbols/config:**
  - Build tags: `amd64 && !purego`.
  - `hasBmi2Adx = cpu.X86.HasBMI2 && cpu.X86.HasADX`.
  - Wrappers: `double`, `diffAdd`, `ladderStep`, `mulA24` -> `*Amd64`.
  - `//go:noescape` declarations for assembly entry points.
- **Dependencies:** `golang.org/x/sys/cpu` for feature detection; `fp448.Elt` types.
- **Integration role:** Transparent performance backend selected at compile time; same API as generic path.
- **Risks/attention points:**
  - Backend divergence risk: asm and generic must remain behaviorally identical.
  - CPU-feature checks influence runtime path inside asm; wrong assumptions can break portability/perf.
- **Study notes:** Start here to understand how Go code swaps in architecture-specific primitives without changing call sites.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x448/curve_amd64.h`
- **Purpose:** Assembly macro library defining ladder/diff-add/double operation sequences for legacy and BMI2/ADX variants.
- **Important symbols/config:**
  - Macros: `ladderStepLeg`, `ladderStepBmi2Adx`, `difAddLeg`, `difAddBmi2Adx`, `doubleLeg`, `doubleBmi2Adx`.
  - Uses operation building blocks (`addSub`, `integerMul*`, `integerSqr*`, `reduceFromDouble*`, `cselect`, `multiplyA24*`).
- **Dependencies:** Relies on lower-level arithmetic macros from fp448 asm headers.
- **Integration role:** Shared recipe layer used by `curve_amd64.s` to compose full field/curve routines.
- **Risks/attention points:**
  - Macro expansion complexity makes audit/debug difficult.
  - Any mismatch between `*Leg` and `*Bmi2Adx` sequences can cause hard-to-find correctness bugs.
- **Study notes:** Read as algebraic step schedules, not as standalone code; map each macro block to corresponding generic Go routine.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x448/curve_amd64.s`
- **Purpose:** Handwritten amd64 assembly implementations for core X448 ladder primitives and `A24` multiply.
- **Important symbols/config:**
  - Build tags: `amd64 && !purego`.
  - Includes `fp_amd64.h` and `curve_amd64.h`.
  - Constants: `CTE_A24 = 39082`, `Size = 56`.
  - Exported routines: `mulA24Amd64`, `ladderStepAmd64`, `diffAddAmd64`, `doubleAmd64`.
  - Runtime path selection via `CHECK_BMI2ADX(...)`.
- **Dependencies:** fp448 asm macro infrastructure for arithmetic/reduction/cswap/cselect.
- **Integration role:** Hot path for scalar multiplication on amd64; called through thin Go wrappers.
- **Risks/attention points:**
  - Assembly is high-risk maintenance surface (register/stack discipline, macro correctness).
  - Comments include a probable typo (`z4` in one comment) showing docs may drift from code.
  - Constant-time guarantees depend on correct use of conditional-swap/select macros.
- **Study notes:** Pair each routine with `curve_generic.go` equivalent to verify semantic parity.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x448/curve_generic.go`
- **Purpose:** Pure-Go reference/fallback implementations of doubling, differential addition, ladder step, and `A24` multiplication.
- **Important symbols/config:**
  - `doubleGeneric`, `diffAddGeneric`, `ladderStepGeneric`, `mulA24Generic`.
  - `A24 = 39082` and limb-wise arithmetic using `bits.Mul64`/`bits.Add64`.
  - Explicit little-endian packing/unpacking of 7×64-bit limbs (`56` bytes).
- **Dependencies:** `fp448` arithmetic API; standard `encoding/binary`, `math/bits`.
- **Integration role:** Used on non-amd64 or `purego` builds; also serves as readable spec for asm behavior.
- **Risks/attention points:**
  - Manual limb carry/reduction logic is correctness-sensitive.
  - Assumes exact byte layout and size of `fp448.Elt`; representation changes would be risky.
- **Study notes:** Best file for understanding algorithmic intent before reading asm/macro expansions.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x448/curve_noasm.go`
- **Purpose:** Build-tag switch routing core ops to generic Go implementations when asm is unavailable/disabled.
- **Important symbols/config:**
  - Build tags: `!amd64 || purego`.
  - Functions `double`, `diffAdd`, `ladderStep`, `mulA24` map to `*Generic`.
- **Dependencies:** `fp448` element types and generic routines.
- **Integration role:** Keeps higher-level code backend-agnostic via same symbol names as asm path.
- **Risks/attention points:** Functional drift possible if generic and asm paths are not tested together.
- **Study notes:** Simple but central for portability behavior.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x448/doc.go`
- **Purpose:** Package-level documentation for X448 usage and public-key validation rationale.
- **Important symbols/config:** States `Shared` performs low-order-point validation internally and may return `false`.
- **Dependencies:** References RFC7748 and contributory-behavior literature.
- **Integration role:** Clarifies security contract for callers (any public key accepted mathematically, but validation needed for contributory behavior).
- **Risks/attention points:** Callers must check boolean return from `Shared`; ignoring it can silently accept invalid peer keys.
- **Study notes:** Read first to frame why `lowOrderPoints` logic exists in `key.go`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x448/key.go`
- **Purpose:** Public API for key clamping, key generation, shared-secret derivation, and public-key validation.
- **Important symbols/config:**
  - `Size = 56`, `type Key [Size]byte`.
  - `clamp`: `k[0] &= 252`, `k[55] |= 128`.
  - `isValidPubKey`: `fp.Modp` normalize then constant-time compare against `lowOrderPoints`.
  - `KeyGen`: `ladderJoye(public.clamp(secret))`.
  - `Shared`: validates peer key, computes with `ladderMontgomery(shared.clamp(secret), &validPk)`, returns validity bool.
- **Dependencies:** `crypto/subtle`, `fp448`, and curve ladder functions.
- **Integration role:** Main caller-facing interface; orchestrates math backend + validation policy.
- **Risks/attention points:**
  - `Shared` computes even when key invalid, then signals via bool; callers must enforce the return value.
  - `isValidPubKey` mutates a copy (`validPk`) via `Modp`, which is safe here but worth noting for API expectations.
- **Study notes:** This file defines operational semantics expected by higher protocols.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/dh/x448/table.go`
- **Purpose:** Static precomputed generator table used by Joye fixed-base multiplication.
- **Important symbols/config:**
  - `tableGenerator = [448 * fp.Size]byte` (25088 bytes).
  - Commented definition: entries correspond to transformed points derived from successive doublings of generator.
- **Dependencies:** `fp.Size` from `fp448`.
- **Integration role:** Performance-critical data source for `ladderJoye`; avoids recomputing fixed-base intermediates.
- **Risks/attention points:**
  - Large embedded constant is hard to audit manually; corruption/regeneration errors are high impact.
  - Binary size and cache behavior tradeoff for speed.
- **Study notes:** Treat as generated cryptographic data; focus on how it is indexed/consumed in `curve.go` rather than line-by-line values.


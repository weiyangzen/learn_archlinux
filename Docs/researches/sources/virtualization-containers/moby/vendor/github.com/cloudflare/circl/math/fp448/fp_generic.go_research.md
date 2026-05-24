# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp448/fp_generic.go

Source group: `group-033093-d838f93edbe2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp448/fp.go`
- **Purpose**: Public API for arithmetic in \( \mathrm{GF}(2^{448}-2^{224}-1) \); defines element type, modulus, high-level ops (`Inv`, `InvSqrt`, `Add`, `Mul`, etc.).
- **Important symbols/config**:
  - `Size = 56`, `type Elt [56]byte` (little-endian field element encoding).
  - `p` and `P()` expose the prime modulus.
  - `Modp(z)` canonicalizes by `Sub(z,z,&p)` (depends on subtraction implementation handling conditional add-back).
  - Exponentiation chain `powPminus3div4` is core for inverse/sqrt routines.
- **Dependencies**:
  - `errors` for `ToBytes`.
  - `github.com/cloudflare/circl/internal/conv` for string conversion.
  - Low-level arithmetic via package-private dispatch (`add/sub/mul/sqr/cmov/cswap`).
- **Integration role**: High-level API used by higher ECC/protocol code while delegating constant-time arithmetic to arch-specific/generic backends.
- **Risks**:
  - `Modp`, `IsZero`, `IsOne`, `ToBytes` mutate input pointers; callers may not expect in-place normalization.
  - `Cmov/Cswap` assume `n` is `0/1`; behavior otherwise documented as undefined in asm macros.
  - Correctness/security depends heavily on subtle exponent chain and backend arithmetic invariants.
- **Study notes**: The math exploits \(p = 4k+3\), enabling inversion/sqrt via fixed exponentiation instead of generic extended Euclid/Tonelli-Shanks.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp448/fp_amd64.go`
- **Purpose**: amd64 non-`purego` dispatcher binding Go wrappers to assembly implementations.
- **Important symbols/config**:
  - Build tag: `amd64 && !purego`.
  - `hasBmi2Adx = cpu.X86.HasBMI2 && cpu.X86.HasADX` runtime feature gate.
  - Wrappers (`cmov`, `add`, `mul`, etc.) call `*Amd64` assembly symbols.
- **Dependencies**: `golang.org/x/sys/cpu` for feature detection.
- **Integration role**: Selects fast-path implementation on amd64; shared API surface remains unchanged.
- **Risks**:
  - Runtime feature checks must align with asm instruction usage; mismatch would crash on unsupported CPUs.
  - Go/asm ABI coupling (`//go:noescape`, parameter layout) is brittle across refactors.
- **Study notes**: `var _ = hasBmi2Adx` prevents unused warning and ensures symbol exists for asm macro checks.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp448/fp_amd64.h`
- **Purpose**: Macro library implementing limb arithmetic, conditional ops, multiplication/squaring, and reduction for amd64 asm.
- **Important symbols/config**:
  - `CHECK_BMI2ADX` chooses ADX/BMI2 vs legacy sequence at runtime.
  - `cselect`/`cswap` use `CMOV`-based branchless conditional assignment/swap.
  - Arithmetic/reduction macros (`additionLeg/Adx`, `subtraction`, `integerMul*`, `integerSqr*`, `reduceFromDouble*`, `addSub`).
- **Dependencies**: Included by `fp_amd64.s`; relies on Go asm syntax and CPU flags semantics.
- **Integration role**: Core performance/constant-time kernel for amd64 path.
- **Risks**:
  - Extremely high complexity; easy to introduce carry/borrow bugs.
  - Comments note undefined behavior when control bit not in `{0,1}`.
  - Constant-time expectations depend on microarchitectural behavior of `CMOV`/ADX sequences.
- **Study notes**: Reduction logic is tailored to pseudo-Mersenne form \(2^{448}-2^{224}-1\), repeatedly folding high limbs into low limbs via shifts/adds.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp448/fp_amd64.s`
- **Purpose**: Exposes Go-callable assembly entry points and binds them to macro implementations.
- **Important symbols/config**:
  - Build tag: `amd64 && !purego`.
  - Functions: `cmovAmd64`, `cswapAmd64`, `addAmd64`, `subAmd64`, `addsubAmd64`, `mulAmd64`, `sqrAmd64`.
  - `CHECK_BMI2ADX` used in `add/mul/sqr` to select fast instruction-set path.
  - Stack frames `$112` for `mul/sqr` hold 2x-width temporaries before reduction.
- **Dependencies**: `textflag.h`, macro definitions in `fp_amd64.h`.
- **Integration role**: Concrete execution layer called by `fp_amd64.go` wrappers.
- **Risks**:
  - ABI/stack-size mistakes can silently corrupt results.
  - Macro indirection complicates debugging and formal auditability.
- **Study notes**: `mul/sqr` compute wide products then reduce; `sub/addsub` are direct field-domain operations.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp448/fp_generic.go`
- **Purpose**: Portable pure-Go implementation of all field primitives.
- **Important symbols/config**:
  - Branchless `cmovGeneric/cswapGeneric` using mask `m := -uint64(n&1)`.
  - Limb arithmetic (`addGeneric/subGeneric`) with explicit carry/borrow chains and two-stage end-around reduction.
  - `mulGeneric` computes 7x7 limb product and calls `red64`.
  - `red64` performs pseudo-Mersenne reduction from 896-bit intermediate to 448-bit representative.
- **Dependencies**: `encoding/binary`, `math/bits`.
- **Integration role**: Correctness reference + fallback on non-amd64 or `purego`; also conceptual mirror of asm algorithms.
- **Risks**:
  - Dense bit-twiddling in `red64` is error-prone.
  - Assumes little-endian byte encoding throughout.
  - `n` outside `{0,1}` still masked to low bit (more forgiving than asm comments, but semantic mismatch possible).
- **Study notes**: Good file for understanding algorithmic intent before reading asm; reduction and carry flow map directly to assembly macros.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp448/fp_noasm.go`
- **Purpose**: Build-tagged adapter wiring package-private ops to generic Go backend.
- **Important symbols/config**:
  - Build tag: `!amd64 || purego`.
  - One-line wrappers: `cmov`, `add`, `mul`, etc. -> `*Generic`.
- **Dependencies**: Internal package functions in `fp_generic.go`.
- **Integration role**: Keeps API identical while swapping implementation by platform/build mode.
- **Risks**: Minimal logic; main risk is divergence if new primitive added in one backend but not the other.
- **Study notes**: Confirms dispatch architecture: public API in `fp.go`, backend selected entirely by build tags.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp448/fuzzer.go`
- **Purpose**: `gofuzz` target validating `red64` reduction correctness against big.Int reference arithmetic.
- **Important symbols/config**:
  - Build tag: `gofuzz`.
  - `FuzzReduction(data []byte)` expects exactly `2*Size` bytes (896-bit input split into low/high halves).
  - Reference loop repeatedly folds `t` using \(2^{448} \equiv 2^{224}+1 \pmod p\).
- **Dependencies**:
  - `encoding/binary`, `math/big`, `fmt`.
  - `github.com/cloudflare/circl/internal/conv` helpers.
- **Integration role**: Offline test harness for arithmetic core (`red64`), useful for regression detection after low-level changes.
- **Risks**:
  - Uses older `go-fuzz` workflow; may not be part of normal CI.
  - Panics on mismatch (fine for fuzzing, not runtime code).
- **Study notes**: Excellent executable spec for reduction math; compare this reference fold with `red64` and `reduceFromDouble*` when auditing correctness.


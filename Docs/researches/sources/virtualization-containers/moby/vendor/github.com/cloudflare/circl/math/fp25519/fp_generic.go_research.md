# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp25519/fp_generic.go

Source group: `group-033092-9ab49473ef99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp25519/fp.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp25519/fp.go)
- **Purpose:** Public field API for GF(2^255-19): element type, constants, normalization, inversion, inverse-square-root, and exported arithmetic wrappers.
- **Important symbols/config:** `Size=32`, `type Elt [32]byte` (little-endian), modulus `p=2^255-19`, `P()`, `Modp()`, `Inv()`, `InvSqrt()`.
- **Dependencies:** `errors` for size validation, `internal/conv.BytesLe2Hex` for `String()`.
- **Integration role:** Defines stable high-level semantics while delegating core ops (`add/sub/mul/sqr/cmov/...`) to arch-selected backends.
- **Risks:** `ToBytes` and `IsZero` mutate input via `Modp(x)`; callers may not expect in-place canonicalization. `InvSqrt` returns undefined `z` when non-residue (`isQR=false`), so caller must check boolean.
- **Study notes:** `Inv` and `InvSqrt` are hand-tuned addition chains (fixed square/mul schedule) for constant-structure exponentiation; worth verifying against RFC7748/Ed25519 formulas and test vectors.

### [sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp25519/fp_amd64.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp25519/fp_amd64.go)
- **Purpose:** amd64 binding layer selecting assembly implementations.
- **Important symbols/config:** Build tag `amd64 && !purego`; `hasBmi2Adx = cpu.X86.HasBMI2 && cpu.X86.HasADX`; `//go:noescape` asm declarations.
- **Dependencies:** `golang.org/x/sys/cpu` for runtime feature detection.
- **Integration role:** Maps generic function names (`add`, `mul`, etc.) to assembly entrypoints; `hasBmi2Adx` is consumed in asm dispatch.
- **Risks:** Runtime CPU feature exposure must be accurate under virtualization/container CPU masking, otherwise wrong path could be chosen.

### [sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp25519/fp_amd64.h](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp25519/fp_amd64.h)
- **Purpose:** Macro library for Go asm implementing limb ops, conditional ops, wide multiply/square, and reduction.
- **Important symbols/config:** `CHECK_BMI2ADX` dispatcher; `cselect`, `cswap`; `additionLeg/additionAdx`; `integerMul*`, `integerSqr*`; `reduceFromDouble*`; `addSub`.
- **Dependencies:** x86_64 instruction sets (baseline + BMI2/ADX variants), register/flag discipline assumed by caller.
- **Integration role:** Shared primitive building blocks used by `fp_amd64.s` function bodies.
- **Risks:** High audit complexity due to macroized flag-sensitive code; comments note `b!=0/1` is undefined for conditional ops; subtle carry/overflow bugs would be catastrophic for crypto correctness.
- **Study notes:** Repeated constant `38` is reduction identity (`2*19`) from modulus structure; key to understanding fold-back from 512-bit intermediates.

### [sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp25519/fp_amd64.s](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp25519/fp_amd64.s)
- **Purpose:** Concrete Go assembly entrypoints for field ops on amd64.
- **Important symbols/config:** `cmovAmd64`, `cswapAmd64`, `addAmd64`, `subAmd64`, `addsubAmd64`, `mulAmd64`, `sqrAmd64`, `modpAmd64`; runtime dispatch via `CHECK_BMI2ADX`.
- **Dependencies:** Includes `textflag.h` and `fp_amd64.h`; uses stack scratch (`$64`) for 512-bit intermediates in `mul/sqr`.
- **Integration role:** Performance-critical backend behind exported Go wrappers.
- **Risks:** Assembly correctness and constant-time properties are hard to validate; `modpAmd64` bit-255/carry logic is compact and sensitive to edge cases.
- **Study notes:** `modpAmd64` does canonicalization by clearing top bit, conditionally adding/subtracting `19`, and handling overflow modulo `2^255-19`.

### [sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp25519/fp_generic.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp25519/fp_generic.go)
- **Purpose:** Portable pure-Go implementation of all field primitives.
- **Important symbols/config:** `cmovGeneric/cswapGeneric` masked 64-bit lanes; `addGeneric/subGeneric` carry-borrow reduction using `38`; `mulGeneric/sqrGeneric` long arithmetic; `red64` fold-and-reduce helper; `modpGeneric` canonicalizer.
- **Dependencies:** `encoding/binary` (little-endian limb load/store), `math/bits` (constant-width arithmetic intrinsics).
- **Integration role:** Fallback backend for non-amd64 or `purego`, and a readable reference against asm behavior.
- **Risks:** Relies on exact carry/borrow choreography and limb ordering; any mismatch with asm path would cause cross-platform divergence.
- **Study notes:** `red64` is the core reduction routine: folds high limbs (`x4..x7`) with factor `38`, then final carry-conditioned correction.

### [sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp25519/fp_noasm.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/math/fp25519/fp_noasm.go)
- **Purpose:** Build-tag switch to generic backend when asm is unavailable or disabled.
- **Important symbols/config:** Build tag `!amd64 || purego`; thin forwarding of all primitives to `*Generic`.
- **Dependencies:** No extra imports; depends on `fp_generic.go` implementations.
- **Integration role:** Portability and deterministic pure-Go path for unsupported architectures, constrained environments, or testing.
- **Risks:** Performance degradation versus amd64 asm path; functional parity with asm must be preserved by tests.


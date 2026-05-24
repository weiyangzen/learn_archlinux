### `sources/base-system/glibc/math/auto-libm-test-out-exp10` (chunk `00002-of-00002`)

**Purpose**
- Auto-generated oracle/output spec for `exp10` libm conformance tests.
- Encodes expected results across floating-point formats and rounding modes, including exception/`errno` expectations.

**Important Symbols / Configuration in This Chunk**
- Operation key: `exp10 <input>`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags:
  - `inexact-ok`
  - `underflow` / `overflow`
  - `errno-erange` and `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure on that target/toolchain combo)
- Special-case labels present: `min`, `-min`, `min_subnorm`, `-min_subnorm`.

**Dependencies / Coupling**
- Consumed by glibc libm test harness output comparison logic.
- Coupled to IEEE-754 rounding behavior, target long-double format differences, and toolchain behavior (`libgcc` for `ibm128` paths).
- Implicit dependency on fenv/errno behavior validation in test runner.

**Integration Role**
- Acts as expected-results ground truth for regression testing of `exp10` near:
  - underflow boundaries (large negative inputs),
  - overflow boundaries (large positive inputs),
  - precision-sensitive normal-range values.
- Multi-arch baseline ensures architecture-specific numeric encodings are checked, not only scalar pass/fail.

**Risks / Fragility**
- `xfail:ibm128-libgcc` may mask true regressions if expectations become stale.
- Repeated near-duplicate blocks increase review difficulty and can hide accidental regeneration drift.
- Boundary lines (`...errno-erange` vs `...errno-erange-ok`) are semantically subtle and easy to misinterpret.
- Architecture-specific hex literals are brittle to backend/compiler changes.

**Study Notes**
- Treat each line as structured tuple:  
  `= exp10 <rounding> <format> <input> : <expected> : <flags>`
- This chunk is heavily boundary-focused:
  - underflow thresholds around `-0x1.343...p+12`,
  - overflow thresholds around `0x1.344135...p+12`.
- Mid-range vectors confirm correct directional rounding deltas (last-bit changes between downward/upward).

### File: `sources/base-system/glibc/math/auto-libm-test-out-pown` (CHUNK `ece8bf8ae26f-00002-of-00005`)

**Purpose**
- Auto-generated expected-output dataset for `pown` libm tests (power with integer exponent), covering many edge-value combinations.
- Encodes conformance expectations for result value, sign, rounding-direction behavior, floating exceptions, and `errno`.

**Important symbols / configuration visible in this chunk**
- Test operation lines: `pown <base> <exp>` followed by per-mode expectations.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats under test: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Outcome/status tags:
  - Numeric expected hex result or `plus_infty` / `minus_infty`.
  - Flags such as `inexact-ok`, `overflow`, `underflow`, `errno-erange`, and `*-ok` variants.
  - `xfail:ibm128-libgcc` for known failing behavior on IBM long-double/libgcc paths.

**Dependencies**
- Depends on glibc/libm test harness parsing this text format.
- Tied to architecture/compiler FP implementations (especially long double variants and `libgcc` helpers).
- Relies on IEEE-754 semantics plus glibc policy for exception/`errno` signaling.

**Integration role**
- Serves as golden reference for automated math regression tests.
- Validates cross-arch consistency and documents intentional per-format divergences.
- Protects behavior at extreme magnitudes (huge exponents, subnormals, overflow/underflow boundaries).

**Risks / maintenance concerns**
- Very brittle: tiny backend/rounding changes can invalidate many literal hex expectations.
- `xfail` entries can hide real regressions if not periodically revalidated.
- High duplication/volume makes manual review difficult and raises merge-conflict risk in regenerated outputs.
- Architecture-specific expectations may drift if toolchain/libgcc behavior changes.

**Study notes**
- Strong parity pattern: odd exponents preserve negative sign, even exponents yield positive.
- Negative exponents on tiny negative bases often overflow to infinities (reciprocal blow-up), with rounding-mode-dependent finite max fallback.
- Positive huge exponents on `-0.5` show underflow-to-zero/subnormal patterns and sign differences for odd vs even exponent.
- `ibm128` repeatedly differs at overflow boundaries, motivating targeted investigation of `ibm128-libgcc` paths.

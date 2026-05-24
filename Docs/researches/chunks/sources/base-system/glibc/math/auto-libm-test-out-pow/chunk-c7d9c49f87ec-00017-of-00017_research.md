## `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `00017/00017`)

### Purpose
This chunk is a generated **expected-results oracle** for glibc `pow` tests, not implementation code.  
It records reference outcomes for many `pow(base, exp)` cases across FP formats and rounding modes, including expected exception/errno behavior.

### Important symbols / configuration surfaced here
- Operation marker: `pow <base> <exp>` followed by per-target result lines.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP targets: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Outcome annotations:
  - accuracy/flags: `inexact-ok`
  - range events: `underflow`, `overflow`
  - errno expectations: `errno-erange`, `errno-erange-ok`
  - known expected failure tags: e.g. `xfail:ibm128-libgcc`.
- Value encodings include finite hex-floats and infinities (`plus_infty`, `minus_infty`).

### Dependencies inferred from the data format
- glibc libm test harness that can:
  - drive `pow` under all rounding modes,
  - compare per-format expected hex-float outputs,
  - validate floating exceptions and `errno`.
- Platform/compiler FP behavior (notably `ibm128` + `libgcc`) is explicitly accounted for.

### Integration role
- Acts as a regression contract for libm `pow` correctness and conformance.
- Covers cross-architecture/ABI floating semantics, especially differences in extended/quad formats.
- This tail chunk emphasizes edge behavior near:
  - `1 ± ulp` bases with integer exponents,
  - huge magnitudes near overflow/underflow boundaries,
  - negative base with odd integer exponent sign handling.

### Risks / fragility
- High brittleness to tiny rounding changes: one-ulp shifts will fail many lines.
- Environment sensitivity: architecture-specific long-double/quad behavior and libgcc interactions can diverge (`xfail` evidence).
- Exception/errno policy mismatches are as important as numeric mismatches.
- Large generated files are hard to review manually; accidental regeneration diffs can be noisy.

### Study notes
- Read each result line as:  
  `= pow <rounding> <format> <base> <exp> : <expected> : <status flags>`
- Distinguish `errno-erange` vs `errno-erange-ok`: the latter permits implementation variation already encoded by test policy.
- Focus triage on grouped case families in this chunk:
  - near-1 exponentiation ladders (`... 1..7`, `... -1..-7`),
  - overflow/underflow stress vectors,
  - signed overflow for negative odd exponents.

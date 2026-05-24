## `sources/base-system/glibc/math/auto-libm-test-out-fma` (chunk `d036e778f0d5-00004-of-00008`)

### Purpose
This chunk is generated reference output for `fma` conformance tests, not implementation code. It enumerates expected results/flags for extreme-value inputs across FP formats and rounding modes.

### Important symbols/configuration in this chunk
- Record pattern: `= fma <rounding> <format> <a> <b> <c> : <expected> : <status...>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered heavily here: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers: `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, `minus_infty`.
- Expected-failure tags: `xfail:ibm128-libgcc`.
- Scenario labels include `fma max -max -min missing-errno` and `fma -max max min missing-errno`.

### Dependencies
- Depends on IEEE-754 behavior (rounding-direction semantics and exception model).
- Depends on target floating ABI/layout differences (`intel96`, `m68k96`, `ibm128`, `binary128`).
- Depends on libgcc behavior for some `ibm128` cases (explicit xfails).
- Depends on errno policy checks for overflow (`ERANGE` expectations).

### Integration role
Acts as oracle data for glibc/libm automated testing: test runners compare runtime `fma` results and exception/errno behavior against these lines per architecture/format.

### Risks
- Very architecture- and toolchain-sensitive; small backend changes can invalidate many lines.
- `xfail` entries can become stale (bug fixed but expectation left as xfail, or vice versa).
- `missing-errno` scenarios show fragile errno behavior that may regress silently across ports.
- Large generated files are hard to review manually and prone to noisy diffs.

### Study notes
- This chunk is dominated by overflow-boundary stress tests: operands near max finite values (e.g., exponents around `+16380`) combined with tiny addends (`p-128`, `p-1024`, `p-16384`, `p-972`).
- Repeated tuples across rounding modes/formats expose where only low bits, infinity direction, or errno expectations differ.
- `ibm128` behavior diverges frequently from `binary128` in overflow handling, reflected by many `xfail:ibm128-libgcc` lines.

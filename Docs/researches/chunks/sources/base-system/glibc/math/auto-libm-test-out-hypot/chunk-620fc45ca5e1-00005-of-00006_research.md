## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-hypot` (chunk-620fc45ca5e1-00005-of-00006)

- **Purpose**
  - This chunk is generated oracle data for `hypot` math tests: expected outputs across floating types, rounding modes, and exception/errno behavior.
  - It encodes correctness not just of numeric result, but IEEE-754 side effects (`inexact`, `overflow`, `underflow`) and `errno` expectations.

- **Important symbols/configuration observed**
  - Test line pattern: `= hypot <rounding> <format> <x> <y> : <expected> : <status-flags>`.
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats covered heavily: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers: `inexact-ok`, `underflow`, `underflow-ok`, `overflow`, `errno-erange`, `errno-erange-ok`.
  - Known expected-failure tag appears: `xfail:ibm128-libgcc`.

- **Dependencies**
  - Depends on glibc/libm auto-test harness parsing this text format.
  - Depends on platform FP environment behavior (rounding mode control and exception signaling).
  - Depends on ABI/type implementations for extended/quad formats, including IBM long-double/libgcc paths.

- **Integration role**
  - Serves as a golden-output artifact for regression testing `hypot`.
  - Cross-checks architecture-specific long-double behavior and catches mismatches in boundary handling.
  - Validates symmetry/sign-insensitivity and scaling behavior for huge/small mixed-magnitude arguments.

- **Risk notes**
  - Strong platform sensitivity: extended formats (`intel96`, `m68k96`, `ibm128`) can diverge by toolchain/runtime.
  - `xfail:ibm128-libgcc` indicates accepted known defects; can hide regressions if overused.
  - Boundary-heavy cases (max finite neighbors, subnormals, near-underflow) are fragile under backend/compiler changes.
  - Chunk is partial: begins mid-stream and ends abruptly, so full-case grouping/context is not visible here.

- **Study notes**
  - This chunk focuses on extreme-value regimes:
  - Near-overflow inputs (`~2^1020`, `~2^16380`) and mixed large/small operands.
  - Deep subnormal and minimum-normal combinations (`min`, `min_subnorm`, signed variants, zeros).
  - Repeated sign-permutation checks (`0`, `-min`, `-min_subnorm`) confirm absolute-value semantics of `hypot`.
  - Useful for understanding glibc policy on when `ERANGE` is required vs optional (`errno-erange` vs `errno-erange-ok`).

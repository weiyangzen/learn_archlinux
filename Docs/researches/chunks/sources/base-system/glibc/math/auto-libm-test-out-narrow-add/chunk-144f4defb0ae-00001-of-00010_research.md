### `sources/base-system/glibc/math/auto-libm-test-out-narrow-add` (chunk `00001/00010`)

- **Purpose**
  - Auto-generated expected-output corpus for glibc/libm `add` tests, focused on “narrow” behavior across result formats, rounding modes, and edge operands.

- **What this chunk contains**
  - Test groups like `add 0 -0`, `add max max`, `add max -max`, `add -max max`.
  - Per-case result lines for rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Per-case result lines across FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status/exception annotations: `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, `xfail:ibm128-libgcc`.

- **Important symbols/configuration**
  - `arg_fmt(...)` encodes operand format metadata used by the generator/harness.
  - Special outputs: `plus_infty`, `minus_infty`, signed zero (`0x0p+0` vs `-0x0p+0`).
  - `xfail:ibm128-libgcc` marks known expected failures for specific backend/toolchain behavior.

- **Dependencies and assumptions**
  - Depends on IEEE-754 rounding semantics and exception behavior.
  - Depends on platform/toolchain support for extended formats (`intel96`, `m68k96`, `ibm128`, `binary128`).
  - Coupled to libm test harness parsing and errno policy checks.

- **Integration role**
  - Acts as a golden-output reference consumed by automated math regression tests.
  - Validates cross-format narrowing/casting effects, overflow handling, signed-zero rules, and rounding-mode correctness.

- **Risks / fragility**
  - Highly platform-sensitive: extended-precision formats and libgcc/libc variants can diverge.
  - `errno-erange` vs `errno-erange-ok` distinctions are easy to regress when errno policy changes.
  - Very large generated file; manual review is error-prone and diffs are noisy.
  - `xfail` expectations can become stale (real fix still hidden behind expected-fail mask).

- **Study notes**
  - Read each case as: `operation header` -> `matrix of mode × format` -> `value + flags`.
  - This chunk emphasizes corner cases: signed-zero cancellation and near/max-magnitude overflow boundaries.
  - Pattern to verify quickly: downward often prefers finite/negative-zero boundaries; upward tends to hit `plus_infty` first on overflow.

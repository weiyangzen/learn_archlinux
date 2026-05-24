# Research: sources/base-system/glibc/math/auto-libm-test-out-cexp

Source group: `group-002439-76b17ec52460`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/math/auto-libm-test-out-cexp`

**Purpose**
- Generated expected-results/output dataset for glibc `libm` testing of complex exponential `cexp`.
- Encodes correctness expectations across rounding modes, floating formats, edge ranges, and exception behavior.

**Important Symbols / Configuration**
- Function under test: `cexp`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers: `inexact-ok`, `overflow`, `underflow`, `errno-erange-ok`, `plus_infty`, `minus_infty`, `xfail:ibm128-libgcc`.
- Case structure: each case header (`cexp <real> <imag>`) followed by per-mode/per-format expected real+imag outputs.

**Dependencies**
- glibc libm test harness/parser for `auto-libm-test-out-*` files.
- Platform/compiler floating-point behavior (including long double variants).
- `libgcc` behavior for `ibm128` paths (explicitly noted via `xfail` lines).

**Integration Role**
- Acts as a regression oracle for `cexp` in glibc math validation.
- Verifies both numeric results and FP/errno side effects for normal, subnormal, overflow/underflow, and signed-zero scenarios.
- Supports cross-architecture consistency checks by pinning expected outputs per FP format and rounding mode.

**Risks**
- `xfail` entries (notably `ibm128-libgcc`) can hide persistent correctness gaps.
- Very large golden file is hard to review manually; accidental drift or parser breakage is easy to miss.
- Architecture-specific expectations increase maintenance burden when toolchains or FP backends change.
- Subnormal/underflow edge checks are especially sensitive to implementation details and may be brittle across environments.

**Study Notes**
- This file is data, not algorithmic implementation; pair it with the `cexp` implementation and test driver for full understanding.
- The most informative clusters are:
  - Signed-zero behavior (`0/-0` combinations).
  - Huge imaginary arguments (argument reduction stress).
  - Extreme real parts (overflow/underflow and `errno` behavior).
  - Min/subnormal imaginary inputs (rounding + tiny imaginary-part propagation).
- Reading pattern: case header defines input, each `=` line defines expected output and accepted exception semantics for one mode/format combination.


### `sources/base-system/glibc/math/auto-libm-test-out-tgamma` (chunk `c3241c913ca1-00005-of-00010`)

**Purpose**
- Auto-generated expected-output corpus for `tgamma` libm conformance tests.
- This chunk is mostly edge/pole behavior: values near `+1`, near negative integers (`-1`, `-2`, …), and very large-magnitude negative inputs where results underflow.

**Important symbols / configuration in this chunk**
- Record format:  
  `= tgamma <rounding> <fp-format> <input-hex> : <expected-hex> : <status-tags>`
- Rounding modes exercised: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats exercised: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags include: `inexact-ok`, `underflow`, `errno-erange-ok`, and expected failures like `xfail:ibm128-libgcc`.

**Dependencies**
- glibc libm `tgamma` implementation and per-type entry points.
- Floating-point environment/rounding control and exception/errno reporting.
- Test harness that parses this file and compares per-format/per-rounding outputs.
- Target ABI details for long double variants (`intel96`, `m68k96`, `ibm128`, `binary128`).

**Integration role**
- Acts as an oracle file in the libm regression suite: verifies numerical result bits and error/exception policy, not just approximate value.
- Cross-architecture consistency is encoded explicitly, including known platform exceptions (`xfail` cases).

**Risks / review points**
- Highly brittle to legitimate algorithm/toolchain changes: tiny last-bit differences can fail tests.
- Known divergence for `ibm128` (`xfail:ibm128-libgcc`) is a maintenance hotspot.
- Underflow/zero-vs-subnormal boundaries are sensitive to rounding mode and implementation details.
- Chunk is a partial view (starts/ends mid-stream), so local continuity/context can be incomplete.

**Study notes**
- Observed pattern: near negative integer poles, magnitude blows up and sign alternates by interval (consistent with gamma pole behavior).
- Far negative inputs in this chunk drive `binary32`/`binary64` into underflow territory, with mode-dependent zero/min-subnormal expectations.
- Useful for understanding how glibc tests combine numeric correctness with C/POSIX error semantics (`ERANGE`, underflow, inexact).

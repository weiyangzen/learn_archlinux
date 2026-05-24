## CHUNK Research Notes — `sources/base-system/glibc/math/auto-libm-test-out-jn` (bytes `0-262144`)

- **Purpose**
  - Generated expected-results dataset for glibc `libm` testing of `jn` (Bessel function of the first kind, integer order).
  - Encodes reference outputs plus floating-point exception/errno expectations across many argument classes.

- **Important symbols / configuration visible in this chunk**
  - Test case header format: `jn <n> <x>`.
  - Per-result line format: `= jn <rounding> <format> <n> <xhex> : <resulthex> : <status-flags>`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Floating formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations include: `inexact-ok`, `underflow`, `underflow-ok`, `errno-erange`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.

- **Dependencies implied**
  - glibc `libm` test harness and `jn` implementations for all enabled FP formats.
  - Floating-point environment control (rounding mode changes and exception behavior).
  - Platform/compiler runtime behavior for `ibm128` (notably `libgcc`-related expected failures).

- **Integration role**
  - Acts as oracle data for regression testing: runtime `jn` outputs are compared against these hex expectations per mode/format.
  - Validates numerical value, rounding-direction sensitivity, underflow handling, and errno policy consistency across architectures.

- **Risks / maintenance concerns**
  - File is large and machine-generated; manual edits are high-risk and hard to review.
  - Platform-conditional `xfail` entries (`ibm128-libgcc`) can mask real regressions if conditions drift.
  - Cross-format differences are subtle; small toolchain/ABI changes can produce widespread diffs.
  - This chunk is truncated (part `1/2`), so full-case completeness cannot be judged from this slice alone.

- **Study notes from observed patterns**
  - Mathematical invariants are reflected:
    - `jn 0 0 -> 1`, `jn 1 0 -> 0`.
    - Sign symmetry behavior is visible for positive/negative `x` and for negative orders.
  - Near-zero and subnormal inputs heavily exercise underflow/errno behavior, especially for higher order (`n=10`).
  - Large-argument cases (e.g., powers near max exponent ranges) test asymptotic/stability paths.
  - Dense probes around `x ≈ 2.4048255576957729` (a known Bessel-related landmark) stress precision boundaries and rounding transitions across formats.

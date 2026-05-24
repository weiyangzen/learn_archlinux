## `sources/base-system/glibc/math/auto-libm-test-out-tgamma` (chunk `c3241c913ca1-00007-of-00010`)

- **Purpose**
  - This chunk is machine-generated reference output for `tgamma` libm tests.  
  - It records expected results for many inputs under multiple FP formats and rounding modes, including expected exception/errno behavior.

- **Important symbols/configuration visible in chunk**
  - Function under test: `tgamma`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Status annotations: `inexact-ok`, `underflow`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
  - Case structure pattern: an input marker line (`tgamma <hex-float>`) followed by per-format/per-rounding expected outputs.

- **Dependencies**
  - Depends on glibc/libm test harness behavior for FP environment control and errno checking.
  - Depends on target-specific long-double implementations (`intel96`, `m68k96`, `ibm128`) and compiler/runtime behavior (explicit `ibm128-libgcc` xfails).
  - Uses hexadecimal floating constants and exact rounding-sensitive expected values.

- **Integration role**
  - Acts as an oracle dataset for regression testing `tgamma` correctness and IEEE/errno conformance across architectures.
  - Captures cross-platform divergences explicitly (notably `ibm128` xfail entries), enabling controlled CI expectations.

- **Risks / maintenance concerns**
  - Highly brittle to tiny algorithm/rounding changes (many last-bit differences by mode).
  - Architecture/runtime drift can cause churn, especially around `ibm128` and subnormal/underflow boundaries.
  - Near-pole cases (negative integers and neighbors) are numerically sensitive; false regressions are easy without strict environment control.
  - Chunk is truncated mid-line at end (`underflow e...`), so this is not a complete local view.

- **Study notes**
  - Strong focus on neighborhoods of poles at negative integers (`-1`, `-2`, ..., large-magnitude negatives), with huge magnitude swings and sign alternation.
  - Clear rounding-mode effects: same input yields adjacent representable values across `downward`/`upward`.
  - Underflow behavior is heavily exercised at large negative arguments, including cases where rounding direction changes zero vs smallest subnormal expectation.
  - Positive near-1 region is also covered, showing precise ulp-level behavior around `Γ(1)=1`.

# Research: sources/base-system/glibc/math/auto-libm-test-out-asinpi

Source group: `group-002434-55ac4a9d2ae6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/math/auto-libm-test-out-asinpi`

**Purpose**
- Auto-generated expected-results dataset for `asinpi` (`asin(x)/pi`) in glibc/libm tests.
- Captures exact per-format outputs plus FP exception/errno expectations under multiple rounding modes.

**Important symbols/configuration in this file**
- Test case headers: `asinpi <input>`.
- Result records: `= asinpi <rounding> <format> <input> : <expected> : <status-flags>`.
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers include: `inexact-ok`, `underflow`, `errno-erange`, and known expected failures like `xfail:ibm128-libgcc`.

**Dependencies**
- Depends on glibc libm test harness/parser conventions for these output lines.
- Depends on target FP ABI/implementation details (80-bit variants, IEEE quad, IBM long double).
- Uses platform/runtime FP behavior contracts (rounding mode semantics, underflow signaling, errno behavior).

**Integration role**
- Acts as a golden-reference artifact for regression testing `asinpi` across architectures and long-double variants.
- Verifies edge behavior near:
  - exact points (`0`, `-0`, `±0.5`, `±1`)
  - near-domain boundaries (`< 1` hex-neighbors)
  - tiny/subnormal/min values (`min`, `min_subnorm`, extreme exponents)
  - sign/rounding-sensitive cases.

**Risks / fragility**
- Highly platform-sensitive: small toolchain/libgcc/ABI changes can shift last-bit expectations.
- `ibm128` has explicit `xfail` entries; if toolchain behavior changes, expected-failure bookkeeping can become stale.
- Underflow/errno expectations are easy to regress and noisy across environments.
- Large generated file is difficult to review manually; accidental edits are hard to detect.

**Study notes**
- `asinpi(±1)=±0x8p-4` (±0.5) and signed-zero preservation are core invariants.
- Many clustered near-equal inputs are intentional tie/ULP probes for rounding-mode correctness.
- Underflow sections (`min`, `min_subnorm`, very tiny exponents) are key for diagnosing FP-exception/errno mismatches.
- If failures appear, first isolate by format + rounding mode, then compare whether mismatch is value ULP drift vs flag/errno drift.


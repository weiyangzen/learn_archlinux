## `sources/base-system/glibc/math/auto-libm-test-out-fma` (chunk 8/8)

### Purpose
This chunk is the tail of a generated expected-output corpus for `fma` libm tests. It encodes oracle results for many hard IEEE-754 edge cases, mainly around rounding, subnormals, overflow/underflow, and errno/exception behavior.

### Important symbols / format cues
- Test case header lines: `fma <a> <b> <c> [missing-errno]`.
- Expected-result lines start with `= fma <rounding-mode> <format> ... : <result> : <flags>`.
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered in this chunk: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tokens seen: `inexact`, `underflow`, `underflow:before-rounding`, `overflow`, `errno-erange`, `errno-erange-ok`, `missing-errno`, `plus_infty`, `minus_infty`.

### Dependencies
- Depends on glibc’s libm test harness/parser that understands this line grammar and compares per-format/per-rounding expectations.
- Depends on platform/libc floating-point environment behavior (`fenv` flags, errno policy) and format availability (e.g., extended precision variants).

### Integration role
- Acts as a golden-results artifact for regression testing `fma`.
- Validates cross-format consistency and intentional differences (e.g., one rounding mode overflows while others stay finite; before-vs-after-rounding underflow classification).
- Provides architecture-sensitive expectations (notably `intel96`/`m68k96` vs IEEE binary formats).

### Risks / fragility
- Extremely strict textual expectations make tests sensitive to tiny backend/runtime changes.
- `missing-errno` and `errno-erange-ok` indicate nuanced policy handling; mismatches can be toolchain- or platform-specific.
- Underflow classification (`underflow` vs `underflow:before-rounding`) is a known portability pain point.
- Mixed-format expected outputs increase maintenance burden and can hide whether failures are algorithmic vs environment/configuration issues.

### Study notes
- This chunk heavily stresses:
  - Minimum-subnormal regions (e.g., `p-16494`) and cancellation near subnormal boundaries.
  - Near-maximum finite magnitudes with sign combinations that flip overflow behavior by rounding mode.
  - Cross-format ULP-difference fingerprints (same operation, different final hex across formats/modes).
- For debugging failures, first bucket by:
  1. format,
  2. rounding mode,
  3. flag/errno mismatch vs numeric mismatch,
  then isolate whether the issue is computation, rounding, or exception-reporting policy.

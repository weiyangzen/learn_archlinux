### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-tgamma` (chunk `...00010-of-00010`)

**Purpose**
- This chunk is machine-generated expected-output data for `tgamma` libm tests.
- It records per-input expected results across rounding modes and floating formats, including exception/errno expectations.

**Important symbols/configuration seen**
- Function under test: `tgamma`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations: `inexact-ok`, `underflow`, `errno-erange`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
- Data structure pattern:
  - Header line: `tgamma <input>`
  - Followed by expected outputs per mode/type pair.

**Dependencies and integration role**
- Depends on glibc/libm test harness conventions and platform-specific long-double/quad behavior.
- `xfail:ibm128-libgcc` indicates known toolchain-specific divergence, integrated as expected-failure policy rather than hard failure.
- Serves as a golden-output artifact consumed by automated math regression tests, not algorithm implementation code.

**Risks / fragility**
- High sensitivity to compiler/libgcc/architecture FP semantics; tiny ULP shifts can cause diffs.
- Signed zero/subnormal boundaries and underflow+errno behavior are especially brittle across targets.
- `ibm128` conditional expectations can mask real regressions if xfail scope is too broad.

**Study notes**
- This tail chunk emphasizes:
  - Very negative arguments causing tiny magnitudes/underflow behavior.
  - Cross-mode differences where `upward` returns minimal subnormal while other modes round to `0`.
  - Values near poles/non-integers on negative axis where sign/magnitude flips and rounding deltas are visible.
- For validation/debugging, treat this file as reference truth tables and correlate failures by tuple:
  - `(input, rounding mode, FP format, flags/errno expectations)`.

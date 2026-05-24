### `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk `22930a98ad9b-00017-of-00020`)

**Purpose**
- This chunk is generated **golden-output data** for glibc `libm` testing of `cacos` (complex arccos), not implementation code.
- It enumerates expected results for many edge and near-edge inputs, per rounding mode and FP format.

**Important symbols/configuration in this chunk**
- Function under test: `cacos`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
- Record shape is consistent:  
  `= cacos <rounding> <format> <re> <im> : <out_re> <out_im> : <flags>`
- Scenario headers like `cacos <re> <im>` mark grouped test vectors.

**Dependencies and integration role**
- Depends on glibc’s libm test generator/harness conventions (format names, rounding labels, flag expectations).
- Acts as expected-output input to regression tests; runtime test drivers compare computed `cacos` outputs against these lines.
- Integrates architecture-specific long-double behavior (`intel96`, `m68k96`, `ibm128`) into one canonical dataset.

**What this chunk specifically covers**
- Heavy focus on boundary-sensitive inputs:
  - real part near `±1` (`0xf.fffffp-4`, `0xf.ffffffffffff8p-4`, `0xf.fffffffffffffffp-4`, etc.)
  - tiny imaginary parts (`±0x8p-152`, `±0xf.8p-1028`, `±0x1p-105`)
  - signed-zero combinations (`±0x0p+0` in real/imag parts)
  - moderate imag inputs around `±0.5` with tiny real perturbations
- Cross-checks symmetry/sign behavior by pairing `+im`/`-im` and `+0`/`-0` cases.
- Includes underflow/errno expectations mainly in some `ibm128` cases.

**Risks / maintenance concerns**
- Very high sensitivity to:
  - rounding-mode handling
  - long-double ABI/format differences
  - errno/underflow policy differences across platforms
- File is mechanically generated and massive; manual edits are error-prone.
- This chunk is partial and ends mid-record (`... tonearest ibm128 0xf.8p-1028 0x8p`), so analysis must avoid assumptions beyond visible lines.

**Study notes**
- Useful invariants to verify while reading neighboring chunks:
  - Imaginary sign generally flips with input imaginary sign in conjugate-like pairs.
  - Near `x=1`, real output tends toward `0`; near `x=-1`, real output tends toward `π`.
  - Signed-zero handling is explicitly tested and preserved in outputs.
- If debugging failures, first localize by `(format, rounding mode, near-±1 cases)` since most fragile mismatches appear there.

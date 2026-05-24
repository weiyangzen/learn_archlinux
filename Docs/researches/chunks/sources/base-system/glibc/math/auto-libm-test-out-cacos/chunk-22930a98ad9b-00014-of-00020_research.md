## `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk `22930a98ad9b-00014-of-00020`)

**Purpose**
- This chunk is auto-generated expected-output data for `cacos` (complex arccos) tests in glibc `libm`.
- It records per-case reference results across floating-point formats and rounding modes, including expected exception/errno behavior.

**Important symbols/configuration visible**
- Function under test: `cacos`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Case/result schema appears as:
  - header-like input lines such as `cacos <real> <imag>`
  - expectation lines `= cacos <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Status flags include `inexact-ok`, `underflow`, and `errno-erange-ok`.

**Dependencies and assumptions**
- Depends on IEEE-754 behavior, fenv rounding control, and target-specific long-double formats.
- Coupled to glibc’s libm test harness/parser and errno/FP exception reporting rules.

**Integration role**
- Serves as a golden baseline for regression checks of complex `acos` correctness and numerics stability across architectures.
- Encodes ulp-level differences by rounding mode and type, preventing silent drift in math implementations.

**Observed numerical themes in this chunk**
- Heavy focus on edge regions: near `0`, near `±1`, subnormals, signed zero (`±0`), and tiny imaginary perturbations.
- Conjugation/sign behavior is exercised via mirrored `+imag`/`-imag` inputs.
- Endpoint behavior around `x=±1` shows tiny output components and frequent `inexact`; some formats also expect underflow+`ERANGE`.

**Risks / gotchas**
- Not human-maintainable by hand; accidental edits are hard to review and can invalidate many tests.
- Architecture-specific expectations (`intel96`/`m68k96`/`ibm128`) are easy to misinterpret as bugs if platform format differences are ignored.
- Signed-zero and rounding-mode sensitivity means parser/normalization changes can create false regressions.
- This is a partial chunk; conclusions should be merged with other chunks before making global claims.

## `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk `00009/00020`)

### Purpose
This chunk is generated oracle data for `casin` (complex arc-sine) tests in glibc/libm. It records expected outputs and floating-point status behavior for many edge-case inputs.

### Important symbols / configuration seen
- Record shape:  
  `= casin <rounding-mode> <fp-format> <real-in> <imag-in> : <real-out> <imag-out> : <status-tags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags repeatedly used:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - expected failures like `xfail:ibm128-libgcc`.

### Dependencies and coupling
- Depends on the libm test harness format and parser.
- Coupled to target FP ABI variants (`long double` format differences).
- Coupled to runtime/compiler math behavior (notably `ibm128` + `libgcc` xfails).

### Integration role
- Acts as baseline expected output for regression checks of `casin`.
- Validates not just numeric result, but also rounding-direction sensitivity, signed zero behavior, exception/errno behavior, and format-specific differences.

### Risks / fragility
- Highly platform-sensitive: tiny ULP/last-bit deltas across formats and rounding modes can break tests.
- `xfail:ibm128-libgcc` indicates known unresolved behavior; risk of masking real regressions in that lane.
- Heavy emphasis on subnormal/tiny-imaginary inputs means environment changes (FENV handling, errno policy) can cause widespread failures.
- Large generated text is hard to review manually; accidental oracle drift is possible.

### Study notes
- This chunk focuses on branch-boundary neighborhoods around real part `±1` with very small imaginary parts (`±0`, subnormal magnitudes, extreme tiny exponents).
- It explicitly checks sign-preservation of zero in outputs and directional rounding effects in both real/imag components.
- The repeated symmetry of `+/-` input pairs helps verify odd/even-like consistency properties of complex `asin` implementation across formats.

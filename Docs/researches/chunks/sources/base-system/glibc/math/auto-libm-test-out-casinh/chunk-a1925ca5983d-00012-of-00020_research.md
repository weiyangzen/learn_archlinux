### CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (bytes `2883584-3145728`)

**Purpose**
- This chunk is expected-output data for `casinh` tests in glibc’s auto-generated libm test corpus.
- It records reference results across FP formats, rounding modes, and exception/errno expectations.

**Important symbols / configuration observed**
- Test target: `casinh` (complex inverse hyperbolic sine).
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP ABI/format variants: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers include:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
- Record shape is consistent:
  - `= casinh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`

**Dependencies / assumptions**
- Depends on architecture-specific floating-point format behavior and rounding control (`fenv`-style mode switching).
- Depends on libc/libm errno + exception policy for tiny/subnormal results.
- As data, not code, it is consumed by test comparison tooling rather than compiled.

**Integration role**
- Serves as oracle data for regression validation of `casinh` correctness and conformance.
- Cross-format entries ensure one function implementation strategy remains correct under multiple ABI floating-point models.

**Notable patterns in this chunk**
- Heavy coverage around sensitive regions:
  - Real part near `±1`, `±0.5`, `±(1-ulp)` style values.
  - Imaginary part at `±0`, tiny subnormals (`0x8p-152`, `0xf.8p-1028`), and sign-variant pairs.
- Signed-zero propagation is explicitly exercised (`0.0`, `-0.0` in both components).
- Symmetry/sign behavior is checked by mirrored positive/negative input grids.
- Underflow+`ERANGE` expectations appear primarily for very small imaginary/real components, especially in `binary32`, `binary64`, and `ibm128` cases.

**Risks / review cautions**
- This is a partial chunk; context boundaries can cut test groups mid-block (chunk ends mid-record), so parsing must tolerate incomplete tail lines.
- High redundancy means manual diffing is error-prone; machine parsing is preferable.
- `ibm128` entries frequently include `errno-erange-ok`; platform policy drift could trigger widespread failures if runtime semantics change.

**Study notes**
- For downstream tooling, key fields to normalize are: function, rounding mode, format, inputs, outputs, and flags.
- A good first pass is grouping by `(input pair, format)` to inspect rounding deltas between the four modes.
- Another useful pass is filtering all `underflow` cases to map expected errno behavior by format.

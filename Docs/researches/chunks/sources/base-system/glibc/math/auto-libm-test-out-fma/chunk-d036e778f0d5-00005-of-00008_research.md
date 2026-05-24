### `sources/base-system/glibc/math/auto-libm-test-out-fma` (chunk `d036e778f0d5-00005-of-00008`)

**Purpose**
- This chunk is machine-generated expected-output data for `fma` conformance tests in glibc `libm`.
- It focuses on extreme-magnitude operands and checks IEEE-754 behavior for overflow, inexact, rounding-direction differences, and errno handling.

**Important symbols / configuration visible in chunk**
- Test record pattern: `= fma <rounding> <format> <a> <b> <c> : <result> : <flags...>`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Result/status tokens: `plus_infty`, `minus_infty`, `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, `missing-errno`.
- Expected-failure annotation appears repeatedly for IBM long double path: `xfail:ibm128-libgcc`.
- Named scenario markers present, e.g. `fma -max max -min missing-errno`, `fma -max -max min missing-errno`.

**Dependencies and assumptions**
- Depends on platform-specific long-double implementations and toolchain math runtime behavior (notably `ibm128` + `libgcc` mismatch cases).
- Depends on floating-point environment control (rounding mode + exception status) and libc errno semantics.
- Uses hexadecimal floating literals at boundary exponents (e.g., near `+16380`, `+2044`, very small addends like `0x2p-16384`, `0x8p-972`).

**Integration role**
- Serves as a golden-output oracle consumed by glibc math test harnesses.
- Encodes per-format/per-rounding expected outcomes so regressions in `fma` implementation, exception signaling, or errno propagation are caught.

**Risks / maintenance concerns**
- Highly sensitive to ABI/compiler/runtime differences; expected outputs may drift across architectures or libgcc variants.
- `missing-errno` scenario labels indicate fragile errno expectations in overflow-edge cases.
- Dense generated text is hard to review manually; accidental edits are difficult to detect semantically.

**Study notes**
- This chunk is dominated by sign-combination overflow matrices (`-max * +max + tiny`, `-max * -max + tiny`, etc.).
- Clear pattern: directed rounding changes finite-saturation vs infinity expectations near overflow boundaries.
- IBM128 lines explicitly document known divergences, useful when triaging platform-specific CI failures.

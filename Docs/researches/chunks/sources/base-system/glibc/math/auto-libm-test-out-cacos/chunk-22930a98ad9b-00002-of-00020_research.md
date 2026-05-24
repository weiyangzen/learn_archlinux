### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk `22930a98ad9b-00002-of-00020`)

**Purpose**
- This chunk is an auto-generated numeric oracle for `cacos` (complex arc-cosine) in glibc/libm tests.
- It records expected outputs and floating-point exception expectations for many input pairs, formats, and rounding modes.

**Important Symbols / Configuration Seen**
- Test record pattern:  
  `= cacos <rounding> <format> <x_re> <x_im> : <y_re> <y_im> : <status flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations: `inexact-ok`, `underflow`, `errno-erange-ok`, and occasional `xfail:ibm128-libgcc`.

**Dependencies / Coupling**
- Depends on glibc libm test harness semantics for rounding-mode control and per-format comparison.
- Depends on architecture-specific long double / quad variants (`intel96`, `m68k96`, `ibm128`) and their runtime behavior.

**Integration Role**
- Acts as expected-result data for regression testing `cacos` correctness and exception behavior.
- Encodes cross-platform tolerances/expectations directly in golden-output form, including known expected failures.

**Notable Behaviors in This Chunk**
- Heavy coverage of sign/near-zero/subnormal boundaries (`±0`, very tiny values like `0x8p-152`, `0x4p-1076`, `0xf.8p-16388`).
- Consistent branch-cut/sign behavior checks via mirrored positive/negative imaginary inputs.
- For inputs near real values beyond `|x|>1` (e.g., `±1.5`), expected tiny real parts and nonzero imaginary parts include underflow/errno expectations in some formats.
- Rounding-mode-dependent ULP differences are explicitly enumerated.

**Risks / Maintenance Concerns**
- Very brittle to implementation or toolchain changes; tiny ULP shifts can produce large diff noise.
- Format-specific `xfail` markers (notably `ibm128-libgcc`) can hide regressions if not periodically revalidated.
- Large generated files are hard to review manually; accidental regeneration with changed settings can mask real behavior changes.

**Study Notes**
- Treat this as data, not algorithm source; pair it with the `cacos` implementation and test generator scripts for root-cause analysis.
- When debugging failures, first isolate by `(format, rounding mode, sign of imag input)` since those dimensions drive most divergences here.


### CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-cacos` (partial)

- **Purpose**
  - This chunk is auto-generated **expected-output data** for `cacos` (complex arc-cosine) in glibc libm testing.
  - It records exact hex results and status expectations across many FP formats and rounding modes.

- **Important symbols / configuration visible**
  - Function under test: `cacos`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations: `inexact-ok`, `underflow`, `errno-erange-ok`.
  - Record pattern:
    - Case header like `cacos <real> <imag>`.
    - Expected lines like `= cacos <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`.

- **Dependencies**
  - Depends on glibc’s libm test harness/parser for this output format.
  - Depends on platform FP behavior (rounding-mode support, long-double format family, exception/errno semantics).
  - Tied to architecture-specific representations (`intel96` vs `m68k96`, IEEE quad vs IBM long double).

- **Integration role**
  - Acts as a regression oracle for cross-architecture/libm validation.
  - Verifies numerically sensitive areas: near signed zero, subnormals (`0x8p-152`, `0x4p-1076`), tiny imaginary parts, and values near `±1`.
  - Confirms both value bits and floating-point side effects (inexact/underflow/errno behavior).

- **Risks / maintenance concerns**
  - Extremely brittle to last-bit changes; small algorithm/toolchain shifts can cause broad diffs.
  - Architecture-specific errno/underflow expectations may fail if FE/errno policy changes.
  - Manual editing risk is high due to scale/repetition; file should remain generator-owned.
  - This is a partial chunk ending mid-stream, so full-case grouping context is incomplete here.

- **Study notes**
  - Track by case header first, then compare per `(rounding, format)` matrix.
  - Use key anchors:
    - `0x1.921fb...` patterns (near `pi/2` real-part behavior).
    - Imaginary outputs around `±0xe.1a1b...p-4` for near-unit inputs.
    - Presence/absence of `underflow errno-erange-ok` as behavior signals.
  - For debugging failures, prioritize one format+rounding lane at a time (e.g., `binary64/tonearest`) before cross-format comparison.

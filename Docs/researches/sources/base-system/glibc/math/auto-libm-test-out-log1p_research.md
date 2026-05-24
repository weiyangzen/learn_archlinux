# Research: sources/base-system/glibc/math/auto-libm-test-out-log1p

Source group: `group-002450-92d185e21a8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/math/auto-libm-test-out-log1p`

- **Purpose**
  - Generated oracle/output log for glibc `log1p` (`log(1+x)`) math tests.
  - Encodes expected results across rounding modes, FP formats, extreme values, and tricky tie cases.

- **Important symbols / configuration encoded in the log**
  - Record shape: `= log1p <rounding> <format> <input> : <expected> : <status-flags>`.
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status/expectation flags include:
    - `inexact-ok`
    - `underflow` / `underflow-ok`
    - `errno-erange-ok`
    - `xfail:ibm128-libgcc` (known expected failure path)

- **Dependencies implied**
  - glibc libm test harness and per-format `log1p` implementations.
  - FP environment control (rounding mode switching + exception/errno checks).
  - Architecture/toolchain-specific long-double/quad behavior (notably `ibm128` and `libgcc` interactions).

- **Integration role**
  - Acts as a high-precision regression baseline for libm correctness.
  - Verifies not just numeric value, but IEEE-754 behavior: sign of zero, directed rounding, subnormal/underflow handling, and errno semantics.
  - Supports cross-arch consistency checks while allowing explicit expected divergences (`xfail`).

- **Key behavioral coverage visible**
  - Exact/signed-zero behavior: `log1p(0)=+0`, `log1p(-0)=-0`.
  - Near-zero linear regime (`log1p(x) ~ x`) with one-ULP-sensitive rounding differences.
  - Boundary tests around min/max normals and subnormals (`min`, `min_subnorm`, `-min`, `-min_subnorm`).
  - Very large/small exponents (e.g., `0x1p-10000`, `0x1p+1000`, max-like inputs).
  - Hard-to-round hexadecimal constants likely selected for worst-case rounding transitions.

- **Risks / maintenance concerns**
  - **Brittleness across toolchains/ABIs**: tiny last-bit differences can flip pass/fail.
  - **Known xfail drift risk**: `ibm128-libgcc` expectations can become stale after toolchain updates.
  - **High manual-edit risk**: file is large and machine-generated; hand edits are error-prone.
  - **Platform-policy coupling**: underflow/errno expectations may vary with runtime/compiler FP handling choices.

- **Study notes**
  - Treat this as a **golden output artifact**, not hand-authored algorithm logic.
  - When debugging failures, first isolate: format + rounding mode + input class (zero/subnormal/normal/extreme).
  - Pay special attention to cases with `underflow` + `errno-erange-ok` and to `xfail` entries; these are usually environment-sensitive.


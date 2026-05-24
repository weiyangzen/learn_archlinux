## `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (chunk `00009/00009`)

- **Purpose**
  - Machine-generated `lgamma` conformance/output data for libm testing, not algorithm source code.
  - Records expected numeric results across rounding modes and floating-point formats for many edge/near-edge inputs.

- **Important symbols / structure in this chunk**
  - Repeating record form:  
    `= lgamma <rounding-mode> <fp-format> <input> : <expected-result> <signgam> : inexact-ok`
  - Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - `signgam` appears as trailing `1` or `-1`, matching expected sign information returned alongside `lgamma`.
  - Status marker is consistently `inexact-ok` in this slice, indicating inexact exceptions are acceptable/expected for these cases.

- **Dependencies / assumptions**
  - Depends on test harness logic that can execute `lgamma` under all IEEE rounding modes.
  - Depends on architecture/ABI-specific long-double representations (`intel96`, `m68k96`, `ibm128`) and exact hex-float text formatting.
  - Implicit dependency on floating-point environment control (`fesetround`-style behavior).

- **Integration role**
  - Serves as a golden-output artifact for regression testing of libm `lgamma` behavior.
  - Cross-checks consistency and ULP-sensitive behavior across precisions and ABIs, especially around difficult negative-domain inputs and large positive values.

- **Risks / maintenance concerns**
  - High churn risk: tiny numeric/formatting differences can create very large diffs.
  - Portability sensitivity: results vary by FP format and long-double ABI; wrong baseline selection can cause false failures.
  - Parsing fragility: tooling must correctly interpret hex floats, colon-separated fields, and trailing `signgam` token.

- **Study notes**
  - This tail chunk heavily stresses negative arguments near many critical points (sign changes around nearby samples are visible via `signgam` flips).
  - Also includes spot checks for large positive magnitude (`0x1.6a324ap+52`) and medium positive values.
  - For future analysis, treat each `lgamma <input>` block as a case group and compare deltas across rounding modes first, then across FP formats.

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (chunk `4baa15306b62-00006-of-00009`)

- **Purpose**
  - This chunk is **generated expected-output data** for libm `lgamma` tests, not implementation code.
  - It records reference results for many negative inputs around finely spaced hex-float boundaries.

- **Observed structure / symbols**
  - Repeated test record shape:
    - `= lgamma <rounding-mode> <fp-format> <input> : <expected-result> <sign> : inexact-ok`
  - Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Anchor lines like `lgamma -0x...` mark input pivot points.
  - Final field is consistently `inexact-ok` in this slice.
  - The integer field (`1` / `-1`) appears to be the sign output associated with `lgamma` behavior (likely sign-gamma metadata), alternating across nearby intervals.

- **Configuration relevance**
  - Encodes expectations across:
    - multiple FP ABIs/extended types,
    - all IEEE rounding directions,
    - architecture-specific long-double representations (`intel96`, `m68k96`, `ibm128`).

- **Dependencies / integration role**
  - Consumed by glibc libm test infrastructure as a golden-output baseline.
  - Tightly coupled to `lgamma` numeric behavior and platform FP semantics; used for regression detection in math correctness.

- **Risks / maintenance concerns**
  - **Do not hand-edit**: generated corpus is huge and precision-sensitive.
  - Cross-arch format differences can create noisy diffs if toolchain/formatting changes.
  - Chunk is a **partial view** (starts/ends mid-stream), so local interpretation can miss surrounding test context.

- **Study notes**
  - Treat this as test oracle data; deeper understanding should come from:
    - the generator inputs/rules for `auto-libm-test-*`,
    - libm test harness parsing/comparison logic,
    - `lgamma` implementation and sign-handling tests in adjacent sources/chunks.

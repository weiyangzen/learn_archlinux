## `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (chunk `00002/00009`)

- **Purpose:** This chunk is an auto-generated expected-output dataset for `lgamma`, used as a numeric/behavioral oracle in glibc libm testing.
- **What this chunk covers:** Dense cases for negative arguments (many non-integers and large-magnitude negatives), with cross-checks across floating formats and all IEEE rounding modes.
- **Line schema (inferred):**  
  `= lgamma <rounding> <fp-format> <input> : <expected-result> <sign> : <tags>`  
  plus case headers like `lgamma -0x...` introducing grouped inputs.
- **Important symbols/configuration tokens:**
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
  - Outcome/expectation tags: `inexact-ok`, `overflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`
  - Platform gating: `xfail:intel96`, `xfail:m68k96`, `xfail:ibm128-libgcc`
- **Behavioral focus:**  
  Verifies both value and sign channel (`1`/`-1`, consistent with `signgam` behavior) and checks exception semantics under extreme inputs (including overflow/`ERANGE` expectations).
- **Dependencies (observable):**  
  Depends on glibc’s libm test harness/parser understanding this exact text format, architecture-specific long-double backends, and per-target xfail policy.
- **Integration role:**  
  Acts as a regression baseline for `lgamma` correctness across ABI/architecture variants, ensuring deterministic rounding-sensitive results and expected exception handling.
- **Risks / maintenance concerns:**
  - Text baselines are highly brittle to tiny last-bit numeric changes.
  - `xfail:*` entries can hide real regressions if not periodically reviewed.
  - Architecture/toolchain-specific expectations (`ibm128-libgcc`) can drift independently.
  - Chunk is partial; interpretation near boundaries may miss surrounding rationale/comments.
- **Study notes:**  
  Prioritize understanding the grammar and tag semantics first, then inspect pole-adjacent negative inputs and huge-magnitude cases, where sign flips, rounding differences, and overflow/errno behavior are most regression-prone.

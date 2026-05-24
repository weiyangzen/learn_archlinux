### Chunk Notes — `sources/base-system/glibc/math/auto-libm-test-out-narrow-div` (chunk `00002/00013`)

- **Purpose**
  - This chunk is generated expected-output data for `div` narrow libm tests across many FP formats and rounding modes.
  - It encodes oracle results and exception expectations, not implementation code.

- **Important symbols / configuration in this chunk**
  - Record shape:  
    - `= div <rounding> <format>:arg_fmt(...) <lhs> <rhs> : <expected> : <status/flags>`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats covered: `binary32`, `binary64`, `binary128`, `intel96`, `m68k96`, `ibm128`.
  - Status tokens: `inexact`, `overflow`, `underflow`, `errno-erange`, `...-ok`, `plus_infty`, `minus_infty`.
  - Frequent expected-failure tagging: `xfail:ibm128-libgcc` (sometimes duplicated on one line).
  - Scenario labels in-stream (examples): `div -max max`, `div -max -max`, `div min min`.

- **Dependencies / assumptions**
  - Depends on glibc math test harness parsing this exact text grammar.
  - Depends on architecture/toolchain FP behavior (especially `ibm128` + `libgcc`), rounding semantics, IEEE exception flags, and `errno`.
  - Assumes consistent formatting/hex-FP printing across generators and consumers.

- **Integration role**
  - Acts as a regression baseline for cross-format division behavior at extreme magnitudes, near-equality, sign combinations, and subnormal boundaries.
  - Encodes platform-specific expected divergences via `xfail` rather than altering core test logic.

- **Risks observed**
  - Heavy `xfail:ibm128-libgcc` coverage can hide real regressions if not periodically revalidated.
  - Duplicate `xfail` tags suggest noisy generation paths and may complicate tooling/triage.
  - Textual baseline is massive and fragile; tiny formatting/value drift can produce large diffs.
  - Edge-sensitive checks (`±0`, infinities, underflow-to-zero vs tiny subnormal, `errno-erange-ok`) are highly environment-dependent.

- **Study notes**
  - Strong pattern symmetry by sign and operand order (`-max/max`, `-max/-max`, etc.).
  - Overflow cases often split by rounding direction (`towardzero`/`downward` finite max vs `tonearest`/`upward` infinity).
  - Underflow cases similarly split between exact zero and minimal subnormal (`0x4p-1076`, `0x8p-152`) with `...-ok`.
  - `arg_fmt(...)` appears to parameterize operand/result format constraints; exact field semantics are not derivable from this chunk alone.

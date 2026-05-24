## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-tgamma` (bytes 786432–1048576)

**Purpose**
- This chunk is a generated reference/output dataset for `tgamma` tests in glibc libm.
- It records expected results across floating-point formats and rounding modes, including exception/errno expectations.

**Important symbols/configuration in the data**
- Function under test: `tgamma`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags: `inexact-ok`, `underflow`, `errno-erange`, `errno-erange-ok`.
- Expected-failure markers: `xfail:ibm128-libgcc` on several `ibm128` underflow-edge cases.
- Case grouping pattern:
  - Header-like input marker: `tgamma <hex-float-input>`
  - Followed by per-mode/per-format expected lines.

**Dependencies**
- Depends on consistent hex-float parsing/printing and IEEE-754 rounding behavior in the test harness.
- Depends on architecture-specific long-double implementations (`intel96`, `m68k96`, `ibm128`) and toolchain/libgcc behavior.

**Integration role**
- Serves as a golden-output artifact for automated libm regression checks.
- Validates not just numeric value, but mode-sensitive last-bit behavior, sign near poles, and error signaling semantics (`underflow` + `errno`).

**Risks / notable observations**
- High sensitivity to platform/toolchain differences, especially `ibm128` (explicit `xfail` evidence).
- Many cases are around poles/near-integer negatives and subnormal boundaries, where sign and rounding can flip expected outcomes.
- Underflow expectations differ by rounding mode (`0x0` vs minimal subnormal), so incorrect fenv handling can cause broad failures.
- Chunk ends mid-token (`inexact-o`), indicating this is a partial slice, not a complete logical section.

**Study notes**
- This slice heavily stresses:
  - Large-magnitude negative near-pole inputs (`-0xb.*p+4` range) with underflow behavior.
  - Positive near-integer transitions around `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`.
- When debugging failures, compare in this order:
  1. Rounding mode selection.
  2. Long-double format path (`intel96`/`m68k96`/`ibm128`).
  3. Exception/errno handling versus value bits.

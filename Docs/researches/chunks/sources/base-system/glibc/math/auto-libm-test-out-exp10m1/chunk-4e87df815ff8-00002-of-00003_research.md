## `sources/base-system/glibc/math/auto-libm-test-out-exp10m1` (chunk `00002/00003`)

### Purpose
This chunk is a **golden-output dataset** for `exp10m1` (`10^x - 1`) validation in glibc math tests. It records expected results per floating format and rounding mode, including exception/errno expectations.

### Important symbols / configuration seen
- Function under test: `exp10m1`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Special expected values/tags:
  - `plus_infty`
  - `inexact-ok`
  - `overflow errno-erange` / `overflow errno-erange-ok`
  - `underflow errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failures on that path)

### Dependencies and assumptions
- Depends on libc/libm behavior for:
  - IEEE-754 rounding-direction correctness
  - exception signaling (`inexact`, `overflow`, `underflow`)
  - `errno` behavior (`ERANGE`) for range errors
- Depends on target-specific long-double/quad formats (`intel96`, `m68k96`, `ibm128`) and toolchain behavior (`libgcc` for IBM128 paths).

### Integration role
Acts as a reference artifact for automated math regression tests: the test harness compares runtime outputs against these exact hex-float expectations and per-mode exception semantics across architectures.

### Risks in this chunk
- Heavy `xfail:ibm128-libgcc` coverage can hide real regressions if xfails become stale.
- Extremely boundary-focused vectors (near overflow/underflow cutoffs) are sensitive to tiny implementation/toolchain changes.
- Duplicate-looking blocks with and without `xfail` annotations increase maintenance complexity and review noise.
- Editing manually is high-risk; format is rigid and dense.

### Study notes
- This segment emphasizes:
  - **overflow thresholds** (large positive inputs, finite max vs `plus_infty` by rounding mode),
  - **underflow/subnormal behavior** (tiny ±inputs like `0x1p-1024`, `0x1p-16384`, `0x4p-1076`),
  - **signed-zero behavior** for very small negative inputs (`-0x0p+0` cases),
  - **rounding-direction deltas** in last bits across all formats.
- Useful approach: inspect one input block at a time (`exp10m1 <x>` header + all `=` lines), then compare mode/format deltas and flags.

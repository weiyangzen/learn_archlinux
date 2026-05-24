# Research: sources/base-system/glibc/math/auto-libm-test-out-erfc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-erfc`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-erfc/chunk-452b70138a5e-00001-of-00002_research.md` |
| 2 | 262144-370753 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-erfc/chunk-452b70138a5e-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-452b70138a5e-00001-of-00002`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-erfc` (chunk `chunk-452b70138a5e-00001-of-00002`)

### Purpose
This chunk is an auto-generated expected-results dataset for `erfc` in glibc/libm tests.  
It records reference outputs across many inputs, floating-point formats, and rounding modes, including exception/errno expectations.

### Important symbols / configuration seen
- Function under test: `erfc`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status/expectation tags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange` / `errno-erange-ok`
  - `xfail:ibm128-libgcc` (expected platform-specific failures)

### Dependencies (inferred from content)
- IEEE-754 behavior (rounding mode + subnormal handling)
- C math error signaling (`errno`, underflow flags)
- Architecture-specific long-double implementations (`intel96`, `m68k96`, `ibm128`, `binary128`)
- Test harness that can set rounding mode and compare hex-float exact outputs

### Integration role
Acts as a golden-output oracle for automated libm regression tests.  
It validates numerical correctness, edge behavior, and exception semantics for `erfc` across architectures/toolchains.

### Risks / review hotspots
- `xfail:ibm128-libgcc` may mask real regressions if overused.
- errno/underflow expectations are ABI/toolchain sensitive and can flap across platforms.
- Very dense boundary cases near extreme underflow limits (`-1024`, `-16384`, etc.) are fragile and easy to mis-handle.
- Chunk is partial (ends mid-stream), so full-case coverage and tail consistency are not verifiable from this piece alone.

### Study notes
- Line pattern is effectively:  
  `= erfc <rounding> <format> <input> : <expected_output> : <flags...>`
- Behavioral patterns visible here:
  - `erfc(0)` / `erfc(-0)` -> `1`
  - large positive inputs -> tiny/zero with underflow
  - large negative inputs -> values approaching `2`
- Many clustered “adjacent representable input” cases are included to test correct rounding transitions and subnormal boundaries.

### Chunk 2: `chunk-452b70138a5e-00002-of-00002`

## `sources/base-system/glibc/math/auto-libm-test-out-erfc` (chunk `452b70138a5e-00002-of-00002`)

### Purpose
This chunk is expected-output data for `erfc` libm conformance tests, not implementation code. It records per-platform, per-rounding-mode reference results and expected FP exception/errno behavior.

### Important symbols and configuration visible here
- Function under test: `erfc`.
- Rounding modes encoded in each row: `downward`, `tonearest`, `towardzero`, `upward`.
- Floating formats/ABIs covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Case labels mark boundary families and special probes, e.g.:
  - `erfc -min`, `erfc min_subnorm`, `erfc -min_subnorm`
  - `erfc max`, `erfc -max`
  - Many handpicked hexadecimal inputs near sensitive points.
- Status annotations:
  - `inexact-ok`
  - `underflow`
  - `errno-erange` / `errno-erange-ok`
  - expected failure tags like `xfail:ibm128-libgcc`.

### Dependencies
- Depends on IEEE-754 semantics for rounding and subnormal handling.
- Depends on target-specific long-double formats (`intel96`, `m68k96`, `ibm128`, `binary128`).
- `xfail:ibm128-libgcc` indicates known toolchain/runtime dependency issues for IBM 128-bit paths.

### Integration role
This file acts as a golden-output oracle for glibc math testing. The test harness compares runtime `erfc` results/flags against these lines to validate numerical correctness, rounding behavior, and error signaling across architectures.

### Risks and fragility
- Highly platform-sensitive: tiny backend/compiler/FPU changes can legitimately shift last bits.
- `errno`/underflow expectations differ by mode/value; easy to regress with algorithm or exception-handling changes.
- `ibm128` has known expected failures, so pass/fail interpretation must honor `xfail` metadata.
- Large generated datasets are difficult to review manually; accidental edits are hard to detect semantically.

### Study notes
- This chunk is dominated by edge-case verification: extreme magnitudes, subnormals, and near-discontinuity/rounding-boundary probes.
- Positive huge inputs trend to `0` (often with underflow/`ERANGE`), while huge negative inputs trend to `2`.
- For tiny-magnitude inputs, results cluster around `1` with direction-dependent one-ULP differences.
- Practical reading pattern: parse each row as  
  `function | rounding | format | input | expected output | expected flags/errno`.

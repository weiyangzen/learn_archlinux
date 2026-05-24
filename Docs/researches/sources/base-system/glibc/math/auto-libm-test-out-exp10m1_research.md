# Research: sources/base-system/glibc/math/auto-libm-test-out-exp10m1

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-exp10m1`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-exp10m1/chunk-4e87df815ff8-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-exp10m1/chunk-4e87df815ff8-00002-of-00003_research.md` |
| 3 | 524288-534931 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-exp10m1/chunk-4e87df815ff8-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4e87df815ff8-00001-of-00003`

## `sources/base-system/glibc/math/auto-libm-test-out-exp10m1` (CHUNK 1/3)

- **Purpose**
  - Auto-generated expected-output oracle for glibc `libm` tests of `exp10m1(x)` (`10^x - 1`).
  - Records per-case expected result bits plus FP exception/errno expectations across rounding modes and FP formats.

- **Important symbols / config encoded in output**
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tags: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`.
  - Known expected failure marker: `xfail:ibm128-libgcc` (notably on some overflow-edge cases).

- **Dependencies (implied by this artifact)**
  - glibc libm test harness and generator pipeline that emits these golden lines.
  - Platform FP environment (`fenv`) behavior and long-double format implementation.
  - `libgcc` interaction for some `ibm128` cases (explicitly called out by `xfail`).

- **Integration role**
  - Acts as a regression baseline: implementation output must match by rounding mode, type format, and exception semantics.
  - Validates not just numeric magnitude but edge-behavior contracts (signed zero, saturation vs infinity, errno behavior).

- **Observed behavioral coverage in this chunk**
  - Core identities: `exp10m1(0)=+0`, `exp10m1(-0)=-0`.
  - Large positive domain: overflow thresholds and mode-dependent finite-max vs `+inf`.
  - Large negative domain: asymptote to `-1` with rounding-dependent last-bit differences.
  - Tiny/subnormal inputs: linearized regime and explicit underflow expectations.
  - Stress constants: many hard-to-round hexadecimal inputs around boundaries (`max`, `min`, `min_subnorm`, extreme exponents).

- **Risks / review focus**
  - Golden-output brittleness across architectures/toolchains, especially `ibm128` and extended-precision formats.
  - `xfail` entries can hide real regressions if not periodically revalidated.
  - Very large, repetitive data increases maintenance/review error risk.
  - Chunk is partial/truncated (ends mid-record), so full-case completeness must be checked against other chunks.

- **Study notes**
  - Read this as a **specification by examples** for IEEE-754 + errno behavior, not just value testing.
  - Most valuable cases to study first: overflow boundaries near transition from max finite to infinity, subnormal underflow transitions, and signed-zero preservation.

### Chunk 2: `chunk-4e87df815ff8-00002-of-00003`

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

### Chunk 3: `chunk-4e87df815ff8-00003-of-00003`

## `sources/base-system/glibc/math/auto-libm-test-out-exp10m1` (chunk `4e87df815ff8-00003-of-00003`)

### Purpose
This chunk is machine-generated reference data for `exp10m1` (`10^x - 1`) correctness testing.  
It records expected results for many floating-point formats under all rounding modes, plus allowed FP exception behavior.

### Important symbols / configuration in this chunk
- Record pattern:  
  `= exp10m1 <rounding-mode> <fp-format> <input> : <expected-output> : <exception-tag>`
- Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Exception tag is consistently `inexact-ok` in this excerpt.
- Inputs are hex floats near `0xb.2eca...p-4`; outputs cluster near `0x3.ffdcc...p+0`, with 1-ULP-scale differences by mode/format.

### Dependencies
- Depends on IEEE-754 style rounding semantics and hex-float literal parsing.
- Depends on platform-specific long-double encodings (`intel96`, `m68k96`, `ibm128`) being modeled by the test framework.
- Depends on glibc/libm test harness logic that compares computed vs expected per mode/type.

### Integration role
This file acts as golden output for automated libm regression/accuracy tests.  
The harness uses entries like these to validate `exp10m1` bit-level behavior across architectures and rounding modes.

### Risks / fragility
- Architecture variance risk: extended formats (`intel96`, `m68k96`, `ibm128`) can diverge if toolchain/runtime handling differs.
- Rounding-mode control risk: incorrect runtime mode setup would produce systematic mismatches.
- Very tight boundary cases (adjacent hex inputs) are sensitive to implementation changes and can expose off-by-1-ULP regressions.
- `inexact-ok` focus means this excerpt is not checking broader exception diversity here.

### Study notes
- This chunk appears to stress rounding boundaries: tiny input perturbations produce last-bit output changes.
- `upward` lines frequently differ from `downward/towardzero` in the final hex digit, as expected.
- Good place to study cross-format consistency and where precision width changes observable rounding outcomes.

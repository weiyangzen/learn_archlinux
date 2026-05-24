# Research: sources/base-system/glibc/math/auto-libm-test-out-exp2

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-exp2`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-exp2/chunk-905d6f548e10-00001-of-00002_research.md` |
| 2 | 262144-353839 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-exp2/chunk-905d6f548e10-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-905d6f548e10-00001-of-00002`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-exp2` (chunk `00001/00002`)

**Purpose**
- Golden-output data for `exp2` math-function conformance across many FP formats and rounding modes.
- Captures expected numeric result plus floating-point/errno behavior (`inexact`, `overflow`, `underflow`, `errno-erange`) for each test case.

**Important symbols/configuration in this chunk**
- Function under test: `exp2`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Record pattern:  
  `= exp2 <rounding> <format> <input> : <expected> : <status-flags>`
- Status flags seen: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `underflow-ok`, `overflow ... -ok`.
- Expected-failure markers: `xfail:ibm128-libgcc`, plus `xfail-rounding:ibm128-libgcc` scenario blocks.

**Dependencies**
- Depends on libc/libm FP environment behavior: rounding mode control, exception/errno semantics, architecture-specific long-double/128-bit formats.
- Depends on platform toolchain behavior for `ibm128`/`libgcc` (explicit xfail annotations indicate known mismatch zones).

**Integration role**
- Acts as baseline expectations for glibc/libm test execution (inferred from filename and line format).
- Enables cross-architecture regression detection for `exp2` around exactness and boundary behavior, not just nominal values.

**Risks / hotspots**
- `xfail` regions (especially `ibm128-libgcc`) can hide real regressions if scope drifts.
- Dense boundary tests near overflow/underflow cutoffs are sensitive to tiny implementation or toolchain changes.
- Very large generated file size increases maintenance and review difficulty.
- This chunk is partial and ends mid-record; full interpretation requires chunk `00002/00002`.

**Study notes**
- Boundary coverage is extensive: `0`, `-0`, integers, huge magnitudes (`±1e6`), max-like limits, subnormal-adjacent exponents, and near-threshold hexadecimal perturbations.
- Rounding-mode-dependent expected values are explicit and often differ by 1 ulp at edges.
- `errno-erange-ok` vs strict `errno-erange` indicates tolerated implementation variation in some cases.

### Chunk 2: `chunk-905d6f548e10-00002-of-00002`

## `sources/base-system/glibc/math/auto-libm-test-out-exp2` (CHUNK `...00002-of-00002`)

### Purpose
This chunk is expected-output data for `exp2` auto-tests in glibc/libm, focused on edge behavior: overflow boundaries, underflow/subnormal boundaries, rounding-mode differences, and exception/`errno` expectations.

### Important symbols/configuration in this chunk
- Record pattern: `= exp2 <rounding> <format> <input> : <expected> : <status-flags...>`.
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers observed:
  - `inexact-ok`
  - `underflow` / `underflow-ok`
  - `overflow`
  - `errno-erange` / `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failures for IBM long double via libgcc path).
- Scenario labels include boundary and sensitivity groups like `exp2 min`, `exp2 -min`, `exp2 min_subnorm`, `exp2 -min_subnorm`, plus many explicit hex test vectors.

### Dependencies and assumptions
- Depends on glibc auto-libm test harness parsing this textual oracle format.
- Depends on architecture-specific floating-point semantics and active rounding mode control.
- Depends on toolchain/libgcc behavior for `ibm128` (explicitly acknowledged by `xfail` annotations).
- Assumes exception and `errno` behavior are part of pass criteria, not just numeric value.

### Integration role
- Serves as a golden-output artifact for cross-type/cross-rounding conformance checks of `exp2`.
- Encodes both numerical expectations and side-effect expectations (flags/`errno`) used by regression tests to detect ABI/math behavior drift.

### Risks
- High fragility at boundary points (`±0x4p+12`, near min/subnorm thresholds): tiny runtime/toolchain differences can flip last-bit rounding or `errno-erange-ok` vs `errno-erange`.
- `xfail:ibm128-libgcc` can mask real regressions if not periodically revalidated.
- Architecture-specific long-double variants (`intel96` vs `m68k96` vs `binary128` vs `ibm128`) increase maintenance burden and false-positive risk.

### Study notes
- This chunk is dominated by transition regions:
  - finite-to-`plus_infty` overflow transition under different rounding modes;
  - zero/subnormal underflow transition for large negative inputs;
  - “near-zero input” behavior (`min`, `min_subnorm`, negatives) showing `exp2(x)` around `1` with rounding-direction-sensitive ulp changes.
- Useful for validating that your `exp2` implementation handles both value and floating-point environment semantics correctly across all supported long-double ABIs.

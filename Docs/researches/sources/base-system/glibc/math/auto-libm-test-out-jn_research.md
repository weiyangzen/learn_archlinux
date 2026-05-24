# Research: sources/base-system/glibc/math/auto-libm-test-out-jn

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-jn`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-jn/chunk-323fbc0bf3ac-00001-of-00002_research.md` |
| 2 | 262144-263676 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-jn/chunk-323fbc0bf3ac-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-323fbc0bf3ac-00001-of-00002`

## CHUNK Research Notes — `sources/base-system/glibc/math/auto-libm-test-out-jn` (bytes `0-262144`)

- **Purpose**
  - Generated expected-results dataset for glibc `libm` testing of `jn` (Bessel function of the first kind, integer order).
  - Encodes reference outputs plus floating-point exception/errno expectations across many argument classes.

- **Important symbols / configuration visible in this chunk**
  - Test case header format: `jn <n> <x>`.
  - Per-result line format: `= jn <rounding> <format> <n> <xhex> : <resulthex> : <status-flags>`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Floating formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations include: `inexact-ok`, `underflow`, `underflow-ok`, `errno-erange`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.

- **Dependencies implied**
  - glibc `libm` test harness and `jn` implementations for all enabled FP formats.
  - Floating-point environment control (rounding mode changes and exception behavior).
  - Platform/compiler runtime behavior for `ibm128` (notably `libgcc`-related expected failures).

- **Integration role**
  - Acts as oracle data for regression testing: runtime `jn` outputs are compared against these hex expectations per mode/format.
  - Validates numerical value, rounding-direction sensitivity, underflow handling, and errno policy consistency across architectures.

- **Risks / maintenance concerns**
  - File is large and machine-generated; manual edits are high-risk and hard to review.
  - Platform-conditional `xfail` entries (`ibm128-libgcc`) can mask real regressions if conditions drift.
  - Cross-format differences are subtle; small toolchain/ABI changes can produce widespread diffs.
  - This chunk is truncated (part `1/2`), so full-case completeness cannot be judged from this slice alone.

- **Study notes from observed patterns**
  - Mathematical invariants are reflected:
    - `jn 0 0 -> 1`, `jn 1 0 -> 0`.
    - Sign symmetry behavior is visible for positive/negative `x` and for negative orders.
  - Near-zero and subnormal inputs heavily exercise underflow/errno behavior, especially for higher order (`n=10`).
  - Large-argument cases (e.g., powers near max exponent ranges) test asymptotic/stability paths.
  - Dense probes around `x ≈ 2.4048255576957729` (a known Bessel-related landmark) stress precision boundaries and rounding transitions across formats.

### Chunk 2: `chunk-323fbc0bf3ac-00002-of-00002`

## `sources/base-system/glibc/math/auto-libm-test-out-jn` (chunk `chunk-323fbc0bf3ac-00002-of-00002`)

### Purpose
This chunk is generated expected-output data for `libm` tests of `jn` (Bessel function of integer order), focused on extreme tiny negative inputs and IEEE rounding-mode behavior.

### Important symbols / configuration
- Function under test: `jn`
- Order parameter shown: `10`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`
- Floating formats/targets: `m68k96`, `binary128`
- Inputs are subnormal-scale magnitudes (for example `-0x8p-16448`, `-0x4p-16496`)
- Expected result pattern:
  - Most modes: `0x0p+0`
  - `upward`: smallest positive nonzero value for the format (`0x4p-16448` for `m68k96`, `0x4p-16496` for `binary128`)
- Expected status annotations: `inexact-ok`, `underflow`, and `errno-erange` / `errno-erange-ok`

### Dependencies
- glibc `libm` test harness/parser for `auto-libm-test-out-*` files
- Correct FPU rounding-mode control and exception/errno behavior
- Architecture-specific long-double representations (`m68k96`) and `binary128` support

### Integration role
Acts as a golden-reference fragment for regression testing: runtime `jn` results plus floating-point side effects are compared against these lines to validate conformance across formats and rounding modes.

### Risks
- Highly sensitive to platform FP semantics; small runtime/compiler/FPU differences can cause test mismatches.
- `errno` expectations (`errno-erange` vs `errno-erange-ok`) are easy to regress if underflow/error signaling changes.
- The chunk is partial; interpretation depends on surrounding file context and harness rules (for example line-prefix semantics like `=`).

### Study notes
- This section confirms directed-rounding behavior near underflow: `upward` preserves a minimal positive result where other modes flush to zero.
- Good place to verify consistency between `m68k96` and `binary128` exponent minima handling in `jn` under subnormal inputs.

# Research: sources/base-system/glibc/math/auto-libm-test-out-pown

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-pown`
Chunk count: 5

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pown/chunk-ece8bf8ae26f-00001-of-00005_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pown/chunk-ece8bf8ae26f-00002-of-00005_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pown/chunk-ece8bf8ae26f-00003-of-00005_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pown/chunk-ece8bf8ae26f-00004-of-00005_research.md` |
| 5 | 1048576-1152494 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-pown/chunk-ece8bf8ae26f-00005-of-00005_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ece8bf8ae26f-00001-of-00005`

## Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-pown` (bytes 0–262144)

### Purpose
This is an auto-generated expected-results dataset for glibc/libm `pown(x, n)` conformance testing. It encodes reference outputs for many `(base, integer exponent)` cases across rounding modes and floating formats, including required exception/errno behavior.

### Important symbols/configuration in this chunk
- Test-case header pattern: `pown <x> <n>`
- Result row pattern:  
  `= pown <rounding> <format> <x> <n> : <expected> : <status-flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/expectation tokens seen:
  - `inexact-ok`
  - `underflow` / `underflow-ok`
  - `overflow`
  - `errno-erange` / `errno-erange-ok`
  - `xfail:<tag>` and case-level `xfail-rounding:...` (notably `ibm128-libgcc`)
  - special expected values: `plus_infty`, `minus_infty`, signed zeros, max finite literals.

### Dependencies and coupling
- Depends on glibc libm `pown` implementation behavior.
- Depends on floating-point environment/rounding control and IEEE exception semantics.
- Depends on per-format runtime/toolchain behavior, especially `ibm128` paths via `libgcc`.
- Coupled to the libm auto-test parser/runner that interprets these textual expectations.

### Integration role
This file is a golden-output oracle in the math test pipeline. The harness runs `pown` under each rounding mode/type and compares actual value + flags + errno behavior against these lines; `xfail` tags gate known platform/toolchain deviations.

### Risks and fragility
- High sensitivity to platform-specific formatting and edge-case rounding behavior.
- `xfail:ibm128-libgcc` entries can mask regressions if not periodically revalidated.
- Very large matrix increases maintenance and review difficulty.
- Chunk ends mid-record (`xfail:i`), so this partial view is incomplete and should not be used alone for full conclusions.

### Study notes
- This chunk heavily exercises corner cases: `±0`, sign/parity with odd/even exponents, huge `int64` exponents, and extreme magnitudes (`-max`, very large/small powers of two).
- Useful invariant checks visible here:
  - `x^0 -> 1` (including signed zero bases).
  - Negative base sign follows exponent parity.
  - Directed rounding differs near underflow/overflow boundaries (e.g., tiny nonzero vs signed zero).
- For follow-up analysis, map `xfail` density by format/rounding to identify weakest backend paths (likely `ibm128/libgcc`).

### Chunk 2: `chunk-ece8bf8ae26f-00002-of-00005`

### File: `sources/base-system/glibc/math/auto-libm-test-out-pown` (CHUNK `ece8bf8ae26f-00002-of-00005`)

**Purpose**
- Auto-generated expected-output dataset for `pown` libm tests (power with integer exponent), covering many edge-value combinations.
- Encodes conformance expectations for result value, sign, rounding-direction behavior, floating exceptions, and `errno`.

**Important symbols / configuration visible in this chunk**
- Test operation lines: `pown <base> <exp>` followed by per-mode expectations.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats under test: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Outcome/status tags:
  - Numeric expected hex result or `plus_infty` / `minus_infty`.
  - Flags such as `inexact-ok`, `overflow`, `underflow`, `errno-erange`, and `*-ok` variants.
  - `xfail:ibm128-libgcc` for known failing behavior on IBM long-double/libgcc paths.

**Dependencies**
- Depends on glibc/libm test harness parsing this text format.
- Tied to architecture/compiler FP implementations (especially long double variants and `libgcc` helpers).
- Relies on IEEE-754 semantics plus glibc policy for exception/`errno` signaling.

**Integration role**
- Serves as golden reference for automated math regression tests.
- Validates cross-arch consistency and documents intentional per-format divergences.
- Protects behavior at extreme magnitudes (huge exponents, subnormals, overflow/underflow boundaries).

**Risks / maintenance concerns**
- Very brittle: tiny backend/rounding changes can invalidate many literal hex expectations.
- `xfail` entries can hide real regressions if not periodically revalidated.
- High duplication/volume makes manual review difficult and raises merge-conflict risk in regenerated outputs.
- Architecture-specific expectations may drift if toolchain/libgcc behavior changes.

**Study notes**
- Strong parity pattern: odd exponents preserve negative sign, even exponents yield positive.
- Negative exponents on tiny negative bases often overflow to infinities (reciprocal blow-up), with rounding-mode-dependent finite max fallback.
- Positive huge exponents on `-0.5` show underflow-to-zero/subnormal patterns and sign differences for odd vs even exponent.
- `ibm128` repeatedly differs at overflow boundaries, motivating targeted investigation of `ibm128-libgcc` paths.

### Chunk 3: `chunk-ece8bf8ae26f-00003-of-00005`

## `sources/base-system/glibc/math/auto-libm-test-out-pown` (chunk 3/5)

- **Purpose**
  - This chunk is generated expected-output data for `pown` libm tests (power with integer exponent), not implementation code.
  - It encodes reference results across floating formats, rounding modes, and exception/`errno` expectations for extreme inputs.

- **Important symbols / structure in this chunk**
  - Case headers: lines like `pown <base> <exp>` and grouped stress labels like `pown -min ...`.
  - Result records follow a stable schema:
    - `= pown <rounding> <format> <base> <exp> : <expected> : <status flags>`
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status/expectation tags: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`, `minus_infty`.
  - Platform-specific expected failures: `xfail:ibm128-libgcc`.

- **Dependencies implied by the data**
  - Depends on IEEE-754 behavior and active floating-point rounding mode control.
  - Depends on glibc/libm test harness parser for this textual format.
  - Depends on target ABI/format support (notably 80-bit extended variants and IBM long double behavior).

- **Integration role**
  - Serves as oracle data for regression/conformance checks of `pown`.
  - Validates both numeric result and floating-point side effects (overflow/underflow/inexact + `errno` handling).
  - Cross-format entries help ensure architecture-specific long-double backends stay consistent with expected semantics.

- **Risks / maintenance concerns**
  - Very sensitive to backend/libgcc differences; `ibm128` `xfail` markers indicate known divergence areas.
  - Rounding-mode-specific expected values make this fragile to parser mistakes or accidental normalization.
  - Large generated datasets can hide regressions if reviewers treat them as opaque blobs.
  - Chunk begins/ends mid-stream, so per-case completeness must be validated against adjacent chunks.

- **Study notes**
  - This slice heavily stresses boundary behavior: near-overflow positive powers, underflow with large negative exponents, sign/parity effects for negative bases, and huge exponents (including 64-bit-scale literals).
  - A practical reading strategy is to compare same `(base, exp, format)` across 4 rounding modes to infer tie-breaking and sticky-bit behavior.
  - `plus_infty` vs max-finite outputs cleanly show when each rounding direction saturates to finite max instead of infinity.

### Chunk 4: `chunk-ece8bf8ae26f-00004-of-00005`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-pown` (chunk `00004/00005`)

### Purpose
This chunk is generated reference output for `pown` math tests in glibc/libm.  
It records expected per-case results across floating formats and rounding modes, including exception/errno expectations.

### Important symbols / configuration visible
- Operation key: `pown <base> <integer-exponent>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- Float formats covered:
  - `binary32`, `binary64`
  - `intel96`, `m68k96`
  - `binary128`, `ibm128`
- Status annotations:
  - `inexact-ok`
  - `underflow`
  - `errno-erange` / `errno-erange-ok`
  - expected failure marks like `xfail:ibm128-libgcc`

### What this chunk stresses
- Extreme negative exponents (`-969`, `-1022`, `-16382`, `-16383`) causing tiny outputs, underflow behavior, signed zero/min-subnormal boundary behavior, and rounding-direction differences.
- Positive/negative base sign handling with odd/even exponent effects.
- Cross-format divergence in last bits and exception expectations.
- Decimal-style sanity series (`pown 10 -1` … `10 -7`) to verify predictable reciprocal powers.
- Near-1 edge inputs (`0x0.ffffffffffffffffp0`) with exponents `±1..±7`, validating sensitivity to representational and rounding edge cases.

### Dependencies / integration role
- Depends on glibc’s auto-libm test generator and test harness that parses these lines and compares runtime results.
- This file is data, not algorithmic source; it encodes oracle values used by regression tests for `pown` correctness and IEEE/errno conformance across targets.

### Risks / maintenance concerns
- Very high fragility: tiny formatting/value changes can break tests.
- Architecture/toolchain-specific behavior appears explicitly (`ibm128`, `intel96`, `m68k96`, `xfail` markers), so portability assumptions are risky.
- `xfail` entries can mask real regressions if they become stale.

### Study notes
- Treat this as canonical expected-output data for one test dimension (`pown`), not implementation logic.
- For debugging failures, compare:
  1. format,
  2. rounding mode,
  3. exception/errno tags,
  4. exact hex ulp difference.

### Chunk 5: `chunk-ece8bf8ae26f-00005-of-00005`

## `sources/base-system/glibc/math/auto-libm-test-out-pown` (chunk `00005/00005`)

### Purpose
This chunk is generated expected-output data for `pown` (power with integer exponent) tests in glibc/libm. It enumerates reference results across rounding modes and floating formats for edge-sensitive inputs.

### Important symbols / configuration visible in chunk
- Function under test: `pown`.
- Rounding modes encoded per line: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/exception tags:
  - `inexact-ok`
  - `overflow`
  - `errno-erange`
  - `plus_infty` / `minus_infty`
- Test vector style:
  - `pown <input> <exp>` header line
  - Expected lines: `= pown <rounding> <format> <x> <n> : <expected> : <flags>`

### Dependencies
- Depends on glibc/libm `pown` semantics and IEEE-754 rounding behavior.
- Depends on architecture/type-specific long-double representations (`intel96`, `m68k96`, `ibm128`).
- Depends on test harness that can set rounding mode and validate numeric result + exception/errno expectations.

### Integration role
This file acts as a golden-output oracle used by automated libm conformance/regression tests. Runtime test results are compared against these exact per-format/per-rounding expectations.

### Risks and fragility
- High brittleness to tiny last-bit differences across formats and toolchains.
- Architecture-specific representations can cause expected-output drift if generator/toolchain changes.
- Overflow/`errno` expectations (`ERANGE`) are policy-sensitive and can regress subtly.
- Any formatting/parser mismatch in harness can invalidate large swaths of results.

### Study notes from this chunk
- Strong emphasis on near-1.0 inputs (`0x1.000002p+0`, `0x1.0000000000001p+0`, `0x1.0000000000000002p+0`) with exponents `±1..±7` to stress ULP and directed-rounding behavior.
- Clear invariants visible:
  - `1^n == 1` across all modes/formats.
  - Negative exponents behave as reciprocals with directed rounding differences.
  - Odd exponent with negative base keeps negative sign.
- Large-magnitude case (`±0x1.7ac7cp+5`, exponent `23`) exercises overflow boundaries; `binary32` can overflow to infinities in directed modes while wider formats remain finite.

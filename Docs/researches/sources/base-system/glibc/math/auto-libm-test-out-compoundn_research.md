# Research: sources/base-system/glibc/math/auto-libm-test-out-compoundn

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-compoundn`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-compoundn/chunk-0d61f0f1695e-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-compoundn/chunk-0d61f0f1695e-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-compoundn/chunk-0d61f0f1695e-00003-of-00004_research.md` |
| 4 | 786432-993850 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-compoundn/chunk-0d61f0f1695e-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0d61f0f1695e-00001-of-00004`

### `sources/base-system/glibc/math/auto-libm-test-out-compoundn` (CHUNK 1/4)

- **Purpose**: Auto-generated libm conformance/output baseline for `compoundn`, covering many `(x, n)` inputs, rounding modes, and floating-point formats. This chunk is expected-results data, not implementation code.
- **What `compoundn` appears to represent (inferred from data)**: behavior matches `(1 + x)^n` for integer `n` (`n=0 -> 1`, `n=1 -> 1+x`, `n=-1 -> 1/(1+x)`), including hard boundary cases near `x=-1`, tiny values, and maxima.
- **Key output grammar**:
  - Case header: `compoundn <input-x> <input-n> [xfail:...]`
  - Per-mode expected line: `= compoundn <rounding> <format> <x> <nLL> : <expected> : <status flags>`
- **Important symbols/config tokens**:
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
  - Special constants/tokens: `min`, `min_subnorm`, `max`, `plus_infty`, signed zero (`-0x0p+0`)
  - Status expectations: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `xfail:ibm128-libgcc`
- **Dependencies implied**:
  - glibc libm test harness/parser for this text format
  - platform-specific floating ABI support (especially `long double` variants and `ibm128`)
  - IEEE-754 rounding-mode control and exception/errno validation
- **Integration role**: Serves as a golden-output oracle in math regression tests. Runtime test tools compare live `compoundn` results/flags against these lines per mode and type.
- **Observed risk areas in this chunk**:
  - **Platform divergence**: explicit `xfail:ibm128-libgcc` indicates known architecture/toolchain mismatch points.
  - **Rounding-sensitive boundaries**: many adjacent hex cases differ by 1 ulp; fragile if parser/runner mishandles precision.
  - **Exception semantics coupling**: correctness includes errno/overflow/underflow flags, not just numeric value.
  - **Partial-view limitation**: chunk ends mid-record (`inexact-o`), so full-case continuity and later scenarios are outside this slice.
- **Study notes**:
  - Focus first on around-`-1` inputs and `n=-1`/`n=1` since they expose most ulp/exception behavior.
  - Track differences between `binary128` and `ibm128` expectations; they frequently diverge in least-significant digits and xfail behavior.
  - Treat this file as generated artifact; edits should usually happen in generator/test source, not by hand here.

### Chunk 2: `chunk-0d61f0f1695e-00002-of-00004`

## `sources/base-system/glibc/math/auto-libm-test-out-compoundn` (chunk `00002/00004`)

### Purpose
This chunk is generated expected-output data for glibc `libm` tests of `compoundn(x, n)` (behavior matches `(1+x)^n`). It enumerates reference results across rounding modes, floating formats, and edge-case inputs.

### Important symbols / structure
- Case headers: `compoundn <x> <n>`
- Expected lines:  
  `= compoundn <rounding> <format> <x> <nLL> : <expected> : <status-flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status tags: `inexact-ok`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`, `xfail:ibm128-libgcc`

### Dependencies
- glibc math test harness/parser for auto-generated libm outputs
- IEEE-754 rounding/exception behavior and `errno`
- Target-specific floating ABI support (notably long double variants and `ibm128` behavior)

### Integration role
Acts as a golden oracle for regression testing `compoundn` across platforms and rounding modes. CI/test runs compare runtime results against this file to detect numerical/exception regressions.

### Risks observed in this chunk
- Strong platform sensitivity (different last bits by format/rounding are expected but easy to mis-handle in test logic).
- Known expected failures for `ibm128` (`xfail:ibm128-libgcc`) can mask real regressions if scope is not tightly maintained.
- Extreme exponents (`-2`, `-1`, `2`, and very large `LL` like `0x7fffffffffffffff`) drive many underflow/overflow boundaries; parser/normalization bugs are likely failure points.
- Chunk is partial (starts/ends mid-stream), so local interpretation must avoid assuming full-case completeness.

### Study notes
- Boundary behavior near `x ≈ -1` is heavily exercised, including tiny positive results and flush-to-zero/`min_subnorm` transitions by rounding mode.
- Positive huge-`x` with negative `n` verifies reciprocal-underflow behavior and `errno` expectations.
- Tiny `|x|` cases confirm near-1 behavior with directional rounding deltas (especially visible in `upward` results).
- `n = 2` and `n = -2` blocks are useful sanity anchors (`(1+x)^2` and reciprocal square) before reading extreme-value cases.

### Chunk 3: `chunk-0d61f0f1695e-00003-of-00004`

## `sources/base-system/glibc/math/auto-libm-test-out-compoundn` (chunk `00003/00004`)

### Purpose
This chunk is generated **libm conformance output** for `compoundn`, capturing expected results across floating-point formats, rounding modes, and extreme `long long` exponents. It acts as a golden oracle for regression testing, not executable logic.

### Important symbols / configuration observed
- Function under test: `compoundn`.
- Rounding modes encoded per case: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Sentinel integer exponents:
  - `9223372036854775807LL` (`LLONG_MAX`)
  - `(-9223372036854775807LL-1)` (`LLONG_MIN`)
- Expected-result/status tags:
  - `plus_infty`
  - `inexact-ok`
  - `overflow` / `underflow`
  - `errno-erange` / `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure cases)

### Dependencies
- glibc/libm math test harness that parses this output format.
- Runtime floating-point environment (rounding-mode control).
- `errno` behavior checks for range errors.
- Architecture/libgcc-specific long-double/IBM128 handling (explicitly seen in `xfail:ibm128-libgcc` cases).

### Integration role
- Provides cross-architecture expected behavior for `compoundn` edge semantics:
  - huge positive exponents -> overflow paths,
  - huge negative exponents -> underflow paths,
  - tiny-magnitude inputs near min/subnormal boundaries,
  - rounding-direction sensitivity at ULP boundaries.
- Used to catch numerical/regression drift in libm implementations and backend variants.

### Risks / hotspots
- **Platform fragility:** results differ by FP format/ABI; easy to misread as regressions if test environment rounding/format differs.
- **Known-failure debt:** recurring `xfail:ibm128-libgcc` may mask new regressions on IBM128 paths.
- **Boundary density:** many near-neighbor literals (hex tweaks) mean high sensitivity to parser/rounding bugs.
- **`errno` policy variance:** `errno-erange` vs `errno-erange-ok` distinctions are subtle and easy to break in refactors.

### Study notes
- Record schema is consistent:  
  `= compoundn <rounding> <type> <x> <n> : <expected> : <flags...>`
- This chunk heavily stresses:
  - `n = LLONG_MAX/LLONG_MIN`,
  - `x` around `0`, `±min`, `±min_subnorm`, tiny powers of two (`2^-64`, `2^-58`, `2^-57`), and representative finite values (`0.001`, `0.123456`, `12.3456`).
- Pattern highlights:
  - For large positive `n`, many cases overflow to max finite or `plus_infty` depending on rounding.
  - For large negative `n`, many cases underflow to `0` or minimal subnormal depending on rounding.
  - `upward` often differs by 1 ULP from other modes, as expected in correctly-rounded edge tests.

### Chunk 4: `chunk-0d61f0f1695e-00004-of-00004`

## `sources/base-system/glibc/math/auto-libm-test-out-compoundn` (chunk `00004-of-00004`)

- **Purpose**: This is generated oracle output for `compoundn` libm tests, enumerating expected results across floating formats and rounding modes for many edge-case inputs.
- **What this chunk covers**: Late-file stress cases around very small `x` (`~2^-60` to `~2^-50`) combined with huge signed integer exponents (`INT64_MAX`, `INT64_MIN`) plus patterned integer literals (`0x7654321076543210`, `0x76543210`, `0x765432100123`, `0x7654`).
- **Important symbols/configuration**:
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Result qualifiers: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`.
  - Known expected failures: `xfail:ibm128-libgcc` (notably on extreme overflow/underflow boundaries).
- **Dependencies implied by content**:
  - Glibc/libm test harness that consumes this golden output.
  - Platform/toolchain support for multiple long-double/quad formats.
  - Correct FP environment handling (`fesetround` semantics, errno behavior).
- **Integration role**:
  - Acts as regression baseline for `compoundn` correctness and IEEE-754 behavior across architectures/toolchains.
  - Encodes both numeric expectations and error/exception policy expectations.
- **Observed risk areas**:
  - `ibm128` behavior divergence is explicitly tolerated in places (`xfail`), which can mask new regressions if scope drifts.
  - Boundary sensitivity is high: tiny input deltas (`0x1p-56` vs `0x1.000002p-56`) flip outcomes between finite, `0x0p+0`, and `plus_infty`.
  - Dual validation (value + errno/overflow/underflow policy) increases fragility across runtime/libgcc changes.
- **Study notes**:
  - Read each block as: one `compoundn x n` header followed by per-format/per-rounding expected lines.
  - The dataset is highly symmetric over sign flips of `x` and `n`; use that symmetry to detect anomalies quickly.
  - Key validation theme in this chunk is threshold behavior (underflow/overflow cutovers) and rounding-direction effects at representability limits.

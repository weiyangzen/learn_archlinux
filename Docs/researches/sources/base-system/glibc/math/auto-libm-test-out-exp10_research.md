# Research: sources/base-system/glibc/math/auto-libm-test-out-exp10

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-exp10`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-exp10/chunk-3196f7f0f1d0-00001-of-00002_research.md` |
| 2 | 262144-378721 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-exp10/chunk-3196f7f0f1d0-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3196f7f0f1d0-00001-of-00002`

## `sources/base-system/glibc/math/auto-libm-test-out-exp10` (CHUNK 1/2)

- **Purpose:** Generated libm conformance dataset for `exp10` (`10^x`) across many inputs, rounding modes, and floating-point formats. It records expected result values and expected exception/`errno` behavior.
- **Data format / symbols:** Repeated records like  
  `= exp10 <rounding> <type> <input> : <expected> : <flags>`  
  with `rounding ∈ {downward, tonearest, towardzero, upward}`, `type ∈ {binary32, binary64, intel96, m68k96, binary128, ibm128}`.
- **Important flags/config tokens:** `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`, `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc`.
- **Coverage patterns seen:**  
  Normal values (`0`, `-1`, `3`, `0.75`), huge magnitude inputs (`1e5`, `1e6`, `max`, `-max`), very tiny inputs (`0x1p-600`, `0x1p-10000`), and many boundary probes around overflow/underflow cutoffs (notably around `0x1.34413509f79f...` and `-0x1.343793...`/`-0x1.343c64...`).
- **Dependencies (inferred from content):** Relies on glibc/libm test harness conventions, IEEE-754 rounding control behavior, per-format float encodings, and platform/compiler-specific long-double backends (especially IBM128 via libgcc).
- **Integration role:** Acts as expected-output oracle for automated `exp10` regression tests; CI/test runs compare runtime results and exception semantics against these lines.
- **Risks / fragility:**  
  Platform-dependent expectations are explicit (`xfail:*`) and may change with toolchain/ABI updates; rounding-boundary cases are sensitive to tiny implementation changes; format/token parsing must remain exact; this chunk is truncated mid-record, so full-file interpretation requires chunk 2.
- **Study notes:** Focus review on threshold-transition clusters and `xfail` blocks first; they encode known weak points. For tooling, parse by `exp10 <input>` group + per-mode/per-type matrix, then validate value + flags separately.

### Chunk 2: `chunk-3196f7f0f1d0-00002-of-00002`

### `sources/base-system/glibc/math/auto-libm-test-out-exp10` (chunk `00002-of-00002`)

**Purpose**
- Auto-generated oracle/output spec for `exp10` libm conformance tests.
- Encodes expected results across floating-point formats and rounding modes, including exception/`errno` expectations.

**Important Symbols / Configuration in This Chunk**
- Operation key: `exp10 <input>`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags:
  - `inexact-ok`
  - `underflow` / `overflow`
  - `errno-erange` and `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure on that target/toolchain combo)
- Special-case labels present: `min`, `-min`, `min_subnorm`, `-min_subnorm`.

**Dependencies / Coupling**
- Consumed by glibc libm test harness output comparison logic.
- Coupled to IEEE-754 rounding behavior, target long-double format differences, and toolchain behavior (`libgcc` for `ibm128` paths).
- Implicit dependency on fenv/errno behavior validation in test runner.

**Integration Role**
- Acts as expected-results ground truth for regression testing of `exp10` near:
  - underflow boundaries (large negative inputs),
  - overflow boundaries (large positive inputs),
  - precision-sensitive normal-range values.
- Multi-arch baseline ensures architecture-specific numeric encodings are checked, not only scalar pass/fail.

**Risks / Fragility**
- `xfail:ibm128-libgcc` may mask true regressions if expectations become stale.
- Repeated near-duplicate blocks increase review difficulty and can hide accidental regeneration drift.
- Boundary lines (`...errno-erange` vs `...errno-erange-ok`) are semantically subtle and easy to misinterpret.
- Architecture-specific hex literals are brittle to backend/compiler changes.

**Study Notes**
- Treat each line as structured tuple:  
  `= exp10 <rounding> <format> <input> : <expected> : <flags>`
- This chunk is heavily boundary-focused:
  - underflow thresholds around `-0x1.343...p+12`,
  - overflow thresholds around `0x1.344135...p+12`.
- Mid-range vectors confirm correct directional rounding deltas (last-bit changes between downward/upward).

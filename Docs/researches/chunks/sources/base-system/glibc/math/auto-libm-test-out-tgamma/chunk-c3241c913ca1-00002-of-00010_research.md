## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-tgamma` (`chunk-c3241c913ca1-00002-of-00010`)

### Purpose
- This chunk is a generated **test oracle/output table** for `tgamma`, not implementation code.
- It enumerates expected `tgamma(x)` results across many input points, floating formats, and rounding modes, including expected FP-status/errno behavior.

### Important symbols / configuration visible
- Record anchors like `tgamma <hex-input>` define a test input region.
- Per-case expectation lines:
  - `= tgamma <round-mode> <fp-format> <input> : <expected> : <status-flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers seen:
  - `inexact-ok`
  - `underflow`
  - `errno-erange` / `errno-erange-ok`
  - expected-failure tag `xfail:ibm128-libgcc`

### Dependencies and integration role
- Depends on libm test harness/parser that can interpret this textual schema and compare bit-precise expected outputs.
- Integrates with architecture-specific math validation (different long-double/128-bit formats and rounding behavior).
- Acts as a regression baseline for `tgamma` correctness, exception signaling, and errno contracts.

### Behavioral coverage seen in this chunk
- Positive near-integer neighborhoods (`~1..8`) showing continuity and rounding-direction differences.
- Negative near-pole neighborhoods (`-1, -2, ...`) with sign changes and very large magnitudes.
- Deep negative inputs with tiny magnitudes, stressing **underflow to subnormal/zero** and errno handling.
- Cross-format deltas in last bits confirm precision/representation-specific expectations.

### Risks / maintenance concerns
- Very brittle to runtime/toolchain FP differences (rounding, long-double ABI, libgcc behavior).
- `xfail:ibm128-libgcc` entries can mask real regressions if not periodically revalidated.
- Underflow + errno expectations are platform-policy sensitive; mismatches can be noisy.
- File is large/repetitive; manual diff review is hard and error-prone.
- Chunk boundary ends mid-stream (`=` line), so full-case context requires adjacent chunks.

### Study notes
- Treat this file as **data contract** for tests, not algorithm logic.
- When debugging failures, match on tuple:
  - function, rounding mode, format, exact input hex, expected hex result, status flags.
- Prioritize failures around:
  - pole-adjacent negatives,
  - underflow thresholds,
  - `ibm128` xfail-marked cases.

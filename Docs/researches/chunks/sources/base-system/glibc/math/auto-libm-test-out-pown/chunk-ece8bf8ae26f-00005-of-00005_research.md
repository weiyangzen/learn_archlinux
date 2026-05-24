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

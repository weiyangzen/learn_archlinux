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

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-tgamma` (chunk-c3241c913ca1-00006-of-00010)

### Purpose
This chunk is generated **expected-output data** for `tgamma` libm tests across floating-point formats and rounding modes. It encodes reference results plus expected FP/errno behavior, not executable logic.

### Important Symbols / Configuration Seen
- Function under test: `tgamma`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status annotations:
  - `inexact-ok`
  - `underflow`
  - `errno-erange` / `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure cases on ibm128/libgcc paths)
- Inputs are dense around:
  - Large negative magnitudes (very tiny results, frequent underflow)
  - Values near integers (both negative and positive), where rounding sensitivity is high
  - Positive values near `1..8` (factorial-adjacent gamma behavior)

### Dependencies
- glibc libm test harness/parser for auto-generated `auto-libm-test-out-*` files
- Runtime floating-point environment (rounding-mode control)
- `errno` semantics for range errors
- Platform/compiler FP backends (notably `ibm128` + `libgcc`, called out via `xfail`)

### Integration Role
This file is a **golden oracle** used by glibc math regression tests. Test runners compare actual `tgamma` outputs/flags against these lines per type + rounding mode, including platform-specific expected exceptions (`xfail`).

### Risks / Fragility
- Highly sensitive to:
  - backend/compiler/libgcc numeric changes,
  - rounding-mode implementation details,
  - errno/underflow policy differences.
- `xfail:ibm128-libgcc` entries indicate known instability/limitations; if toolchain behavior shifts, expected-failure bookkeeping can go stale.
- Very strict textual expectations (hex literals + tags) can produce noisy diffs/failures for tiny ULP changes.

### Study Notes
- Clear sign/scale patterns around negative arguments: frequent underflow to zero/subnormals with mode-dependent last-bit differences.
- Around positive integers, outputs match gamma landmarks (`Γ(8)=5040`, `Γ(7)=720`, `Γ(6)=120`, `Γ(5)=24`, `Γ(4)=6`, `Γ(3)=2`, `Γ(2)=1`) with nearby perturbation tests to validate local slope and rounding.
- Chunk contains many boundary-like cases for extended formats (`intel96`/`m68k96`) near minimum exponent/subnormal regions, useful for underflow-path validation.

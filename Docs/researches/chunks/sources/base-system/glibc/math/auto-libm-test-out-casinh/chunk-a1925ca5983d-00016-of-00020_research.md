## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00016-of-00020)

### Purpose
This chunk is **generated expected-output data** for `casinh` libm tests (complex inverse hyperbolic sine), not implementation code.  
It captures per-platform/per-rounding expected results and exception behavior.

### Important symbols/configuration seen
- Function under test: `casinh`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status annotations:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure path)

### Dependencies and assumptions (from data shape)
- Depends on libm test harness that can:
  - set rounding mode,
  - execute typed variants,
  - compare exact hex-float real/imag outputs,
  - validate exceptions/errno.
- Depends on target long-double/128-bit backend behavior (`intel96`, `m68k96`, `ibm128`, `binary128`).

### Integration role
- Acts as a **golden baseline** for regression testing.
- Encodes numerically sensitive behavior around:
  - subnormals/tiny magnitudes (`p-1076`, `p-16388`, etc.),
  - signed zeros (`-0x0p+0`),
  - near-branch values around imaginary parts near `±1`,
  - sign combinations consistent with conjugation/odd-symmetry expectations.

### Risks / maintenance concerns
- High brittleness across toolchains and FP backends; many last-bit differences by rounding mode.
- `xfail:ibm128-libgcc` entries indicate known unresolved discrepancies that can mask regressions if overused.
- Underflow + errno expectations are ABI/runtime-sensitive and can drift with compiler/libgcc/libm changes.
- File size and density make manual review difficult; accidental baseline churn is hard to audit.

### Study notes
- Record format in this chunk is consistent with:
  - `= casinh <round> <type> <in_re> <in_im> : <out_re> <out_im> : <flags...>`
- Case header lines like `casinh <re> <im>` appear to delimit input scenario groups.
- This chunk is heavily focused on edge-case numerics rather than general-value coverage, suggesting other chunks likely hold broader domain cases.

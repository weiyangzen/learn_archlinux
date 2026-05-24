### `sources/base-system/glibc/math/auto-libm-test-out-casinh` (CHUNK `a1925ca5983d-00014-of-00020`)

**Purpose**
- This chunk is generated oracle data for `casinh` (complex inverse hyperbolic sine) in glibc/libm tests.
- It records expected outputs and floating-point exception expectations for many edge-case inputs across types and rounding modes.

**Important symbols/configuration seen**
- Function under test: `casinh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers: `inexact-ok`, `underflow`, `errno-erange-ok`, `xfail:ibm128-libgcc`.
- Test-case headers (e.g. `casinh ... ...`) separate input regions.

**Dependencies**
- Depends on glibc math test harness conventions for parsing these lines.
- Depends on target-specific long-double/quad behavior and libc/libgcc backend behavior (notably `ibm128` xfails).
- Implicitly tied to IEEE-754 rounding/exception semantics and errno policy in glibc tests.

**Integration role**
- Acts as reference output consumed by automated libm regression tests.
- Validates cross-architecture consistency and intentional differences at ulp-level boundaries.
- Captures expected behavior for signed zero, near-branch points (`~±1`, `~±0.ffff...p-4`), and subnormal tiny components (`p-1076`, `p-16388` scale).

**Risks / attention points**
- `xfail:ibm128-libgcc` entries indicate known platform/toolchain discrepancies; stale xfails can mask real regressions.
- Extremely dense ulp-sensitive data is brittle to formatter/parser changes.
- Mixed underflow+errno expectations vary by type/ABI; easy source of false positives if runtime FP environment differs.

**Study notes**
- Line schema is effectively: `= casinh <rounding> <type> <re_in> <im_in> : <re_out> <im_out> : <flags>`.
- This chunk heavily exercises symmetry/sign behavior (`±0`, `±re`, `±im`) and rounding-direction flips in the least significant bits.
- No algorithm implementation is shown here; this is oracle/output data only.

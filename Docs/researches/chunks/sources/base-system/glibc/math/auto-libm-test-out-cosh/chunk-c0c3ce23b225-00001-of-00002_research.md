### `sources/base-system/glibc/math/auto-libm-test-out-cosh` (CHUNK `00001/00002`)

**Purpose**
- Auto-generated expected-results dataset for `cosh` in glibc/libm tests.
- Encodes per-input, per-rounding-mode, per-floating-format reference outputs and expected status flags.

**Important symbols / configuration observed**
- Function under test: `cosh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Float formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/annotations: `inexact-ok`, `overflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`, `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc`.
- Inputs include literals and symbolic boundary cases: `0`, `-0`, `max`, `-max`, `min`, `-min`, `min_subnorm`, `-min_subnorm`, plus many threshold hex values.

**Dependencies**
- glibc math test harness that can parse this output grammar.
- IEEE-754 rounding control (`fenv`) and errno behavior checks.
- Multi-format floating support (especially platform-dependent `intel96`, `m68k96`, `ibm128`).
- Toolchain/libgcc behavior (explicit known expected failures for `ibm128-libgcc`).

**Integration role**
- Acts as an oracle file for regression testing `cosh` correctness and exception behavior across architectures/ABIs.
- Verifies not just numeric values, but rounding-direction sensitivity and overflow/errno semantics.

**Risks / fragility**
- Highly platform/toolchain sensitive; `xfail` markers indicate known non-portable behavior zones.
- Boundary-value tests near overflow cutoffs are brittle and can change with implementation or compiler/runtime details.
- Duplicate/near-duplicate threshold cases suggest high maintenance overhead if generation logic changes.
- This chunk ends mid-record, so full case coverage and file terminator checks require chunk `00002/00002`.

**Study notes**
- Strong symmetry coverage: many `x` and `-x` pairs confirm `cosh(-x) == cosh(x)` under all rounding modes.
- Near-zero behavior is explicit: most modes return exactly `1`, while upward rounding often bumps by 1 ULP.
- Overflow transition regions are densely sampled (notably around `0x2.c679...p+8` and `0x2.c5d377...p+12`), useful for pinpointing threshold logic in implementations.
- `ibm128` expectations are heavily guarded with `xfail`, marking a key portability hotspot.

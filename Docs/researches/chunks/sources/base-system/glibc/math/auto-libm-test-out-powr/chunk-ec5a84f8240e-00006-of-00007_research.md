## `sources/base-system/glibc/math/auto-libm-test-out-powr` (chunk `ec5a84f8240e-00006-of-00007`)

**Purpose**
- Generated oracle/output data for `powr` math tests in glibc `libm`.
- Encodes expected results for many input pairs, rounding modes, and FP formats.

**Important symbols/configuration seen in this chunk**
- Test case marker lines like `powr <x> <y>`.
- Result lines prefixed with `= powr <rounding> <format> ... : <expected> : <flags>`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/expectation flags: `inexact-ok`, `underflow`, `errno-erange`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.

**Dependencies and coupling**
- Depends on glibc/libm test harness conventions for parsing this text format.
- Tightly coupled to FP environment behavior (`fenv` rounding mode, underflow/errno handling) and architecture-specific long-double/128-bit implementations.

**Integration role**
- Acts as a cross-platform expected-results baseline for `powr`.
- Verifies numerics near sensitive regions: subnormal/underflow boundaries (`-972`, `-1024`, `-16384` scale), values near 1, and integer exponents (e.g., `10^-n`, near-1 powers).

**Risks / fragility**
- Very platform-sensitive; small backend/library differences can flip last-bit rounding or exception/errno expectations.
- `ibm128` entries include known expected failures (`xfail:ibm128-libgcc`), signaling non-uniform behavior across toolchains.
- Chunk is partial and ends mid-stream, so local interpretation must avoid assuming complete case blocks.

**Study notes**
- This segment is dominated by boundary-behavior validation, not generic correctness sampling.
- The file is data-only (no algorithm), but it reveals glibc’s contract surface for `powr`: exact bit patterns + FP exception semantics per type and rounding mode.

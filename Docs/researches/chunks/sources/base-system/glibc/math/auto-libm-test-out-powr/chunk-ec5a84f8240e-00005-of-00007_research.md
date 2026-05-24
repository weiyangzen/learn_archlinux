## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-powr` (chunk `ec5a84f8240e-00005-of-00007`)

- **Purpose:** This chunk is generated expected-output data for glibc/libm `powr` tests, not implementation code. It enumerates reference results for many input pairs, FP formats, and rounding modes.

- **What is being validated:**
  - `powr(x, y)` numeric result in hex-float form.
  - Behavior under all rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Exception/status expectations: `inexact-ok`, `underflow`, `errno-erange`, `errno-erange-ok`.
  - Architecture/format-specific behavior across `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.

- **Important symbols/configuration observed:**
  - Test labels grouping scenarios (examples): `powr 1.01 min_subnorm`, `powr 1.01 -min_subnorm`, `powr 2 -100000.0`, `powr 2 -1022.125`, `powr 0.5 16383.875`.
  - Platform-specific expectation gating: `xfail:ibm128-libgcc` appears repeatedly for some `ibm128` underflow paths.
  - Extremal exponents are heavily exercised (`-1076`, `-16448`, `-16496`, around `-1024`, `-16384`) to stress subnormal/underflow boundaries.

- **Dependencies (inferred from content):**
  - glibc/libm `powr` implementation plus FP environment control (rounding-mode switching).
  - Per-format floating ABI support (`long double` variants and `ibm128`).
  - `errno`/exception reporting path, and libgcc interactions for some `ibm128` cases.

- **Integration role in repository:**
  - Acts as oracle output consumed by the libm test harness; regressions are detected by diffing actual results against this file.
  - Encodes cross-target portability expectations and known expected failures.

- **Risks / maintenance concerns:**
  - Extremely brittle to tiny numerical/rounding changes; even 1-ULP shifts will fail comparisons.
  - `ibm128` has known unstable/toolchain-sensitive areas (`xfail:ibm128-libgcc`), so baseline updates must be controlled.
  - Because this is an auto-generated artifact, manual edits are high risk and can desynchronize from generator logic.
  - Chunk is partial (starts/ends mid-stream), so full scenario coverage/context is outside this slice.

- **Study notes:**
  - Strong pattern: for tiny positive exponents, most modes return exactly `0x1p+0`, while `upward` often returns the next representable value above 1.
  - For tiny negative exponents, downward/towardzero often land just below 1, with tonearest/upward tending to `1`.
  - Major focus is transition behavior at underflow boundaries for powers of 2 and reciprocal powers (`2` with large negative exponents, `0.5` with large positive exponents).

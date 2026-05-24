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

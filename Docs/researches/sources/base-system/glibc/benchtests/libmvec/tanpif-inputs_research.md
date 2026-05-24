# Research: sources/base-system/glibc/benchtests/libmvec/tanpif-inputs

Source group: `group-002254-b7c963b11ce3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/benchtests/libmvec/tanf-inputs`

- **Purpose:** Static benchmark input corpus for `tanf` in libmvec benchtests.
- **Important symbols/configuration:**  
  `## args: float`, `## ret: float`, `## includes: math.h`; comment says normally distributed random samples over float domain with mean `0`, stddev `5`.
- **Data characteristics:** Long list of hexadecimal float literals (both signs), mostly around small/moderate magnitudes with occasional larger exponents.
- **Dependencies:** Consumed by glibc benchtest input-loader machinery; relies on C float parsing and math headers.
- **Integration role:** Feeds repeatable scalar/vector `tanf` performance and behavior checks in the libmvec benchmark suite.
- **Risks:** Random-normal sampling is weak on targeted hard cases (values near `pi/2 + k*pi`, NaN/Inf/subnormals, exact boundary patterns), so performance/accuracy cliffs may be missed.
- **Study notes:** Pair this corpus with adversarial angle-reduction cases to better evaluate libmvec `tanf` robustness.

## FILE: `sources/base-system/glibc/benchtests/libmvec/tanh-inputs`

- **Purpose:** Benchmark input corpus for double-precision `tanh`.
- **Important symbols/configuration:**  
  `## args: double`, `## ret: double`, `## includes: math.h`; distribution comment: range `(-19, 19)`, mean `0`, stddev `2`.
- **Data characteristics:** Hexadecimal double literals centered near zero, spanning both linear and saturation regions of `tanh`.
- **Dependencies:** Same benchtest parsing pipeline; depends on double literal parsing and math library interfaces.
- **Integration role:** Drives deterministic libmvec `tanh` benchmarking across representative probabilistic inputs.
- **Risks:** Limited explicit edge coverage (NaN/Inf, signed zero stress, denormal-heavy zones, ulp-boundary-crafted points).
- **Study notes:** Good for realistic throughput profiling; complement with exact transition/saturation boundary vectors.

## FILE: `sources/base-system/glibc/benchtests/libmvec/tanhf-inputs`

- **Purpose:** Benchmark input corpus for single-precision `tanhf`.
- **Important symbols/configuration:**  
  `## args: float`, `## ret: float`, `## includes: math.h`; distribution comment: range `(-10, 10)`, mean `0`, stddev `2`.
- **Data characteristics:** Hexadecimal float literals similar in shape to `tanh-inputs` but narrower range, appropriate for float saturation behavior.
- **Dependencies:** Uses the same benchmark input format/parser used by libmvec benchtests.
- **Integration role:** Provides reproducible float-domain workload for `tanhf` scalar/vector performance checks.
- **Risks:** As with `tanh-inputs`, lacks directed corner-case sets; random data may under-sample tricky rounding and special-value behavior.
- **Study notes:** Useful baseline corpus; add dedicated special-case vectors when validating correctness claims.

## FILE: `sources/base-system/glibc/benchtests/libmvec/tanpi-inputs`

- **Purpose:** Input corpus for `tanpi` benchmark path.
- **Important symbols/configuration:**  
  `## args: double`, `## ret: double`, `## includes: math.h`; only value present is `0.0`.
- **Data characteristics:** Trivial singleton dataset.
- **Dependencies:** Same benchmark loader; tanpi implementation path in libmvec/glibc.
- **Integration role:** Likely smoke-path placeholder rather than meaningful performance characterization.
- **Risks:** Near-zero coverage; cannot represent periodic singularities, argument-reduction complexity, or branch behavior.
- **Study notes:** Expand with values near integers/half-integers (`n`, `n+0.5`) and large-magnitude arguments.

## FILE: `sources/base-system/glibc/benchtests/libmvec/tanpif-inputs`

- **Purpose:** Input corpus for `tanpif` benchmark path.
- **Important symbols/configuration:**  
  `## args: float`, `## ret: float`, `## includes: math.h`; only value present is `0.0`.
- **Data characteristics:** Singleton float dataset.
- **Dependencies:** Bench input parser + float tanpi implementation path.
- **Integration role:** Basic invocation coverage only.
- **Risks:** No statistical or edge-case representativeness; unusable for serious throughput/accuracy assessment.
- **Study notes:** Should mirror `tanpi` improvements with float-focused boundary and precision-stress cases.


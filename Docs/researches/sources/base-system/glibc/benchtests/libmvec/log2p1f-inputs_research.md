# Research: sources/base-system/glibc/benchtests/libmvec/log2p1f-inputs

Source group: `group-002247-01c633989a7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/benchtests/libmvec/log2p1f-inputs`

- **Purpose:** Static benchmark input corpus for `log2p1f` (`log2(1+x)` on `float`) in glibc `benchtests/libmvec`.
- **Important configuration/symbols:**  
  - `## args: float`  
  - `## ret: float`  
  - `## includes: math.h`  
  - Commented generator profile: normal distribution over `(-1, 3.4e+38)`, mean `0`, stddev `50`.
- **Data characteristics:** Large list of C99 hex float literals, mostly positive large magnitudes, with periodic negative samples (e.g., around `-0.5` to `-0.9` range), consistent with exercising `x > -1` domain boundary behavior.
- **Dependencies:** Depends on benchtest parser accepting this header format and hex-float literals; runtime math implementation from `<math.h>`/libm.
- **Integration role:** Feeds reproducible operand stream into libmvec benchmark harness for throughput/latency measurement of vector/scalar `log2p1f` paths.
- **Risks / gaps:**  
  - Random-like distribution is good for average-path timing but may underrepresent strict edge cases (`x≈-1`, denormals, `NaN`, `Inf`, exact `-1`).  
  - Very large values dominate typical magnitude, potentially biasing benchmark toward exponent-handling fast paths rather than near-singularity behavior.
- **Study notes:** Check companion benchmark driver to confirm whether exceptional values are tested elsewhere; if not, add a targeted edge-case dataset for correctness/perf cliffs near `x -> -1`.

### FILE: `sources/base-system/glibc/benchtests/libmvec/logf-inputs`

- **Purpose:** Static benchmark input corpus for `logf` on `float` in glibc `benchtests/libmvec`.
- **Important configuration/symbols:**  
  - `## args: float`  
  - `## ret: float`  
  - `## includes: math.h`  
  - Commented generator profile: normal distribution over `(0, 3.4e+38)`, mean `1`, stddev `50`.
- **Data characteristics:** C99 hex float literals spanning broad positive range, including many very large finite values (high exponents), matching `logf`’s valid real domain (`x>0`).
- **Dependencies:** Same benchtest metadata parser and `<math.h>` linkage expectations; relies on harness to consume file order deterministically.
- **Integration role:** Provides deterministic, high-volume input stream for performance benchmarking of `logf` implementations (including libmvec vectorized paths where applicable).
- **Risks / gaps:**  
  - No explicit non-positive values (by design), so domain-error handling cost/path is not measured here.  
  - Potentially sparse coverage of tiny positives/subnormals and exact powers-of-two, which can be performance/accuracy-sensitive.
- **Study notes:** Pair this corpus with a focused “edge/exception” corpus (`0`, subnormals, `Inf`, `NaN`, exact boundaries) to separate average-case throughput from corner-case behavior.


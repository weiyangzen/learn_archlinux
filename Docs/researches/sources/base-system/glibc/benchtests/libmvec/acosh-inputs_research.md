# Research: sources/base-system/glibc/benchtests/libmvec/acosh-inputs

Source group: `group-002228-35451b5a02b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/benchtests/libmvec/acos-inputs`

- **Purpose:** Input corpus for benchmarking `acos(double)` in libmvec benchtests.
- **Important symbols/config:**  
  `## args: double`, `## ret: double`, `## includes: math.h` define signature/context for the bench driver.  
  The body is hexadecimal floating-point literals (C-style), mostly within `(-1, 1)`.  
  Comment states normally distributed random inputs with mean `0`, stddev `1`.
- **Dependencies:** Depends on the benchtest parser understanding the metadata header and on `<math.h>` for `acos`.
- **Integration role:** Provides deterministic, precomputed numeric workload for performance/accuracy comparisons of scalar/vector `acos` paths.
- **Risks/limitations:**  
  Heavy concentration in central range may underrepresent boundary behavior near `-1`/`1`.  
  No explicit NaN/Inf/out-of-domain cases, so exceptional-path behavior is not stressed.  
  Commented distribution is likely “sampled then constrained to domain,” not a pure normal on all reals.
- **Study notes:** Good file for testing typical-path throughput and reproducibility; pair with separate edge-case datasets if validating robustness.

---

## FILE: `sources/base-system/glibc/benchtests/libmvec/acosf-inputs`

- **Purpose:** Input corpus for benchmarking `acosf(float)` in libmvec benchtests.
- **Important symbols/config:**  
  `## args: float`, `## ret: float`, `## includes: math.h`.  
  Hex float literals in `(-1, 1)`, with the same distribution comment as the double file.
- **Dependencies:** Same parser/header contract as other bench input files; `<math.h>` for `acosf`.
- **Integration role:** Float-precision counterpart to `acos-inputs`; used to benchmark single-precision vector/scalar implementations.
- **Risks/limitations:**  
  Values appear to be rounded versions of the double corpus, so statistical structure is highly correlated across float/double benches.  
  Lacks explicit special values and out-of-domain inputs.
- **Study notes:** Useful for cross-precision comparison (`acos` vs `acosf`) while keeping near-identical workload shape; less useful for stress-testing error handling.

---

## FILE: `sources/base-system/glibc/benchtests/libmvec/acosh-inputs`

- **Purpose:** Input corpus for benchmarking `acosh(double)` in libmvec benchtests.
- **Important symbols/config:**  
  `## args: double`, `## ret: double`, `## includes: math.h`.  
  Hex float literals all `> 1` (domain-valid for `acosh`), spanning from near 1 to very large magnitudes (`~1.8e+308` per comment).
- **Dependencies:** Benchtest metadata parser and `<math.h>` `acosh`.
- **Integration role:** Exercises `acosh` over wide dynamic range, including very large exponents relevant to asymptotic implementations.
- **Risks/limitations:**  
  Wide-range random data may still miss carefully targeted near-1 cancellation hotspots and extreme corner vectors unless separately added.  
  No invalid-domain samples (`x < 1`) or NaN/Inf behavioral checks.
- **Study notes:** Strong for throughput across realistic magnitudes and large-value code paths; combine with dedicated near-1 and exceptional-case suites for full coverage.


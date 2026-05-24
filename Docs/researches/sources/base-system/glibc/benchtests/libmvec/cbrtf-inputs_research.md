# Research: sources/base-system/glibc/benchtests/libmvec/cbrtf-inputs

Source group: `group-002235-3b879e635022`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/benchtests/libmvec/cbrt-inputs`

- **Purpose:** Deterministic input corpus for benchmarking `cbrt` on `double` in glibc `benchtests/libmvec`.
- **Important symbols/config:**  
  - `## args: double`  
  - `## ret: double`  
  - `## includes: math.h`  
  - Distribution note: normal random inputs, range `(-1.8e+308, 1.8e+308)`, mean `0`, stddev `10`.
- **Dependencies:** Consumed by the benchtests input parser; values are C99 hex floating literals (`0x...p...`) and must remain parseable/ordered.
- **Integration role:** Feeds performance runs for scalar/vector math paths, shaping throughput/latency results and branch behavior in `cbrt` implementations.
- **Risks:**  
  - No explicit special-value coverage visible (NaN, Inf, signed zero, exact subnormal edge cases).  
  - Large static list is fragile for manual edits; one malformed literal can break runs.  
  - Changing ordering/content harms comparability with historical benchmark baselines.
- **Study notes:** This file appears paired with `cbrtf-inputs` (same sequence at reduced precision), suggesting shared generation and cross-type comparability.

---

### `sources/base-system/glibc/benchtests/libmvec/cbrtf-inputs`

- **Purpose:** Deterministic input corpus for benchmarking `cbrtf` on `float`.
- **Important symbols/config:**  
  - `## args: float`  
  - `## ret: float`  
  - `## includes: math.h`  
  - Distribution note: normal random inputs, range `(-3.4e+38, 3.4e+38)`, mean `0`, stddev `10`.
- **Dependencies:** Same parser format expectations as double corpus; relies on valid hex-float text literals.
- **Integration role:** Drives single-precision vector/scalar benchmark coverage for libmvec `cbrtf`.
- **Risks:**  
  - Sequence strongly matches `cbrt-inputs` with float rounding, so statistical independence from double corpus is low.  
  - Missing explicit pathological-point set can hide precision/corner regressions.  
  - Any literal truncation/format inconsistency can skew or invalidate results.
- **Study notes:** Good file to validate cast-based generation (`double` corpus → `float` corpus); useful for reproducible type-to-type benchmark comparisons.

---

### `sources/base-system/glibc/benchtests/libmvec/cos-inputs`

- **Purpose:** Deterministic input corpus for benchmarking `cos` on `double`.
- **Important symbols/config:**  
  - `## args: double`  
  - `## ret: double`  
  - `## includes: math.h`  
  - Distribution note: normal random inputs, range `(-1.8e+308, 1.8e+308)`, mean `0`, stddev `5`.
- **Dependencies:** Benchtests parser and C99 hex-float decoding; function prototype context comes from `math.h`.
- **Integration role:** Supplies workload for cosine benchmarking, including argument-reduction paths and core polynomial regions.
- **Risks:**  
  - With stddev `5`, mass is concentrated near zero; sparse tails may under-stress very-large-argument reduction.  
  - No explicit crafted points near sensitive boundaries (`k*pi/2`, NaN/Inf) visible.  
  - Correlated generation pattern with other files can limit cross-function diversity.
- **Study notes:** Early values track `cbrt-inputs` at roughly half scale, indicating common seed/pipeline with function-specific distribution parameters.


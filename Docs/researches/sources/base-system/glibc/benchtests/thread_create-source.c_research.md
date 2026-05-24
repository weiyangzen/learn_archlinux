# Research: sources/base-system/glibc/benchtests/thread_create-source.c

Source group: `group-002227-efc44db083d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/benchtests/tanpi-inputs`
- **Purpose**: Double-precision benchmark dataset for `tanpi` (`tan(πx)` style function), stressing random inputs.
- **Important symbols/config**:  
  - Metadata: `## args: double`, `## ret: double`, `## includes : math.h`  
  - Workload tag: `## name: workload-core-math1`  
  - Input range note: random values in `[-2π, 2π]` (encoded as hex FP literals).
- **Dependencies**: Consumed by glibc benchtests math harness using `<math.h>`.
- **Integration role**: Provides reproducible, parser-friendly test vectors for throughput/latency comparison of `tanpi` implementations.
- **Risks**:  
  - Range is broad but finite; may underrepresent very large-argument reduction behavior.  
  - Random-only mix may miss targeted pathological points (exact half-integers, near poles).
- **Study notes**: Hex float literals preserve exact bit patterns and avoid decimal parse drift across toolchains.

### FILE: `sources/base-system/glibc/benchtests/tanpif-inputs`
- **Purpose**: Single-precision benchmark dataset for `tanpif`.
- **Important symbols/config**:  
  - Metadata: `args/ret: float`, `includes: math.h`  
  - Workload tag: `workload-random`  
  - Range note: random inputs in `[-4, 4]`.
- **Dependencies**: Float math bench harness in glibc.
- **Integration role**: Float counterpart to `tanpi-inputs`, used to compare scalar float implementation behavior and performance.
- **Risks**:  
  - Range differs from double dataset (`[-4,4]` vs `[-2π,2π]`), so cross-precision comparisons are not perfectly apples-to-apples.  
  - Random corpus may miss edge-triggering ulp cases near discontinuities.
- **Study notes**: Very large corpus size is useful for stable benchmark averages and branch-pattern smoothing.

### FILE: `sources/base-system/glibc/benchtests/tgamma-inputs`
- **Purpose**: Double-precision benchmark inputs for `tgamma`.
- **Important symbols/config**:  
  - Metadata: `args/ret: double`, `includes: math.h`, `name: workload-random`  
  - Domain note: random inputs in `[0, b]`, where `b` is smallest value such that `tgamma` rounds to `+Inf` (nearest).
- **Dependencies**: `tgamma` bench path in math harness.
- **Integration role**: Targets pre-overflow region, measuring heavy-growth regime performance without mostly saturating to infinity.
- **Risks**:  
  - Excludes negatives/poles and NaN/Inf handling paths.  
  - Behavior near overflow threshold is platform-sensitive (rounding mode/implementation nuances).
- **Study notes**: The explicit threshold definition is key for reproducibility of “just-before-overflow” workloads.

### FILE: `sources/base-system/glibc/benchtests/tgammaf-inputs`
- **Purpose**: Float benchmark inputs for `tgammaf`.
- **Important symbols/config**:  
  - Metadata: `args/ret: float`, `includes: math.h`, `name: workload-random`  
  - Domain note: random inputs in `[-a, a)` where `a` is smallest value such that `tgammaf` rounds to `+Inf`.
- **Dependencies**: `tgammaf` bench harness.
- **Integration role**: Exercises both positive and negative float-domain behavior near representable overflow limits.
- **Risks**:  
  - Negative-domain sampling can approach singularities; benchmark may include extreme magnitudes that dominate timing variability.  
  - No explicit stratification by problematic regions (integers/near-integers on negative side).
- **Study notes**: Compared with `tgamma-inputs`, this set is sign-symmetric and covers a broader behavioral surface.

### FILE: `sources/base-system/glibc/benchtests/thread_create-inputs`
- **Purpose**: Parameter sets for pthread creation benchmark.
- **Important symbols/config**:  
  - Signature: `## args: int:size_t:size_t`  
  - Init hook: `thread_create_init`  
  - Source binding: `## include-sources: thread_create-source.c`  
  - Cases: four named workloads combining stack pages `{1024, 2048}` and guard pages `{1,2}`, always `nthreads=32`.
- **Dependencies**: `<pthread.h>` and companion C source implementing benchmark logic.
- **Integration role**: Supplies matrix of stack/guard settings to drive controlled thread-creation cost measurements.
- **Risks**:  
  - Narrow parameter space (fixed thread count, only 4 combinations).  
  - Large stack multipliers may behave differently under system memory pressure.
- **Study notes**: Names encode config clearly, useful for benchmark result labeling.

### FILE: `sources/base-system/glibc/benchtests/thread_create-source.c`
- **Purpose**: Implements pthread creation benchmark function and initialization.
- **Important symbols/config**:  
  - `static size_t pgsize;`  
  - `thread_create_init()` sets `pgsize = sysconf(_SC_PAGESIZE)`.  
  - `thread_dummy()` trivial thread routine returning `NULL`.  
  - `thread_create(int nthreads, size_t stacksize, size_t guardsize)`:
    - initializes `pthread_attr_t` via `xpthread_attr_init`,
    - scales stack/guard from pages to bytes,
    - sets attrs via `xpthread_attr_setstacksize`, `xpthread_attr_setguardsize`,
    - creates `nthreads` into VLA `pthread_t ts[nthreads]`,
    - joins all threads.
- **Dependencies**: `<unistd.h>`, `<support/xthread.h>` wrappers, pthread attrs/creation/join.
- **Integration role**: Execution backend referenced by `thread_create-inputs`; wrappers likely enforce fail-fast behavior in bench environment.
- **Risks**:  
  - VLA size depends on input `nthreads`; very large values could stress stack.  
  - No per-thread work beyond creation/join, so benchmark isolates creation overhead but not scheduling/worker startup costs.
- **Study notes**: Page-based config in input file is converted at runtime, keeping inputs portable across page sizes.

### FILE: `sources/base-system/glibc/benchtests/trunc-inputs`
- **Purpose**: Small deterministic double test set for `trunc`.
- **Important symbols/config**:  
  - Metadata: `args/ret: double`, `includes: math.h`  
  - Values include signed zero, tiny fractions, near-integers, moderate/large magnitudes (`1e15`, `-1e30`, `1e200`).
- **Dependencies**: `<math.h>` trunc benchmark harness.
- **Integration role**: Sanity/perf micro-workload covering sign handling and magnitude scaling for truncation toward zero.
- **Risks**:  
  - Sparse set; not statistically representative for throughput benchmarking.  
  - No NaN/Inf/subnormal-explicit cases.
- **Study notes**: Presence of `-0.0` is important for sign-preservation behavior checks.

### FILE: `sources/base-system/glibc/benchtests/truncf-inputs`
- **Purpose**: Float analogue of trunc benchmark inputs.
- **Important symbols/config**:  
  - Metadata: `args/ret: float`, `includes: math.h`  
  - Same structure as double set, with `f` suffix literals and large exponents (`1e15f`, `-1e30f`).
- **Dependencies**: Float trunc path in math harness.
- **Integration role**: Cross-precision comparison point for trunc behavior and performance.
- **Risks**:  
  - Very large decimal literals may already be coarse in float; limited sensitivity to nuanced rounding boundaries.  
  - Sparse dataset limits broad perf conclusions.
- **Study notes**: Useful as a quick correctness/perf smoke set rather than exhaustive numeric stress.

### FILE: `sources/base-system/glibc/benchtests/y0-inputs`
- **Purpose**: Randomized double inputs for Bessel `y0`.
- **Important symbols/config**:  
  - Metadata: `args/ret: double`, `includes: math.h`  
  - Generation note: `x * 2^e`, with `x in [1/2,1]`, `e in [-1073,1024]`.
- **Dependencies**: `y0` bench harness in libm benchtests.
- **Integration role**: Extremely wide dynamic-range sampling to stress algorithmic regions (tiny to huge magnitudes).
- **Risks**:  
  - Includes many values where special asymptotics or underflow/overflow-adjacent behavior dominates; timing variance may be high.  
  - Input rule describes positive magnitudes; domain exclusions are implicit and should be confirmed in harness.
- **Study notes**: The exponent span is near full double range, making this valuable for robustness/perf regression detection.

### FILE: `sources/base-system/glibc/benchtests/y1-inputs`
- **Purpose**: Randomized double inputs for Bessel `y1`.
- **Important symbols/config**:  
  - Metadata: `args/ret: double`, `includes: math.h`  
  - Same generation model as `y0-inputs`: `x * 2^e`, `x in [1/2,1]`, `e in [-1073,1024]`.
- **Dependencies**: `y1` bench harness.
- **Integration role**: Companion workload to `y0`, enabling function-specific perf/correctness profiling across the same scale distribution.
- **Risks**:  
  - Random broad-spectrum data may dilute targeted corner analysis near singular behavior.  
  - As with `y0`, benchmark noise can increase when mixing drastically different exponent regimes.
- **Study notes**: Best read together with `y0-inputs` to compare shared infrastructure but function-specific implementation effects.


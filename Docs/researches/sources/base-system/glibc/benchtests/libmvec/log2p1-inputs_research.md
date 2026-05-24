# Research: sources/base-system/glibc/benchtests/libmvec/log2p1-inputs

Source group: `group-002246-043b7325dec6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/benchtests/libmvec/log2-inputs`

- **Purpose**: Static benchmark input corpus for `log2` (double-precision) in glibc `benchtests/libmvec`; enables deterministic, repeatable performance runs without runtime RNG.
- **Important symbols/configuration**:
  - `## args: double`
  - `## ret: double`
  - `## includes: math.h`
  - Distribution note: normally distributed random inputs, constrained to `(0, 1.8e+308)`, mean `1`, stddev `50`.
  - Body is a large list of hexadecimal floating-point literals.
- **Dependencies**: Consumed by the benchtest input loader/harness that understands this metadata format and feeds libm/libmvec call sites; includes `math.h` for function prototypes/types in generated benchmark code.
- **Integration role**: Provides a fixed workload for scalar/vector math benchmarking of `log2`, helping compare implementations/architectures under the same input stream.
- **Risks**:
  - Domain safety must hold (`x > 0`); any bad entry would trigger `log2` domain handling and distort benchmark timing.
  - Distribution is wide/heavy-tailed (many large exponents), which may under-represent edge regions near `0+` and near `1` relative to some real workloads.
  - Very large corpus size can introduce cache/I/O effects that mix with pure compute timing.
- **Study notes**:
  - Verify min/max and strict positivity.
  - Check sample count consistency against harness expectations.
  - Quantify bucket coverage (near powers of two, near `1.0`, tiny positives) if you need workload representativeness analysis.

## FILE: `sources/base-system/glibc/benchtests/libmvec/log2f-inputs`

- **Purpose**: Float-precision companion corpus for benchmarking `log2f` in libmvec benchmarks.
- **Important symbols/configuration**:
  - `## args: float`
  - `## ret: float`
  - `## includes: math.h`
  - Distribution note mirrors double case but float range `(0, 3.4e+38)`.
  - Hex float literals are visibly quantized/rounded versus the double corpus.
- **Dependencies**: Same benchmark parser/driver path as above, but routed to single-precision call paths (`log2f` vector/scalar kernels).
- **Integration role**: Ensures reproducible `float` workload, allowing apples-to-apples perf comparison across float implementations and CPU vector paths.
- **Risks**:
  - Domain requirement remains strict (`x > 0`).
  - Float rounding reduces entropy and can increase repeated/near-repeated values, potentially changing branch/polynomial-path behavior versus double.
  - If generated from the double list, correlation may reduce diversity of independent float-specific edge cases.
- **Study notes**:
  - Compare entry-by-entry with `log2-inputs` to confirm intended cast/rounding relationship.
  - Check for accidental zeros/subnormals if domain-boundary behavior is under study.
  - Use histogram by exponent/mantissa bins to assess float-path coverage.

## FILE: `sources/base-system/glibc/benchtests/libmvec/log2p1-inputs`

- **Purpose**: Deterministic benchmark input corpus for `log2p1` (`log2(1+x)`, double-precision), including negative values near the lower domain boundary.
- **Important symbols/configuration**:
  - `## args: double`
  - `## ret: double`
  - `## includes: math.h`
  - Distribution note: normal inputs in `(-1, 1.8e+308)`, mean `0`, stddev `50`.
  - Large hex-float list includes both positive and negative literals.
- **Dependencies**: Same benchtest loader/metadata parser and libm/libmvec benchmark harness; `math.h` symbols for compilation.
- **Integration role**: Exercises `log2p1` paths where argument reduction and domain checks differ from plain `log2`, especially for `x` near `0` and negative `x`.
- **Risks**:
  - Domain boundary is critical (`x > -1`); any `<= -1` entry would trigger invalid-domain behavior and pollute perf data.
  - Wide distribution may place heavy weight on large positives while only sparsely sampling near `x = -1` and tiny `x`, which are often numerically sensitive.
  - Mixed-sign corpus can produce different microarchitectural behavior than strictly positive `log2` sets.
- **Study notes**:
  - Validate strict lower-bound margin (`min(x) > -1`) and count of near-boundary negatives.
  - Measure density around `x≈0` and `x≈-1` for accuracy/perf investigations.
  - If needed, derive targeted supplemental corpora for boundary-focused benchmarking.


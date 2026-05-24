# Research: sources/base-system/glibc/benchtests/libmvec/log10p1-inputs

Source group: `group-002244-317b049bf1d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/benchtests/libmvec/log10-inputs`

- **Purpose**: Input corpus for `libmvec` `log10(double)` benchtests.
- **Important symbols/config**:
  - `## args: double`, `## ret: double`, `## includes: math.h`
  - C99 hex-float literals, one input per line.
  - Commented generation profile: normal distribution, positive domain `(0, 1.8e+308)`, mean `1`, stddev `50`.
- **Dependencies**: Consumed by glibc benchtest input loader and `math.h`-declared `log10`; tightly coupled to bench harness file format.
- **Integration role**: Feeds repeatable, pre-generated scalar/vector benchmark runs for double-precision base-10 log in `benchtests/libmvec`.
- **Risks / gaps**:
  - Distribution is centered near small/medium magnitudes; edge-domain stress (subnormals, exact powers of 10, near-overflow, NaN/Inf) is not represented here.
  - Domain-invalid values are intentionally absent, so error-path behavior is not exercised by this dataset.
- **Study notes**:
  - Data appears deterministic/static (not generated at runtime), which improves benchmark reproducibility.
  - Hex literals avoid decimal parsing ambiguity and preserve exact binary inputs.

---

## `sources/base-system/glibc/benchtests/libmvec/log10f-inputs`

- **Purpose**: Input corpus for `libmvec` `log10f(float)` benchtests.
- **Important symbols/config**:
  - `## args: float`, `## ret: float`, `## includes: math.h`
  - Same file structure as double variant, but float-precision hex literals.
  - Generation comment: positive range `(0, 3.4e+38)`, mean `1`, stddev `50`.
- **Dependencies**: Bench harness parser + `math.h` `log10f`; format compatibility with other `benchtests/libmvec/*-inputs` files.
- **Integration role**: Float-precision companion to `log10-inputs`, enabling precision-specific performance and implementation comparisons.
- **Risks / gaps**:
  - Similar coverage bias as double file (mostly typical positive values, limited adversarial numerics).
  - No NaN/Inf/zero/negative-domain cases; exceptional handling is outside this corpus.
- **Study notes**:
  - Sequence aligns with the double dataset style, likely same random stream quantized to float.
  - Useful for isolating precision effects without changing workload shape.

---

## `sources/base-system/glibc/benchtests/libmvec/log10p1-inputs`

- **Purpose**: Input corpus for `libmvec` `log10p1(double)` (i.e., `log10(1+x)`) benchtests.
- **Important symbols/config**:
  - `## args: double`, `## ret: double`, `## includes: math.h`
  - Domain-aware profile in comment: `(-1, 1.8e+308)`, mean `0`, stddev `50`.
  - Includes both positive and negative values, with negatives constrained above `-1`.
- **Dependencies**: Bench loader/parser, `math.h` entry point for `log10p1` implementation path in libmvec.
- **Integration role**: Exercises the shifted-log workload where cancellation/accuracy near `x≈0` and domain boundary `x→-1+` matter.
- **Risks / gaps**:
  - Normal distribution with large stddev likely under-samples the numerically sensitive boundary `x≈-1` and tiny `|x|` neighborhoods unless explicitly curated elsewhere.
  - No invalid `x<=-1` samples, so domain-error behavior is not benchmarked here.
- **Study notes**:
  - Presence of negative samples distinguishes it from `log10`/`log10f` datasets and is the key behavioral difference.
  - Hex-float encoding again supports exact reproducible binary inputs.


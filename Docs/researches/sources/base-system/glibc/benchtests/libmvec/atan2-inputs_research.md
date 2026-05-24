# Research: sources/base-system/glibc/benchtests/libmvec/atan2-inputs

Source group: `group-002232-fb3a352d9b53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/benchtests/libmvec/atan2-inputs`

**Purpose**
- Static input corpus for benchmarking `atan2` in glibc `benchtests/libmvec`.
- Supplies deterministic `(arg1, arg2)` double pairs so runs are reproducible across machines/versions.

**Important symbols / configuration**
- `## args: double:double` → function takes two `double` arguments.
- `## ret: double` → expected return type is `double`.
- `## includes: math.h` → benchmark unit includes math declarations.
- Distribution note declares normally distributed random inputs over near-full double range, with mean `0,0` and stddev `4,4`.
- Data rows are C-style hexadecimal floating literals (`0x1...p±e`), comma-separated pairs.

**Dependencies**
- Direct: C math interface (`math.h`), parser/loader used by bench harness for this metadata+pair format.
- Implicit: libm/vector benchmark driver that maps this file to the `atan2` benchmark case.

**Integration role**
- Feeds the `atan2` benchmark path (likely scalar baseline + vectorized `libmvec` variants) with fixed inputs.
- Enables consistent performance and result-comparison runs without runtime RNG variability.

**Risks / limitations**
- Random-heavy corpus may under-cover semantic edge cases critical to `atan2`: signed zero behavior, exact axis points, infinities, NaNs, denormals.
- Declared huge range vs observed mostly moderate magnitudes suggests tail coverage is sparse; extreme-path robustness may be weakly exercised.
- Large plaintext corpus can add parse/I/O overhead in benchmark startup if not cached/preprocessed.

**Study notes**
- For correctness-focused study, pair this corpus with targeted edge-case vectors (quadrant boundaries and IEEE-754 special values).
- Confirm argument order in harness (`atan2(y, x)` semantics) before interpreting failures.
- If performance variance appears, separate parsing time from function timing to avoid measurement contamination.


### `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `00002-of-00017`)

**Purpose**
- This chunk is golden/output data for `pow` conformance tests in glibc’s libm test pipeline.
- It records expected results across rounding modes, floating formats, and edge-case inputs (especially huge-magnitude exponents).

**Important symbols / configuration tokens**
- Operation and mode tags: `pow`, `downward`, `tonearest`, `towardzero`, `upward`.
- FP format tags: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Verdict/exception tags: `inexact-ok`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`.
- Known expected failures: `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc`.

**What this chunk is testing**
- Sign/parity behavior for negative bases, especially `pow(-1.0, huge_exponent)` and `pow(-2.0, huge_exponent)`.
- Boundary behavior near representability limits (values around `2^52`, `2^64`, `2^104`, `2^112`, `max`).
- Directed-rounding effects at underflow/overflow boundaries, including smallest subnormal outputs in upward/downward modes.

**Dependencies / coupling**
- Coupled to libm `pow` implementation behavior, IEEE-754 rounding semantics, errno/exception policy, and target-specific long-double formats/toolchains.
- Explicitly coupled to `ibm128` + `libgcc` quirks via `xfail` annotations.

**Integration role**
- Acts as a baseline artifact consumed by automated test comparison; regressions are detected as diffs against these expected lines.
- Encodes cross-architecture expectations in a single normalized text format.

**Risks**
- `xfail` entries can hide newly introduced regressions if not periodically revalidated.
- Extremely dense numeric fixtures are hard to review manually; maintenance errors are easy.
- Architecture/toolchain drift (especially extended precision and `ibm128`) can create noisy failures or stale expectations.

**Study notes**
- The chunk is mostly structured triplets: input case header, then per-format/per-rounding expected lines.
- Repeated patterns show deterministic parity/sign rules for negative bases and integer-like exponents.
- This is a partial view (chunk ends mid-record), so full scenario grouping/context requires adjacent chunks.

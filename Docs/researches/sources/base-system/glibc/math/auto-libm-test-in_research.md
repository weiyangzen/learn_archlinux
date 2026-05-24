# Research: sources/base-system/glibc/math/auto-libm-test-in

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-in`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-in/chunk-921291145de5-00001-of-00002_research.md` |
| 2 | 262144-281952 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-in/chunk-921291145de5-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-921291145de5-00001-of-00002`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-in` (bytes 0–262144)

### Purpose
This chunk is a large declarative test-vector corpus for glibc `libm`, consumed by `gen-auto-libm-tests.c` to generate executable accuracy/behavior tests. It focuses on edge-case coverage, rounding behavior, exceptions, and platform-specific known deviations.

### Important symbols / configuration patterns
- **Operation-first line format:** `func arg... [annotations]`  
  Examples in chunk: unary (`acos x`), binary (`add a b`), ternary (`fma a b c`), complex-arg pairs (`cacos re im`), mixed integer exponent ops (`pown x n`, `rootn x n`).
- **Special symbolic constants:** `min`, `max`, `min_subnorm`, `inf`, `pi`, `e`, signed zero forms (`0`, `-0`).
- **Per-case metadata tags:**
  - `xfail`, `xfail-rounding:<target>`
  - `missing-underflow:arg-ibm128`
  - `missing-errno`
  - `ignore-zero-inf-sign`
- **Architecture/format notes in comments:** many “larger error bounds on x86_64” markers for `binary32`, `binary64`, `binary128`, `ldbl-96`, plus occasional `libmvec/avx512` notes.
- **Stress domains covered:** transcendental, inverse trig/hyperbolic, complex functions, exp/log families, pow variants (`pow`, `pown`, `powr`), fused operations (`fma`), Bessel (`j0/j1/jn`), gamma/log-gamma, root/sqrt/rsqrt, and basic arithmetic ops (`add/sub/mul/div`).

### Dependencies
- **Direct generator dependency:** `gen-auto-libm-tests.c` parsing this input format.
- **Test harness dependency:** generated tests rely on glibc libm runtime + floating environment behavior.
- **Format/ABI dependence:** cases explicitly target format widths and ABI variants (notably `ibm128-libgcc`, `intel96`, `m68k96`, `binary128`).

### Integration role
- Serves as the **single dense source of numeric edge cases** feeding auto-generated libm conformance/ULP tests.
- Encodes both:
  - **expected math-behavior invariants** (sign rules, branch-cut behavior, zero/infinity handling), and
  - **known implementation limitations** (documented via `xfail*`/`missing-*` annotations).

### Risks / maintenance concerns
- **High fragility to parser assumptions:** free-form comments + mixed annotation tokens require strict parser compatibility.
- **Annotation drift risk:** platform-specific `xfail` and `missing-*` tags can become stale as implementations improve/regress.
- **Coverage asymmetry risk:** huge manual corpus may overfit known historical bugs while missing newer failure modes.
- **Review difficulty:** very large repetitive blocks (especially complex/`pow*` families) make accidental duplication or omission hard to detect.

### Study notes
- Chunk appears to be **first half** of the file and ends mid-`tan` case list; conclusions are partial.
- Repeated “threshold-adjacent” values (just-above/below representable boundaries) are intentional for double-rounding and underflow-before/after-rounding checks.
- Comments are critical context: many lines only make sense with nearby rationale notes (e.g., format-width constructions, overflow-edge probes).

### Chunk 2: `chunk-921291145de5-00002-of-00002`

## `sources/base-system/glibc/math/auto-libm-test-in` (chunk `00002/00002`)

**Purpose**
- This chunk is a test-vector specification segment for libm conformance/accuracy testing.
- It enumerates input cases for `tan`, `tanh`, `tanpi`, `tgamma`, `y0`, `y1`, and `yn`, including extreme magnitudes, subnormals, and boundary-adjacent hex floats.

**Important Symbols / Configuration**
- Per-line call patterns: `func arg...` (e.g., `yn 3 0.125`, `tgamma -0x6e6...`).
- Special input tokens: `max`, `min`, `min_subnorm`, signed zeros, huge exponents (`0x1p-10000`, `0x1p16383`).
- Expectation modifiers embedded inline:
  - `xfail:...`
  - `xfail-rounding:...`
  - `spurious-overflow:...`
- Comments mark known weak points and platform quirks (x86_64, `ldbl-96`, `binary32`, Bugzilla refs like `BZ #16492`, `BZ #27670`).

**Dependencies**
- Depends on libm implementations of listed functions and behavior under IEEE-754 edge conditions.
- Depends on target floating formats/ABIs called out in annotations (`binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128-libgcc`).
- Depends on the test-generation/runner pipeline that interprets this DSL-like input file.

**Integration Role**
- Acts as source data for auto-generated math tests; this chunk is dominated by high-density stress inputs for `tgamma` and Bessel Y-family (`y0/y1/yn`).
- Architecture-specific expected-failure tags allow one shared corpus across heterogeneous platforms while preserving signal.

**Risks**
- High fragility around rounding-mode and extended-precision differences; annotations must stay aligned with real toolchain behavior.
- Large near-pole/near-integer `tgamma` sweeps can become noisy if generator precision rules or overflow policy changes.
- If parser rules change, inline metadata tokens (`xfail-*`, `spurious-overflow:*`) are a likely break point.

**Study Notes**
- `tgamma` coverage is especially deep: tiny magnitudes, pole neighborhoods near negative integers, and multiple precision-tail variants of similar values.
- `y0/y1/yn` include identity checks (`yn(0,x)=y0(x)`, `yn(1,x)=y1(x)`, `yn(-1,x)=-y1(x)`) plus extreme-scale probes.
- This is a partial view of the file tail; expected outputs/tolerances are not shown in this chunk and are handled elsewhere in the test flow.

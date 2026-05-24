# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-gg.input

Source group: `group-002742-a01501b47f65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-gg.input`

**Purpose**
- Data-driven test vector file for `scanf` long-double (`%LG`) parsing/format behavior on `ldbl-128` targets.
- Encodes expected parse success, consumed length, and normalized output text for many edge cases.

**Important Symbols / Configuration**
- Record shape is colon-delimited, e.g. `format:input:assignments:consumed[:expected]`.
- Format variants include:
  - `%LG` and suppressed `%*LG`
  - width-limited forms (`%1LG`, `%2LG`, `%3LG`, `%4LG`, `%5LG`, `%6LG`, `%35LG`, `%53LG`)
- Inputs cover:
  - empty/whitespace-prefixed cases
  - signed/unsigned hex floats (`0X...P...`)
  - extreme exponents near binary128 bounds (`p16383`, `p-16382`)
  - `INFINITY`, `NAN()`, `NAN(payload)` and signed forms
- Expected outputs are canonicalized tokens (`inf`, `nan(...)`, normalized hex float spellings).

**Dependencies**
- Consumed by a glibc `scanf` test driver (not shown here) that interprets this line protocol.
- Behavior depends on binary128 scanner, width handling, sign/token grammar, and normalization rules.

**Integration Role**
- Regression oracle for parser correctness under width constraints and special-value lexical rules.
- Validates both assignment and suppression paths (`%LG` vs `%*LG`), plus input consumption accounting.

**Risks**
- Dense hand-authored corpus: easy to introduce silent format mistakes (field order/count).
- Hard to review semantically; one-off expected strings can hide parser regressions or stale expectations.
- Width-sensitive expectations are brittle if scanner tokenization rules evolve.

**Study Notes**
- Read in blocks by width; compare sign/no-sign and suppression pairs.
- Track `consumed` deltas with and without leading spaces (later `%5LG`/`%53LG` sections).
- Extreme-value rows are useful anchors for overflow/underflow/clamping behavior.

---

## `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/x2y2m1l.c`

**Purpose**
- Implements `__x2y2m1l(x, y)` for binary128: computes `x^2 + y^2 - 1` with reduced cancellation error.

**Important Symbols / Configuration**
- `add_split`: Dekker-style exact two-term accumulation into hi/lo parts.
- `compare`: `qsort` comparator by absolute magnitude (`fabsl`) for `_Float128`.
- `__x2y2m1l`:
  - Forces rounding mode with `SET_RESTORE_ROUNDL(FE_TONEAREST)`.
  - Uses `mul_splitl` to split `x*x` and `y*y` into high/low components.
  - Adds `-1` as a fifth term, repeatedly reorders and split-adds to control error growth.
  - Final sum over 5 compensated terms.

**Dependencies**
- `<math_private.h>`, `<fenv_private.h>`, `<mul_splitl.h>` for internal precision/rounding helpers.
- C library `qsort` (`<stdlib.h>`).
- IEEE-754 semantics and `_Float128` availability in this sysdeps path.

**Integration Role**
- Internal numeric kernel used where near-unit-circle expressions need stable residuals.
- Supports higher-level libm routines that are sensitive to catastrophic cancellation.

**Risks**
- Correctness relies on preconditions documented in comments (`1 > x >= y >= eps/2`, etc.); misuse outside these bounds can degrade guarantees.
- `qsort` in a hot numeric path may cost performance, though term count is fixed/small.
- Comparator uses equality on floating values; acceptable here but worth noting for NaN behavior (preconditions likely avoid NaNs).

**Study Notes**
- The algorithm is essentially compensated summation over split products plus `-1`.
- Key design choice: sort-by-magnitude between split additions to maintain nonoverlapping term structure before final summation.
- Start by tracing one iteration of the `for` loop to see how low bits are “bubbled down” into smaller slots.


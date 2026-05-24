# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ee.input

Source group: `group-002741-b49082074578`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/t_expl.h`
- **Purpose:** Precomputed `_Float128` lookup table for accurate `expl` on IEEE binary128 (`ldbl-128` path).
- **Important symbols/config:**  
  - `__expl_table[]` holds four logical subtables.  
  - Index anchors: `T_EXPL_ARG1`, `T_EXPL_ARG2`, `T_EXPL_RES1`, `T_EXPL_RES2`.  
  - Commented contract defines ranges (`B=89` / `S=256`, `B=65` / `S=32768`) and error bounds (`|s| <= 2^-54`, `|r| <= 2^-212`), plus exact-result constraints (result entries quantized with low 58 mantissa bits zero).
- **Dependencies:** Relies on `_Float128` and `L(...)` literal wrapper provided by includer; no local includes.
- **Integration role:** Used by quad-precision `expl` implementation for range decomposition and table-driven reconstruction with tight error control.
- **Risks:** Very brittle indexing/layout; any reorder or off-by-one macro shift silently corrupts math correctness. Regeneration must preserve exact bit patterns.
- **Study notes:** Treat this as generated numeric data, not hand-edited logic. Validate with ulp-focused tests if touched.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/t_sincosl.c`
- **Purpose:** Quad-precision sin/cos table for argument-reduced `sincosl`/`sinl`/`cosl`.
- **Important symbols/config:**  
  - `const _Float128 __sincosl_table[]`.  
  - Grid: `x = 0.1484375 + n/128`, `n=0..82` (covers region crossing `pi/4`).  
  - Per grid point: high+low parts for `cos(x)` and high+low parts for `sin(x)` (4 values each).
- **Dependencies:** Includes `<math_private.h>` for `_Float128` support and literal wrappers.
- **Integration role:** Supplies high-precision core constants for trig kernels after argument reduction, minimizing polynomial burden and rounding error.
- **Risks:** Data corruption/regeneration mistakes cause subtle trigonometric drift; comments and hex payloads must stay consistent.
- **Study notes:** Verify consumer indexing stride (4 entries per node) and expected range mapping before any modifications.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-a.input`
- **Purpose:** Test vectors for `%La` parsing (hex-float input, lowercase format) on binary128 long double.
- **Important symbols/config:** Colon-delimited schema: `format:input:expected_scanf_return:expected_chars_consumed:expected_value:`; `-1` marks failure/no conversion. `%*` variants verify assignment suppression semantics.
- **Dependencies:** Consumed by shared `scanf` format test harness (same family as other `tst-scanf-format-*` inputs).
- **Integration role:** Locks behavior for special values (`nan`, `inf`, signed zero), extreme exponents, width limits (`%1La`, `%2La`, ... `%53La`), optional sign handling, and whitespace consumption.
- **Risks:** Highly coupled to exact parser behavior and binary128 limits (`0x1p-16382`, `0x1.ffff...p16383`); small libc parsing changes can invalidate many lines.
- **Study notes:** This file emphasizes lowercase token forms and canonical expected output normalization.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-aa.input`
- **Purpose:** Uppercase counterpart for `%LA` parsing tests.
- **Important symbols/config:** Same schema as above, but stresses uppercase spellings (`INFINITY`, `NAN`, `0X...P...`) and `%LA` format.
- **Dependencies:** Same scanf-format harness and normalization path.
- **Integration role:** Verifies case-insensitive acceptance rules and canonicalization output consistency when inputs/use-specifier are uppercase.
- **Risks:** Duplicative but intentional; regressions can appear only in case-handling branches.
- **Study notes:** Compare with `...-a.input` to isolate case-only behavior differences.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-e.input`
- **Purpose:** `%Le` decimal scientific parsing tests (lowercase `e` format).
- **Important symbols/config:** Covers signed/unsigned scientific forms, huge/small decimal magnitudes near overflow/underflow boundaries, NaN payload syntax, widths, suppression, and leading-space variants.
- **Dependencies:** Shared scanf-format test driver plus long-double conversion backend.
- **Integration role:** Validates decimal-to-binary128 conversion, rounding/saturation, exponent parsing variants (`e+`, `e`, zero-padded exponent), and consumed-length accounting.
- **Risks:** Decimal conversion corner cases are fragile; parser and strtod/scanf backend refactors can break expectations in non-obvious ways.
- **Study notes:** Expected outputs are normalized hex-float strings, making rounding decisions explicit.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-ee.input`
- **Purpose:** Uppercase `%LE` scientific parsing coverage.
- **Important symbols/config:** Mirrors `...-e.input` with uppercase exponent markers and tokens (`E`, `INFINITY`, `NAN`), preserving width and suppression matrix.
- **Dependencies:** Same test harness/backends as `%Le`.
- **Integration role:** Ensures uppercase format/input pathways are functionally equivalent to lowercase behavior.
- **Risks:** Case-specific parsing regressions (especially tokenizer branches) may only be caught here.
- **Study notes:** Best read as a parity suite against `...-e.input`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/tst-scanf-format-ldouble-g.input`
- **Purpose:** `%Lg` “general” floating input parsing tests for binary128.
- **Important symbols/config:** Uses same colon schema, with broad coverage of hex-float accepted forms, infinities/NaNs, field widths, suppression, signs, and whitespace.
- **Dependencies:** Same generic scanf test harness; long-double parser for `%g`.
- **Integration role:** Confirms `%g` input conversion correctness and compatibility with C floating input grammar across edge magnitudes and specials.
- **Risks:** `%g` behavior can diverge subtly from `%a`/`%e` paths in shared parser logic; this file guards those integration edges.
- **Study notes:** Even though `%g` is “general”, many vectors are hex-form to ensure cross-format acceptance and consistent normalization.


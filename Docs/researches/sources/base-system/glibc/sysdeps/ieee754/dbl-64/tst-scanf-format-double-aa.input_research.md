# Research: sources/base-system/glibc/sysdeps/ieee754/dbl-64/tst-scanf-format-double-aa.input

Source group: `group-002731-71abb40a25a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_totalordermag.c`
- **Purpose:** Implements `__totalordermag(const double *x, const double *y)`, returning whether `|x|` is totally ordered before-or-equal to `|y|` at IEEE-754 representation level.
- **Important symbols/config:** `EXTRACT_WORDS64`, sign-bit masking (`0x7fffffffffffffffULL`), `HIGH_ORDER_BIT_IS_SET_FOR_SNAN` NaN handling path, symbol version/compat macros under `SHARED`, `libm_alias_double`.
- **Dependencies:** `math_private.h`, `nan-high-order-bit.h`, `shlib-compat.h`, `first-versions.h`, alias/version macros from glibc libm infra.
- **Integration role:** Core comparison primitive for `totalordermag` API with ABI glue for old/new symbol versions (notably by-pointer impl plus compatibility by-value wrapper).
- **Risks:** NaN quiet/signaling-bit conventions are target-dependent; symbol-version macro complexity is easy to break during refactors; behavior is bit-level, not numeric compare.
- **Study notes:** The compatibility path (`__totalordermag_compat`) indicates historical ABI/signature change; this file is both math logic and symbol-version plumbing.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_trunc.c`
- **Purpose:** Implements double `trunc` (round toward zero) as `__trunc`.
- **Important symbols/config:** `USE_TRUNC_BUILTIN` fast path, manual bit-manipulation fallback (`EXTRACT_WORDS64`, `INSERT_WORDS64`), exponent extraction `j0`, sign preservation.
- **Dependencies:** `math.h`, `math_private.h`, `libm-alias-double.h`.
- **Integration role:** Provides libm `trunc` entry point with architecture-generic fallback when builtin path is unavailable.
- **Risks:** Bit math must preserve edge cases exactly (`±0`, infinities, NaNs); exponent boundary logic (`j0 < 0`, `<52`, `==0x400`) is correctness-critical.
- **Study notes:** NaN/Inf path intentionally returns `x + x`, preserving NaN propagation semantics in legacy libm style.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_ufromfp.c`
- **Purpose:** Instantiates unsigned floating-to-integer conversion function `__ufromfp` via shared template inclusion.
- **Important symbols/config:** `#define UNSIGNED 1`, `INEXACT 0`, `FUNC __ufromfp`, then `#include <s_fromfp_main.c>`; symbol version set to `GLIBC_2_43`.
- **Dependencies:** Template file `s_fromfp_main.c`; shared-library alias/version macros.
- **Integration role:** One specialization of fromfp-family API for unsigned conversion without the inexact-reporting variant.
- **Risks:** Heavy macro/template pattern can hide behavior; ABI is pinned by versioning macro and easy to mis-version if touched.
- **Study notes:** Actual conversion algorithm is not in this file; must read `s_fromfp_main.c` for numeric semantics.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_ufromfpx.c`
- **Purpose:** Instantiates unsigned floating-to-integer conversion `__ufromfpx` (the “x” variant) from the same template.
- **Important symbols/config:** `UNSIGNED 1`, `INEXACT 1`, `FUNC __ufromfpx`, versioned to `GLIBC_2_43`.
- **Dependencies:** Same template and alias/version infrastructure as `s_ufromfp.c`.
- **Integration role:** Companion API variant differentiated primarily by `INEXACT` mode at template compile time.
- **Risks:** Subtle semantic differences are macro-controlled, so accidental macro drift could silently alter API behavior.
- **Study notes:** Compare with `s_ufromfp.c` to understand only delta (`INEXACT` flag and function name).

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/sincostab.c`
- **Purpose:** Provides precomputed sine/cosine lookup table (`__sincostab`) for IBM Accurate Mathematical Library paths (`usin()`/`ucos()`).
- **Important symbols/config:** Endianness-split table definitions under `BIG_ENDI` / `LITTLE_ENDI`; union of `int4[880]` and `double[440]`.
- **Dependencies:** `mydefs.h` (likely defines `int4` and endianness macros), `<endian.h>`.
- **Integration role:** Static numeric data dependency for trig implementations; no executable logic here.
- **Risks:** Endianness macro mismatch would corrupt constants; table regeneration/edits are error-prone and hard to review manually.
- **Study notes:** Values are encoded as 32-bit words for exact bit patterns; this is a classic “data file” that should be treated as generated/static artifact.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/tst-scanf-format-double-a.input`
- **Purpose:** Test vectors for `%la` (hex-float input, lowercase form) scanf parsing for `double`.
- **Important symbols/config:** Matrix includes plain `%la`, assignment suppression `%*la`, field widths (`%1la`, `%2la`, ... `%350la`-style patterns in this family), signed/unsigned inputs, `inf`/`infinity`, `nan(payload)`, boundary magnitudes.
- **Dependencies:** Consumed by a test harness (not shown) that interprets colon-delimited fields.
- **Integration role:** Regression coverage for tokenizer, width-limited scanning, normalization, and conversion correctness.
- **Risks:** Very brittle expected-consume counts; easy desync if parser behavior changes intentionally; locale/format assumptions must stay stable.
- **Study notes:** Expected outputs are canonicalized (hex-float-like) and include edge behaviors near `DBL_MAX`, min normal, signed zero, and NaN payload handling.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/tst-scanf-format-double-aa.input`
- **Purpose:** Uppercase counterpart of previous file for `%lA` parsing.
- **Important symbols/config:** Same scenario matrix but uppercase lexical forms (`0X`, `P`, `INFINITY`, `NAN`).
- **Dependencies:** Same scanf-format-double harness family.
- **Integration role:** Verifies case-insensitive/format-correct parsing across uppercase specifier/input paths.
- **Risks:** Duplication with lowercase file can drift; any parser bug may appear only in one case path.
- **Study notes:** Useful for differential checking against `tst-scanf-format-double-a.input`; structure appears intentionally mirrored.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/tst-scanf-format-double-e.input`
- **Purpose:** Test vectors for `%le` scientific-notation decimal parsing (lowercase `e`).
- **Important symbols/config:** Inputs cover signed numbers, exponent variants (`e+`, `e`, zero-padded exponents), infinities, NaNs, field widths, whitespace-prefixed forms, extreme magnitudes.
- **Dependencies:** Same scanf double-format test harness.
- **Integration role:** Exercises decimal-to-binary conversion path, including rounding and clipping at double boundaries.
- **Risks:** Long decimal constants and expected rounding are fragile; tiny behavior differences in decimal parser can cascade into many failures.
- **Study notes:** Contains heavy coverage of partial-token reads via field width, including cases that intentionally parse prefixes into non-final magnitudes.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/tst-scanf-format-double-ee.input`
- **Purpose:** Uppercase scientific-notation counterpart for `%lE`.
- **Important symbols/config:** Mirrors `%le` scenarios with uppercase exponent marker `E` and uppercase literals (`INFINITY`, `NAN`).
- **Dependencies:** Same harness and expected-output conventions.
- **Integration role:** Confirms equivalent behavior between lowercase/uppercase decimal-scientific paths.
- **Risks:** Mirrored data duplication risk; case-specific parser/tokenizer regressions are common in scan-format code.
- **Study notes:** Best read in parallel with `...-e.input` to spot intentional and unintentional divergences.

### `sources/base-system/glibc/sysdeps/ieee754/dbl-64/tst-scanf-format-double-f.input`
- **Purpose:** Test vectors for `%lf` fixed-point decimal parsing, including very long integer/fraction strings and extreme-width truncation behavior.
- **Important symbols/config:** Massive decimal literals around `DBL_MAX`, subnormal/near-min-normal style strings, many width forms (`%1lf`, `%2lf`, `%3lf`, `%4lf`, `%311lf`, `%350lf`), `*` suppression, whitespace and sign variants.
- **Dependencies:** Same colon-field harness and canonical output comparison pipeline.
- **Integration role:** Stress-tests decimal scanner/tokenizer and conversion/rounding under high-length inputs where prefix truncation semantics matter.
- **Risks:** Highest maintenance burden of the set; errors are hard to audit manually; expected consumed-length fields are tightly coupled to parser implementation details.
- **Study notes:** This file is effectively a fuzz-like regression corpus encoded deterministically; changes should be validated with generator/oracle tooling, not hand edits.


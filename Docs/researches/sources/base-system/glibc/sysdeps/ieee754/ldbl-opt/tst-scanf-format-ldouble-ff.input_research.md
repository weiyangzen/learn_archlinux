# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/tst-scanf-format-ldouble-ff.input

Source group: `group-002758-58a7e0869ef8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/tst-scanf-format-ldouble-f.input`
- Purpose: Data-driven `scanf` tests for `%Lf` (lowercase `f`-family parsing into long double under `ldbl-opt`).
- Important symbols/configuration: Each row encodes format, input text, expected conversion count, expected chars consumed, and expected normalized value; uses widths like `1/2/3/4/311/350` plus assignment suppression (`%*Lf`).
- Dependencies: Consumed by glibc `tst-scanf-format-*` skeleton/parser; expected values are in canonical hex-float style (e.g., `0x1...p...`).
- Integration role: Verifies decimal float scanning semantics, boundary handling (max finite, min normal/subnormal edge), NaN payload forms, signed zero, infinity, sign/whitespace behavior.
- Risks: Very brittle to parser/ABI changes; assumes specific long-double model and exact token-consumption counts.
- Study notes: Compare with `%LF` variant to isolate case-sensitivity expectations and with `%Lg` files to separate decimal-vs-hex parsing paths.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/tst-scanf-format-ldouble-ff.input`
- Purpose: Same coverage shape as `...-f.input`, but for uppercase `%LF` and uppercase textual inputs (`INFINITY`, `NAN`, hex digits).
- Important symbols/configuration: Same row schema and width matrix; explicit uppercase spellings test case-insensitive acceptance paths.
- Dependencies: Same scanf-format harness and canonical-value checker.
- Integration role: Guards uppercase lexical handling while keeping numeric/rounding expectations aligned with `%Lf`.
- Risks: Duplicated corpus can drift from lowercase file; mismatch would indicate parser-case regressions or test maintenance skew.
- Study notes: Diff logically against `...-f.input`; expected outputs stay canonical lowercase hex/nan in many cases even when input is uppercase.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/tst-scanf-format-ldouble-g.input`
- Purpose: Data set for `%Lg` (general float input path) focusing heavily on hex-float strings.
- Important symbols/configuration: Includes precision/width stress (`%1Lg`..`%32Lg`), exponent spellings (`p+123`, `p0123`), and truncated-token behavior with expected partial numeric results.
- Dependencies: Same scanf-format skeleton; relies on exact parser stopping rules and normalization.
- Integration role: Validates `%g`-style scanning tokenization/acceptance, especially around field-width truncation and hex-float grammar.
- Risks: High sensitivity to tiny lexer changes (where scan stops) and to rounding under truncation.
- Study notes: This file is especially useful for understanding how width interacts with prefixes/sign/exponent parts in `scanf`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/tst-scanf-format-ldouble-gg.input`
- Purpose: Uppercase companion to `...-g.input` for `%LG` and uppercase hex/text tokens.
- Important symbols/configuration: Mirrors `%Lg` matrix with `0X...P...`, `INFINITY`, `NAN`, plus width/assignment-suppression variants.
- Dependencies: Same harness/parser logic as other `.input` files.
- Integration role: Ensures uppercase-path parity for general-format long-double scanning.
- Risks: Same brittleness as `%Lg`; additional risk of inconsistent case-folding behavior across parser branches.
- Study notes: Pair-review with `...-g.input` is the fastest way to detect case-handling regressions.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/w_exp10_compat.c`
- Purpose: `ldbl-opt` compatibility wrapper for `pow10l`-related symbols.
- Important symbols/configuration: `LONG_DOUBLE_COMPAT`, `SHLIB_COMPAT`, `strong_alias(__pow10, __pow10_pow10l)`, `compat_symbol(..., pow10l, GLIBC_2_1)`.
- Dependencies: `math_ldbl_opt.h`, shared implementation in `math/w_exp10_compat.c`.
- Integration role: Preserves old `pow10l` ABI/version mapping when long double is compatibility-optimized.
- Risks: Symbol-version mistakes here break runtime ABI for older binaries.
- Study notes: Read together with `w_exp10l_compat.c`; they coordinate which compat symbol version is emitted.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/w_exp10l_compat.c`
- Purpose: Adjusts `pow10l` compatibility symbol generation specifically for `ldbl-opt`.
- Important symbols/configuration: Temporarily nullifies `compat_symbol` before including generic file, then redefines to `compat_symbol_reference`; emits `pow10l` at `LONG_DOUBLE_COMPAT_VERSION`.
- Dependencies: `math_ldbl_opt.h`, `math/w_exp10l_compat.c`, `LIBM_SVID_COMPAT`, `SHLIB_COMPAT`.
- Integration role: Prevents default GLIBC_2_1 mapping from generic path and rebinds to ldbl-opt’s intended compat version.
- Risks: Macro-order fragility; wrong define/undef order silently changes exported version graph.
- Study notes: The in-file comment explains the macro dance; keep that mental model when touching versioned symbols.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/w_lgamma_compat.c`
- Purpose: Compatibility wrapper exporting legacy `lgammal`/`gammal` symbols.
- Important symbols/configuration: `strong_alias(__lgamma_compat, __lgammal_dbl_compat)`, compat exports for `lgammal` and `gammal` at `GLIBC_2_0`.
- Dependencies: `math_ldbl_opt.h`, generic `math/w_lgamma_compat.c`.
- Integration role: Maintains historical libm ABI names while using ldbl-opt internals.
- Risks: Wrong alias target could route legacy symbols to behavior-incompatible code.
- Study notes: Check relation with `w_lgamma_compatl.c`; both handle gamma-family compatibility but through different generic entrypoints.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/w_lgamma_compatl.c`
- Purpose: Long-double compatibility-layer variant for lgamma with custom old-version tagging.
- Important symbols/configuration: Suppresses `weak_alias`, sets `USE_AS_COMPAT`, overrides `LGAMMA_OLD_VER` to `LONG_DOUBLE_COMPAT_VERSION`, conditionally exports `gammal` via `long_double_symbol`.
- Dependencies: `math_ldbl_opt.h`, `math/lgamma-compat.h`, `math/w_lgamma_compatl.c`.
- Integration role: Forces compat versioning behavior appropriate to ldbl-opt rather than generic defaults.
- Risks: Macro overrides are subtle; regressions often appear only as symbol map/version failures.
- Study notes: Track `GAMMA_ALIAS` paths explicitly when auditing exports.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/w_remainder_compat.c`
- Purpose: Compatibility wrapper for legacy `dreml` naming.
- Important symbols/configuration: `strong_alias(__remainder_compat, __drem)` and `compat_symbol(..., dreml, GLIBC_2_0)` under `LONG_DOUBLE_COMPAT`.
- Dependencies: `math_ldbl_opt.h`, `math/w_remainder_compat.c`.
- Integration role: Keeps historical `dreml` ABI endpoint alive in ldbl-opt builds.
- Risks: Alias/export mismatch can break old consumers expecting `dreml` symbol semantics.
- Study notes: Complements `w_remainderl_compat.c`, which handles the long-double-facing side and extra aliases.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/w_remainderl_compat.c`
- Purpose: `ldbl-opt` compatibility orchestration for `remainderl`/`dreml` plus alias restoration.
- Important symbols/configuration: Temporarily disables `weak_alias`, later restores it; conditionally defines `remainderl`; always aliases `__remainderl -> __dreml`; exports `dreml`; adds `libm_alias_ldouble_other(__remainder, remainder)`.
- Dependencies: `math_ldbl_opt.h`, `math/w_remainderl_compat.c`, `LIBM_SVID_COMPAT`, `LONG_DOUBLE_COMPAT`.
- Integration role: Fixes gaps introduced by macro suppression in generic code and ensures expected symbol surface in ldbl-opt configs.
- Risks: Missing alias regeneration can drop `_FloatN/_FloatNx`-adjacent aliases or `remainderl` symbol exposure.
- Study notes: The comment documents why weak-alias redefinition is required; keep it synchronized with generic file behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/w_scalb_compat.c`
- Purpose: Compatibility wrapper for `scalbl` under SVID compatibility mode.
- Important symbols/configuration: gated by `LIBM_SVID_COMPAT` and `LONG_DOUBLE_COMPAT`; exports `scalbl` compat symbol at `GLIBC_2_0`.
- Dependencies: `math_ldbl_opt.h`, `math/w_scalb_compat.c`.
- Integration role: Preserves old symbol version for `scalbl` in compatibility configurations.
- Risks: Mostly ABI-versioning risk; behavior comes from generic implementation.
- Study notes: Minimal wrapper; most logic is in gating macros and symbol-map effects.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/w_scalbl_compat.c`
- Purpose: Long-double-side compatibility wrapper for `scalbl`.
- Important symbols/configuration: suppresses `weak_alias` during include, then exports `scalbl` via `long_double_symbol` when `LIBM_SVID_COMPAT`.
- Dependencies: `math_ldbl_opt.h`, `math/w_scalbl_compat.c`.
- Integration role: Ensures proper ldbl-opt symbol binding without unintended generic weak aliases.
- Risks: If macro suppression/export ordering changes, symbol presence can differ across build modes.
- Study notes: Similar macro pattern to other `...l_compat.c` files; useful as a template when auditing ldbl-opt compat wrappers.


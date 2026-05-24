# Research: sources/base-system/glibc/sysdeps/ieee754/flt-32/tst-scanf-format-float-ff.input

Source group: `group-002738-127c16db5686`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/tst-scanf-format-float-ff.input`
- **Purpose:** Test vector file for `scanf` float parsing using `%F` (and width-limited variants like `%1F`, `%2F`, `%41F`, `%80F`) on 32-bit float targets.
- **Important symbols/config:** Line schema is effectively `format:input:assign_count:chars_consumed:expected_value:` (inferred from patterns). Uses `%*F` for suppressed assignment, explicit signs, whitespace-prefixed inputs, `INFINITY`, `NAN(payload)`, subnormal/zero, extreme finite values.
- **Dependencies/integration:** Consumed by a test harness (not shown here) that executes parse + compares assignment count, consumed length, and canonicalized value text.
- **Risks/study notes:** High sensitivity to parser edge semantics (field width, optional sign, whitespace handling, NaN payload rules). Good file to study when debugging `%f/%F` conformance regressions.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/tst-scanf-format-float-g.input`
- **Purpose:** Test vectors for `%g` parsing path with many width cases (`%1g`…`%18g`) and hex-float spellings.
- **Important symbols/config:** Covers lowercase tokens (`infinity`, `nan`), hex forms (`0x...p...`), exponent forms with/without `+`, width truncation behavior, suppressed-assignment `%*g`, and leading whitespace variants.
- **Dependencies/integration:** Same style harness dependency as above; validates both recognition and partial-consumption behavior under width limits.
- **Risks/study notes:** `%g` accepts forms beyond decimal-looking input; width truncation can convert “invalid full token” into “valid shorter token,” which is a common bug source.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/tst-scanf-format-float-gg.input`
- **Purpose:** Uppercase twin of `%g` tests, using `%G` and uppercase lexical forms.
- **Important symbols/config:** Exercises uppercase hex float markers (`0X`, `P`), `INFINITY`, `NAN`, sign handling, field widths, and suppression (`%*G`).
- **Dependencies/integration:** Ensures case-insensitive token handling and `%G` equivalence where expected.
- **Risks/study notes:** Useful for catching case-folding asymmetries between `%g` and `%G` code paths.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_acosf.c`
- **Purpose:** Sysdeps placeholder indicating no wrapper override is needed here.
- **Symbols/deps/integration:** No code; build falls back to generic/other sysdeps implementation.
- **Risks/study notes:** Behavior depends entirely on fallback path resolution, not this file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_acoshf.c`
- **Purpose:** Placeholder (“Not needed.”) for `acoshf` wrapper at this sysdeps level.
- **Integration:** Signals reuse of implementation from another layer.
- **Risk:** Only sysdeps-selection mistakes would make this relevant.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_asinf.c`
- **Purpose:** Placeholder; no local wrapper implementation.
- **Integration:** Delegates to upstream/default sysdeps implementation.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_atan2f.c`
- **Purpose:** Placeholder; no float wrapper code here.
- **Integration:** Fallback implementation used.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_atanhf.c`
- **Purpose:** Placeholder file.
- **Integration:** Wrapper provided elsewhere.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_coshf.c`
- **Purpose:** Placeholder file.
- **Integration:** Uses non-local implementation.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_exp2f.c`
- **Purpose:** Placeholder file.
- **Integration:** Expects wrapper from other sysdeps/common source.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_expf.c`
- **Purpose:** Placeholder file.
- **Integration:** No local override.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_fmodf.c`
- **Purpose:** Placeholder file.
- **Integration:** Defer to fallback implementation.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_hypotf.c`
- **Purpose:** Placeholder file.
- **Integration:** No local wrapper.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_ilogbf-impl.h`
- **Purpose:** Core inline implementation for float exponent extraction used by both `ilogbf` and `llogbf`.
- **Important symbols/config:** `IMPL_NAME`, `RET_TYPE`, `RET_INVALID`, `RET_LOGB0`, `RET_LOGBNAN`, `RET_LOGMAX`, plus bit-layout macros (`SIGN_MASK`, `MANTISSA_WIDTH`, `EXPONENT_WIDTH`, `EXPONENT_MASK`) and `asuint`.
- **Dependencies:** `stdc_leading_zeros` (from `<stdbit.h>` via includer), `__glibc_unlikely`, and constants from math config headers.
- **Integration role:** Shared implementation header included by `w_ilogbf.c` with macro specialization.
- **Risks/study notes:** Bit-manipulation correctness is architecture-sensitive; subnormal path (`-127 - leading_zeros`) is the critical correctness hotspot.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_ilogbf.c`
- **Purpose:** Front wrapper/instantiation unit for float `ilogb` family; macro-configures return type and invalid-value behavior.
- **Important symbols/config:** `DEF_AS_LLOGBF` switch, `DECL_NAME/FUNC_NAME`, `RET_*` mappings, `M_DECL_FUNC`, `libm_alias_float`.
- **Dependencies:** `<math.h>`, `<limits.h>`, `<stdbit.h>`, `math_config.h`, `math-type-macros-float.h`, `libm-alias-float.h`, and `w_ilogbf-impl.h`.
- **Integration role:** Produces `__ilogb`/`ilogb` (or `__llogb`/`llogb` via macro inclusion path).
- **Risks/study notes:** Contract depends on correct `FP_ILOGB*`/`FP_LLOGB*` constants and invalid-operation helper selection.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_j0f.c`
- **Purpose:** Placeholder (“Not needed”).
- **Integration:** Uses external/common wrapper.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_j1f.c`
- **Purpose:** Placeholder.
- **Integration:** Delegated implementation.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_jnf.c`
- **Purpose:** Placeholder.
- **Integration:** Delegated implementation.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_lgammaf.c`
- **Purpose:** Float wrapper for `lgammaf`; calls re-entrant core and wires symbol aliases/versioning.
- **Important symbols/config:** `__lgammaf`, call to `__lgammaf_r(x, &__signgam)`, `LIBM_SVID_COMPAT`, `versioned_symbol`, `libm_alias_float[_other]`, `strong_alias`, `weak_alias`.
- **Dependencies:** `<math-svid-compat.h>`, `<math.h>`, `<libm-alias-float.h>`, external `__lgammaf_r` and `__signgam`.
- **Integration role:** Exposes ABI-facing `lgammaf`/`gammaf` variants with compat-conditional symbol policy.
- **Risks/study notes:** ABI/versioning branch is the main risk area; also depends on correct `signgam` handling semantics.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_lgammaf_r.c`
- **Purpose:** Placeholder (“Not needed.”).
- **Integration:** Actual `lgammaf_r` implementation comes from another sysdeps layer.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_llogbf.c`
- **Purpose:** Tiny instantiation unit: enables `llogbf` build by defining `DEF_AS_LLOGBF` then including `w_ilogbf.c`.
- **Important symbols/config:** `#define DEF_AS_LLOGBF` is the key switch.
- **Dependencies/integration:** Directly reuses `w_ilogbf.c` machinery to emit long-int-return variant.
- **Risks/study notes:** Include-based generation can hide coupling; keep macro contract stable.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_log10f.c`
- **Purpose:** Placeholder.
- **Integration:** Non-local wrapper path.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_log1pf.c`
- **Purpose:** Placeholder.
- **Integration:** Non-local wrapper path.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_log2f.c`
- **Purpose:** Placeholder.
- **Integration:** Non-local wrapper path.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_logf.c`
- **Purpose:** Placeholder.
- **Integration:** Non-local wrapper path.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_powf.c`
- **Purpose:** Placeholder.
- **Integration:** Non-local wrapper path.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_remainderf.c`
- **Purpose:** Placeholder.
- **Integration:** Non-local wrapper path.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_sinhf.c`
- **Purpose:** Placeholder.
- **Integration:** Non-local wrapper path.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_sqrtf.c`
- **Purpose:** Placeholder.
- **Integration:** Non-local wrapper path.
- **Risk:** None in-file.

### `sources/base-system/glibc/sysdeps/ieee754/flt-32/w_tgammaf.c`
- **Purpose:** Placeholder.
- **Integration:** Non-local wrapper path.
- **Risk:** None in-file.


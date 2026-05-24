# Research: sources/base-system/glibc/localedata/tst-fmon-locales/tstfmon_y22n42

Source group: `group-002400-2c9925ddb6eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `tstfmon_n01y12`
- **Purpose:** Test `strfmon()` with `int_p_*` = `n01` and `int_n_*` = `y12` combination (encoded in filename suffix).
- **Important symbols/config:** `LC_MONETARY` uses USD-like symbols (`USD `, `$`, `.`, `,`, grouping `3;3`), `frac_digits=2`; positive side has `p_sign_posn=0`, negative side `n_sign_posn=1`.
- **Dependencies:** Relies on glibc locale parsing (`localedef`) and `strfmon` test harness consuming `LC_MONETARY`; `LC_CTYPE` copied from `POSIX`.
- **Integration role:** One matrix point for mixed positive/negative currency placement and spacing behavior.
- **Risks:** `sign_posn=0` behavior is implementation-sensitive if tests assume exact sign placement semantics across libc revisions.
- **Study notes:** Filename directly maps to last six fields: `int_p_cs_precedes/int_p_sign_posn/int_p_sep_by_space/int_n_cs_precedes/int_n_sign_posn/int_n_sep_by_space`.

### `tstfmon_n02n40`
- **Purpose:** Coverage for `n02n40` monetary tuple.
- **Important symbols/config:** Positive: no currency-symbol precedence, sign pos `0`, sep-by-space `2`; Negative: no precedence, sign pos `4`, space `0`.
- **Dependencies:** Same shared locale baseline (`POSIX` ctype + common currency punctuation).
- **Integration role:** Exercises sign-position extremes (`0` and `4`) with no currency precedence on both sides.
- **Risks:** `sep_by_space=2` can expose formatting ambiguity in parentheses/sign combinations.
- **Study notes:** Good case for validating that intl and non-intl fields are synchronized (here they are mirrored).

### `tstfmon_n10y31`
- **Purpose:** Test tuple `n10y31`.
- **Important symbols/config:** Positive sign pos `1`, no spacing; Negative with symbol precedence (`1`), sign pos `3`, spacing `1`.
- **Dependencies:** Consumed by `tst-fmon-locales` suite as an input locale variant.
- **Integration role:** Checks transition from no-precedence positive to precedence negative plus asymmetric sign modes.
- **Risks:** Mixed precedence between positive/negative can hide bugs if formatter caches layout state.
- **Study notes:** Useful to compare against `y30y21` (inverse precedence polarity).

### `tstfmon_n11y41`
- **Purpose:** Test tuple `n11y41`.
- **Important symbols/config:** Positive: sign pos `1`, spacing `1`; Negative: precedence `1`, sign pos `4`, spacing `1`.
- **Dependencies:** Same monetary base constants, differing only placement/sign controls.
- **Integration role:** Covers sign position `4` under negative path while keeping spacing constant across signs.
- **Risks:** `sign_posn=4` often hits lesser-used formatting branches.
- **Study notes:** Controlled variant for isolating impact of negative sign mode vs nearby files.

### `tstfmon_n12y11`
- **Purpose:** Test tuple `n12y11`.
- **Important symbols/config:** Positive spacing maxed (`2`) with sign pos `1`; Negative precedence `1`, sign pos `1`, spacing `1`.
- **Dependencies:** Standard test locale pipeline.
- **Integration role:** Validates handling of `p_sep_by_space=2` with non-preceding currency symbol.
- **Risks:** Space policy `2` can be interpreted differently when sign string is empty/non-empty.
- **Study notes:** Contrast with `n11y41` to isolate sep-by-space effect.

### `tstfmon_n20n32`
- **Purpose:** Test tuple `n20n32`.
- **Important symbols/config:** Positive sign pos `2`, no spacing; Negative no precedence, sign pos `3`, spacing `2`.
- **Dependencies:** Same as others.
- **Integration role:** Another asymmetric sign-position pair emphasizing negative spacing `2`.
- **Risks:** `n_sep_by_space=2` + `n_sign_posn=3` is a dense branch combination for token ordering.
- **Study notes:** Good for parser/formatter regressions around negative formatting order.

### `tstfmon_n30y20`
- **Purpose:** Test tuple `n30y20`.
- **Important symbols/config:** Positive sign pos `3`; Negative precedence `1`, sign pos `2`; both spacing `0`.
- **Dependencies:** Shared locale constants and POSIX ctype.
- **Integration role:** Zero-space baseline for mid-range sign-position values.
- **Risks:** No-space configurations can reveal off-by-one concatenation bugs.
- **Study notes:** Clean case to inspect pure ordering without spacing noise.

### `tstfmon_n41n00`
- **Purpose:** Test tuple `n41n00`.
- **Important symbols/config:** Positive sign pos `4`, spacing `1`; Negative no precedence, sign pos `0`, spacing `0`.
- **Dependencies:** glibc locale/strfmon test plumbing.
- **Integration role:** Includes negative `sign_posn=0` branch, often special-cased.
- **Risks:** Combined `0` sign position with no spacing can diverge between legacy/new formatting code.
- **Study notes:** Pair with `y40y00` to compare precedence effect only.

### `tstfmon_y01y10`
- **Purpose:** Test tuple `y01y10`.
- **Important symbols/config:** Both positive/negative currency symbol precedes (`1`); positive sign pos `0`, negative sign pos `1`; spaces `1` vs `0`.
- **Dependencies:** Same common monetary constants.
- **Integration role:** Symmetric precedence on both signs; useful control against `n*` files.
- **Risks:** Different spacing across sign polarity can uncover branch-specific whitespace handling.
- **Study notes:** Represents “`y...y...`” family where precedence remains enabled on both sides.

### `tstfmon_y02n22`
- **Purpose:** Test tuple `y02n22` with non-default sign strings.
- **Important symbols/config:** `positive_sign=""` (empty), `negative_sign="O/D"`; positive sign pos `0`, spacing `2`; negative no precedence, sign pos `2`, spacing `2`.
- **Dependencies:** Same harness, but this file uniquely stresses sign-string content handling.
- **Integration role:** Validates formatter behavior when positive sign is empty and negative sign is multi-char text.
- **Risks:** Empty `positive_sign` may interact unexpectedly with sign-position logic; multi-char negative sign can break width assumptions.
- **Study notes:** High-value edge-case locale in this group.

### `tstfmon_y22n42`
- **Purpose:** Test tuple `y22n42`.
- **Important symbols/config:** Positive precedence `1`, sign pos `2`, spacing `2`; Negative no precedence, sign pos `4`, spacing `2`.
- **Dependencies:** Standard locale test infrastructure.
- **Integration role:** Max spacing (`2`) on both signs with contrasting precedence.
- **Risks:** All-`2` spacing cases can hide duplicate-space bugs.
- **Study notes:** Useful stress case for whitespace normalization expectations in tests.

### `tstfmon_y30y21`
- **Purpose:** Test tuple `y30y21`.
- **Important symbols/config:** Positive sign pos `3`, spacing `0`; Negative precedence `1`, sign pos `2`, spacing `1`.
- **Dependencies:** Same shared base.
- **Integration role:** Mixed spacing and sign positions while keeping precedence enabled both sides.
- **Risks:** Formatting branch explosion from different sign modes between positive/negative.
- **Study notes:** Compare with `n30y20` for effect of positive precedence flag.

### `tstfmon_y32n31`
- **Purpose:** Test tuple `y32n31`.
- **Important symbols/config:** Positive precedence `1`, sign pos `3`, spacing `2`; Negative no precedence, sign pos `3`, spacing `1`.
- **Dependencies:** Localedef + strfmon test suite.
- **Integration role:** Same sign position (`3`) both sides, varying precedence/spacing only.
- **Risks:** Helps detect bugs where negative path incorrectly reuses positive precedence/spacing.
- **Study notes:** Strong A/B case for polarity-specific handling.

### `tstfmon_y40y00`
- **Purpose:** Test tuple `y40y00`.
- **Important symbols/config:** Positive sign pos `4`, spacing `0`; Negative precedence `1`, sign pos `0`, spacing `0`.
- **Dependencies:** Common glibc locale machinery.
- **Integration role:** Zero-space with edge sign positions (`4`/`0`) under full precedence.
- **Risks:** Edge sign positions are historically fragile; this is a regression sentinel.
- **Study notes:** Closely related to `n41n00` but with precedence enabled.

### `tstfmon_y42n21`
- **Purpose:** Test tuple `y42n21`.
- **Important symbols/config:** Positive precedence `1`, sign pos `4`, spacing `2`; Negative no precedence, sign pos `2`, spacing `1`.
- **Dependencies:** Standard test locale consumption by `strfmon` tests.
- **Integration role:** Combines positive-edge sign mode with maximal positive spacing and mixed negative settings.
- **Risks:** High combinatorial complexity (precedence + sign position + spacing) can expose ordering regressions.
- **Study notes:** Good final stress sample in this subset for mixed-polarity formatting rules.


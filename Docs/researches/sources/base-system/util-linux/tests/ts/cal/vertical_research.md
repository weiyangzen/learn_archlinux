# Research: sources/base-system/util-linux/tests/ts/cal/vertical

Source group: `group-009401-ff73b87a55d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/cal/bigyear`
- **Purpose:** Stress-test `cal` rendering near 32-bit signed max year (`2147483646`) across month/3-month/year modes, Gregorian vs Julian, Monday vs Sunday weeks, with and without week numbers.
- **Important symbols/config:** `MYMONTH="12 2147483646"`, `MYYEAR="2147483646"`, `CAL_TEST_TIME=1516562739`, `TERM=linux`, dynamic subtest naming in `call_cal`.
- **Dependencies:** Harness from `functions.sh` (`ts_init`, `ts_init_subtest`, `ts_finalize*`, `ts_has_option`), executable via `TS_HELPER_CAL`.
- **Integration role:** High-boundary regression coverage for calendar arithmetic/formatting and option-combination output stability.
- **Risks:** Heavy option matrix may mask which exact variant failed unless subtest naming is parsed carefully; relies on terminal-sensitive formatting.
- **Study notes:** Good reference when investigating integer overflow, large-year formatting, or week-number logic drift.

### `sources/base-system/util-linux/tests/ts/cal/color`
- **Purpose:** Validate colorized output (`--color=always`) including historical edge dates and vertical/week views.
- **Important symbols/config:** `ts_inhibit_custom_colorscheme`, `ts_skip_ncurses`, `TERM=linux`, `XDG_CONFIG_HOME="$TS_SELF"` to isolate config effects.
- **Dependencies:** `TS_CMD_CAL`, harness helpers, environment-based deterministic color behavior.
- **Integration role:** Guards ANSI/color behavior in core date modes and British calendar reformation corner days (Sept 1752).
- **Risks:** Color escape sequences are fragile across terminal emulation; explicit `--color=always` is passed redundantly in places (intentional but noisy).
- **Study notes:** Useful for debugging regressions in coloring logic vs date-calculation logic (both exercised together here).

### `sources/base-system/util-linux/tests/ts/cal/colorw`
- **Purpose:** Same color validation theme, focused on `--week`/week-number display.
- **Important symbols/config:** Same isolation stack (`ts_inhibit_custom_colorscheme`, `ts_skip_ncurses`, `TERM=linux`, `XDG_CONFIG_HOME`), subtests keyed to week-number scenarios.
- **Dependencies:** `TS_CMD_CAL` plus harness.
- **Integration role:** Specialized regression coverage for interaction of week-number columns with color formatting.
- **Risks:** Only a subset of view modes covered; terminal/color assumptions still central.
- **Study notes:** Pair with `color` to separate general color issues from week-number-specific layout shifts.

### `sources/base-system/util-linux/tests/ts/cal/column`
- **Purpose:** Verify year rendering with explicit/auto column count (`--columns 6|5|auto`).
- **Important symbols/config:** `MYTIME="29 11 2006"`, subtest names derived from first word of description.
- **Dependencies:** `TS_CMD_CAL`, `functions.sh`, `TERM=linux`.
- **Integration role:** Checks layout engine behavior for year view column packing.
- **Risks:** Subtest naming via `cut -d ' ' -f 1` is terse and could collide if labels change.
- **Study notes:** Entry point for investigating formatting regressions in `--year --columns`.

### `sources/base-system/util-linux/tests/ts/cal/jan1753`
- **Purpose:** Target January 1753 week-number behavior in 3-month displays with Monday/Sunday week starts.
- **Important symbols/config:** `MYMONTH="1 1753"`, variants `--monday --three --week` and `-3w`.
- **Dependencies:** `TS_CMD_CAL`, harness utilities, `TERM=linux`.
- **Integration role:** Historical boundary test following calendar reformation period behavior.
- **Risks:** Narrow scenario scope (only two cases); failures may require cross-check with broader reformation tests.
- **Study notes:** Complements `sep1752` by checking post-reformation month behavior.

### `sources/base-system/util-linux/tests/ts/cal/month`
- **Purpose:** Broad month/3-month mode regression matrix (Gregorian/Julian, week-start modes, week numbers, span sizes).
- **Important symbols/config:** `MYTIME="27 09 2006"`, `CAL_TEST_TIME` fixed, subtest name sanitized from option string.
- **Dependencies:** `TS_HELPER_CAL`, harness, `TERM=linux`.
- **Integration role:** Core combinational coverage for non-year modes and `-Sn` span behavior.
- **Risks:** Contains likely typo bug: `-3mj $MYTIMET` (`MYTIMET` undefined), which can alter/empty argument set and reduce test validity.
- **Study notes:** High-value file for option interaction mapping; audit undefined vars before trusting full coverage.

### `sources/base-system/util-linux/tests/ts/cal/sep1752`
- **Purpose:** Deep coverage of September 1752 (calendar reform month), including month/3-month/year and week-number/ISO-week addressing.
- **Important symbols/config:** `MYMONTH="09 1752"`, `MYYEAR="1752"`, `CAL_TEST_TIME`, split helpers `call_cal_simple` and `call_cal` with month/year subtest suffixing.
- **Dependencies:** `TS_HELPER_CAL`, harness functions, `TERM=linux`.
- **Integration role:** Primary historical-discontinuity regression suite for `cal`.
- **Risks:** Complex matrix can be harder to triage; naming logic depends on argument position assumptions.
- **Study notes:** Key file for validating Gregorian/Julian switch semantics and `--week=... --iso` handling.

### `sources/base-system/util-linux/tests/ts/cal/vertical`
- **Purpose:** Validate vertical layout (`v`/`-v` option combinations) across month/3-month, calendars, week starts, week numbers, and span values.
- **Important symbols/config:** `MYTIME="27 09 2006"`, `CAL_TEST_TIME`, options like `-1mv`, `-3mjwv`, `-vSn`.
- **Dependencies:** `TS_HELPER_CAL`, harness, `TERM=linux`.
- **Integration role:** Dedicated vertical-rendering regression counterpart to `month`.
- **Risks:** Same likely typo as `month`: `-3mjv $MYTIMET` (undefined variable), potentially weakening one branch of coverage.
- **Study notes:** Compare with `month` when isolating orientation-specific formatting bugs.

### `sources/base-system/util-linux/tests/ts/cal/weekarg`
- **Purpose:** Test explicit `--week=<n>` argument behavior across calendar systems, display spans, and selected colorized runs.
- **Important symbols/config:** Dynamic test names from option/week args, scenarios for week 40, tricky week 53 year (`2010`), and week 54/52 edge checks.
- **Dependencies:** `TS_CMD_CAL`, `ts_inhibit_custom_colorscheme`, `ts_skip_ncurses`, `TERM=linux`.
- **Integration role:** Verifies week-addressed calendar entry points and edge week numbering semantics.
- **Risks:** Mixed plain/color execution paths; coverage biased toward selected combinations rather than full matrix.
- **Study notes:** Good source for understanding expected behavior when week number is the primary locator.

### `sources/base-system/util-linux/tests/ts/cal/weeknum`
- **Purpose:** Exercise week-number corner cases across a fixed set of years and option families (`-y*`, `-3*` variants).
- **Important symbols/config:** Year loop `2001 2002 2003 2009 2010 2011 2012`; subtests keyed by compact option strings.
- **Dependencies:** `TS_CMD_CAL`, harness utilities, `TERM=linux`.
- **Integration role:** Regression net for known problematic year transitions and ISO-like week boundaries.
- **Risks:** Hardcoded year list may miss newer edge years; repeated output in one subtest can enlarge diffs.
- **Study notes:** Useful baseline when changing week-number algorithms.

### `sources/base-system/util-linux/tests/ts/cal/year`
- **Purpose:** Validate `--year`-style option family (`-y...`) across Gregorian/Julian, week-start modes, and week-number toggles.
- **Important symbols/config:** `MYTIME="29 11 2006"`, concise option matrix (`-ym`, `-ys`, `-ymjw`, etc.).
- **Dependencies:** `TS_CMD_CAL`, `functions.sh`, `TERM=linux`.
- **Integration role:** Canonical year-view regression coverage; foundational companion to `column`.
- **Risks:** Single date anchor may not expose year-boundary corner cases by itself.
- **Study notes:** Start here for straightforward year-mode behavior before diving into edge-focused suites (`bigyear`, `weeknum`).


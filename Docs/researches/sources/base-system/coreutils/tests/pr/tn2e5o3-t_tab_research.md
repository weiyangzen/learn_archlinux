# Research: sources/base-system/coreutils/tests/pr/tn2e5o3-t_tab

Source group: `group-001211-c082b97a9c67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/pr/pr-tests.pl`
- **Purpose:** Main Perl test driver for `pr`; defines a large regression matrix (`@tv`) and targeted bug regressions, then runs them via Coreutils test harness.
- **Important symbols/config:** `@ENV{LANGUAGE,LANG,LC_ALL}='C'` for stable output; `$common_option_prefix='--date-format="-- Date/Time --" -h x'` normalizes headers; `$normalize_strerror` strips variable strerror tails; `triple_test` expands test modes before `run_tests`.
- **Dependencies/integration/risk notes:** Depends on Coreutils Perl harness functions (`triple_test`, `run_tests`) and fixture files under `$abs_srcdir/tests/pr`; highly sensitive to whitespace, tabs, form-feed (`\f`), and exact page-header text.

## `sources/base-system/coreutils/tests/pr/t-0FF`
- Input fixture with **leading form-feeds** (empty pages at file start) to test FF-at-start behavior.
- Encodes truncation/column-edge cases with numbered guide lines and embedded `\f`.
- Used by `pr-tests.pl` cases expecting `0FF` semantics; risk is invisible control characters being edited accidentally.

## `sources/base-system/coreutils/tests/pr/t-FF`
- Input fixture for **form-feeds inside text**, including repeated FF clusters and page-boundary transitions.
- Contains long lines and marker rows used for truncation/column assertions.
- Core regression source for many `-a/-b/-m/+page/-l` combinations; brittle to whitespace/control-char normalization.

## `sources/base-system/coreutils/tests/pr/t-bl`
- Variant fixture focused on **blank-line numbering** (`-n`) and skipped-page behavior.
- Includes intentional empty lines at specific positions called out in header comments.
- Supports tests where line-number continuity across FF/blank lines is validated; risk: editors trimming blank lines break expectations.

## `sources/base-system/coreutils/tests/pr/t-t`
- Baseline input “without FF set by hand” for normal pagination/column tests.
- Contains guides for truncation and multi-page continuation without manual FF separators.
- Feeds many `-l`, `-f`, `-a/-b`, and `+page` tests; used as canonical non-FF scenario.

## `sources/base-system/coreutils/tests/pr/tFFn`
- FF-in-text fixture where FF control chars are placed at line ends with newline-separated transitions.
- Exercises parser behavior around FF + newline sequencing.
- Used for subtle page-break state handling regressions; easy to corrupt because FF placement is not visually obvious.

## `sources/base-system/coreutils/tests/pr/tFFt`
- FF-in-text fixture with FF immediately adjacent to following text segments.
- Stresses boundary handling when FF is inline/tight (different from newline-separated variant).
- Paired with `tFFn` in tests to cover alternate control-char paths.

## `sources/base-system/coreutils/tests/pr/tFFt-bl`
- Combines inline FF placement with blank-line-heavy content.
- Targets interactions between page breaks and line numbering over blank regions.
- Used by `-n` related expected-output tests; whitespace preservation is critical.

## `sources/base-system/coreutils/tests/pr/tFFt-ll`
- Specialized fixture using `<<< >>>` delimiters and very long logical lines.
- Designed for width/truncation and alignment behavior (`-W/-w/-J`) under FF boundaries.
- Acts as source for expected files like `w72l24f-ll`; risks include truncation marker drift.

## `sources/base-system/coreutils/tests/pr/tFFt-lm`
- Similar styled fixture for long-line/marker testing, tuned for merge/multi-column scenarios.
- Used in `-m` and width/alignment combinations.
- Verifies column packing with FF transitions and constrained widths.

## `sources/base-system/coreutils/tests/pr/tFnFt`
- Fixture representing alternating FF/newline patterns (`F n F t` style transitions).
- Expands FF arrangement coverage beyond contiguous `FF` runs.
- Helps catch state bugs in page accounting when separators are split across lines.

## `sources/base-system/coreutils/tests/pr/t_notab`
- No-tab long-text fixture for `-2`, `-w/-W`, `-s/-S` separator/width semantics.
- Long homogeneous lines make truncation and separator effects easy to compare.
- Used to validate POSIX-like multi-column behavior without tab-expansion confounders.

## `sources/base-system/coreutils/tests/pr/t_tab`
- Tab-containing fixture used for `-e` expansion and numbering-with-tabs tests.
- Includes mixed single and double tab gaps to test column alignment decisions.
- Drives expected outputs `tne8*`, `tn2e*` families.

## `sources/base-system/coreutils/tests/pr/t_tab_`
- Variant of tab fixture where `:` appears as alternate input tab char on early lines.
- Supports tests like `-e:8` where tab input character is customized.
- Ensures non-default tab-char parsing doesn’t affect normal TAB handling unexpectedly.

## `sources/base-system/coreutils/tests/pr/ta3-0FF`
- Expected output fixture for `-t -a -3` style runs with FF-at-start input.
- Reflects no header/footer output (`-t`) while preserving FF-driven pagination behavior.
- Integration: referenced by tests like `ta3-0FF`; sensitive to tab/spacing in packed columns.

## `sources/base-system/coreutils/tests/pr/ta3-FF`
- Expected output for `-t -a -3` with FF-in-text input.
- Validates across-column pagination and truncation when headers are suppressed.
- Companion to `ta3-0FF`, differing only by FF placement pattern in input.

## `sources/base-system/coreutils/tests/pr/tb3-0FF`
- Expected output for `-t -b -3` on FF-at-start scenarios (column fill direction variant).
- Captures different distribution of lines across columns vs `-a`.
- Used to ensure `-b` semantics remain stable with manual FF pages.

## `sources/base-system/coreutils/tests/pr/tb3-FF`
- Expected output for `-t -b -3` with FF-in-text inputs.
- Verifies page breaks, truncation, and column placement under `-b` ordering.
- Pairs with `tb3-0FF` to isolate FF-position effects.

## `sources/base-system/coreutils/tests/pr/tn`
- Canonical expected output for numbered baseline (`-n`) style scenarios.
- Mirrors `t-t` content shape but with line numbering applied.
- Used for numbering overflow/format/spacing checks across long multi-page input.

## `sources/base-system/coreutils/tests/pr/tn2e5o3-t_tab`
- Expected output for tab-expansion + numbering + 2-column + left-margin combination (`-t -n -2 -e5 -o3` path).
- Encodes exact spacing/tab placement after expansion and columnization.
- Regression-sensitive to any tab-width or margin arithmetic changes.

## `sources/base-system/coreutils/tests/pr/tn2e8-t_tab`
- Expected output for `-t -n -2 -e8` behavior with tabs.
- Validates alignment when numbering and tab expansion coexist in multi-column mode.
- Baseline comparator for related `o3`/separator variants.

## `sources/base-system/coreutils/tests/pr/tn2e8o3-t_tab`
- Expected output for `-t -n -2 -e8 -o3`.
- Focuses on interaction between left margin and expanded tab fields.
- Companion to `tn2e8-t_tab` to isolate `-o` impact.

## `sources/base-system/coreutils/tests/pr/tn_2e8-t_tab`
- Expected output for custom number separator (`-n:`) with `-2 -e8`.
- Confirms number separator formatting does not corrupt tab-driven layout.
- Dependency: tab fixture input from `t_tab`.

## `sources/base-system/coreutils/tests/pr/tn_2e8S-t_tab`
- Expected output for `-n:` + `-2 -e8` + explicit separator string (`-S----`).
- Tests separator insertion in multi-column output with tabbed source lines.
- Helps prevent regressions where separator width/placement shifts columns.

## `sources/base-system/coreutils/tests/pr/tne8-t_tab`
- Expected output for single-column numbering with tab expansion (`-t -n -e8`).
- Demonstrates that numbering TAB and text TAB handling remain distinct.
- Used in POSIX-compatibility checks noted in driver comments.

## `sources/base-system/coreutils/tests/pr/tne8o3-t_tab`
- Expected output for `-t -n -e8 -o3`.
- Verifies left-margin prefix plus expanded-tab alignment in single-column mode.
- Acts as margin variant of `tne8-t_tab`.

## `sources/base-system/coreutils/tests/pr/tt-0FF`
- Expected output for `-T` mode on FF-at-start input.
- `-T` removes headers/footers and also suppresses “FF set by hand” effects per test intent.
- Used to contrast against `-t` outputs (`t*` files) and ensure option semantics differ correctly.

## `sources/base-system/coreutils/tests/pr/tt-FF`
- `-T` expected output for FF-in-text input.
- Validates that content flows without header/footer and without honoring manual FF page eject semantics.
- Companion to `tt-0FF`, covering FF placement in body text.

## `sources/base-system/coreutils/tests/pr/tt-bl`
- `-T` + blank-line numbering expected fixture.
- Checks numbering continuity and blank-line behavior when both headers and manual FF effects are suppressed.
- Works with `-n`/`-a`/`-b` combinations in the matrix.

## `sources/base-system/coreutils/tests/pr/tt-t`
- `-T` baseline expected output for non-manual-FF input (`t-t` family).
- Essentially no-header/footer stream with standard pagination/column logic.
- Used to compare `-t` vs `-T` behavior where FF handling may diverge.

## `sources/base-system/coreutils/tests/pr/tta3-0FF`
- Expected output for `-T -a -3` with FF-at-start source.
- Validates across-column mode under `-T` suppression rules.
- Pair of `ta3-0FF` for option-differentiation regression checks.

## `sources/base-system/coreutils/tests/pr/tta3-FF`
- Expected output for `-T -a -3` with FF-in-text source.
- Captures truncated 3-column stream without headers/manual-FF effects.
- Useful for verifying `-T` does not accidentally retain `-t` behavior.

## `sources/base-system/coreutils/tests/pr/ttb3-0FF`
- Expected output for `-T -b -3` on FF-at-start input.
- Tests down-column distribution variant (`-b`) under `-T`.
- Companion to `tb3-0FF` for `-t` vs `-T` semantic split.

## `sources/base-system/coreutils/tests/pr/ttb3-FF`
- Expected output for `-T -b -3` with FF-in-text patterns.
- Verifies combination of column-ordering and FF suppression rules.
- Paired with `ttb3-0FF` and `tb3-FF` for cross-option consistency.

## `sources/base-system/coreutils/tests/pr/w72l24f-ll`
- Full expected paginated output (with normalized header `-- Date/Time -- ... x ... Page N`) for width/length/form-feed scenario.
- Key config reflected: width `72`, length `24`, `-f` form-feed mode; includes explicit page breaks and blank pages.
- Central oracle for `-W/-w` + FF + header behavior; fragile to any header-format or pagination counter changes.


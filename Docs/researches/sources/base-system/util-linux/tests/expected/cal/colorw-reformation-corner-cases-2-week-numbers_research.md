# Research: sources/base-system/util-linux/tests/expected/cal/colorw-reformation-corner-cases-2-week-numbers

Source group: `group-009304-155bebb8c676`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1m-month`
Purpose: golden output for `cal` Gregorian, Monday-first, single month at extreme year `2147483646`.  
Key config: `-m` style weekday base; month view.  
Deps/role: exact stdout fixture for regression tests.  
Risks/study: catches integer-overflow/date-rollover and spacing alignment bugs.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1m-year`
Purpose: golden output for Gregorian, Monday-first, single-month “year-address” case at `2147483646`.  
Key config: Monday-first header/layout.  
Deps/role: validates argument parsing + rendering at huge year bounds.  
Risks/study: off-by-one weekday at extreme years.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1mj-month`
Purpose: Julian day-number month output at huge year.  
Key config: `j` mode (day-of-year numbers), Monday-first.  
Deps/role: fixture for numeric-width/padding in Julian mode.  
Risks/study: day-number continuity and alignment (3-digit cells).

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1mj-year`
Purpose: Julian, Monday-first, year-address baseline at huge year.  
Key config: day-of-year numbering.  
Deps/role: verifies early-year numbering in Julian mode.  
Risks/study: start-of-year offset correctness.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1mjw-month`
Purpose: Julian month with ISO-like week-number column, huge year.  
Key config: `j` + week numbers + Monday-first.  
Deps/role: checks combined feature formatting.  
Risks/study: week rollover (`52 -> 1`) and left-column width.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1mjw-year`
Purpose: Julian year-address with week numbers at huge year.  
Key config: `j` + `w` + Monday-first.  
Deps/role: regression for week index in first weeks of year.  
Risks/study: wrong week-year mapping at boundaries.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1mw-month`
Purpose: Gregorian month + week numbers at huge year (Monday-first).  
Key config: week-number column enabled.  
Deps/role: verifies week-column + date grid composition.  
Risks/study: year transition week numbering.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1mw-year`
Purpose: Gregorian year-address + week numbers (Monday-first) at huge year.  
Key config: week numbers on single-month output.  
Deps/role: catches boundary week numbering drift.  
Risks/study: first-week indexing errors.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1s-month`
Purpose: Gregorian Sunday-first month at huge year.  
Key config: Sunday-based weekdays.  
Deps/role: fixture for alternate week base.  
Risks/study: weekday-base switch regression.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1s-year`
Purpose: Gregorian Sunday-first year-address case at huge year.  
Key config: Sunday-first header.  
Deps/role: validates consistent Sunday-base behavior across year addressing.  
Risks/study: day-column shift by one.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1sj-month`
Purpose: Julian Sunday-first month at huge year.  
Key config: `j` + Sunday-first.  
Deps/role: fixture for combined mode correctness.  
Risks/study: numeric width and column shifts.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1sj-year`
Purpose: Julian Sunday-first year-address at huge year.  
Key config: `j` + Sunday week base.  
Deps/role: verifies first-month rendering in this mode.  
Risks/study: start-day placement bugs.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1sjw-month`
Purpose: Julian Sunday-first month with week numbers at huge year.  
Key config: `j` + `w` + Sunday-first.  
Deps/role: validates left week column and right grid alignment.  
Risks/study: week 53 handling.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1sjw-year`
Purpose: Julian Sunday-first year-address with week numbers.  
Key config: week-numbered Sunday-first view.  
Deps/role: boundary test for first-week content.  
Risks/study: week/year crossover mislabeling.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1sw-month`
Purpose: Gregorian Sunday-first month with week numbers at huge year.  
Key config: `w` enabled, Sunday-first.  
Deps/role: tests combined options in Gregorian mode.  
Risks/study: week 53 and carry into next year.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-1sw-year`
Purpose: Gregorian Sunday-first year-address with week numbers at huge year.  
Key config: week-number column + Sunday base.  
Deps/role: regression on initial-week rendering.  
Risks/study: off-by-one week number.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-3m-month`
Purpose: Gregorian 3-month strip around huge-year boundary (`2147483646->2147483647`).  
Key config: Monday-first, 3-column month layout.  
Deps/role: validates multi-month wrapping and year transition printing.  
Risks/study: cross-year month sequencing.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-3mj-month`
Purpose: Julian 3-month strip across huge-year boundary.  
Key config: day-of-year numbers over year rollover.  
Deps/role: checks reset from `365` to `1`.  
Risks/study: DOY rollover + spacing.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-3mjw-month`
Purpose: Julian 3-month + week numbers at huge-year boundary.  
Key config: `j` + `w` + 3-month.  
Deps/role: combined stress case for rollover in two dimensions (DOY/week).  
Risks/study: week reset and carry errors.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-3mw-month`
Purpose: Gregorian 3-month + week numbers around huge-year boundary.  
Key config: Monday-first week numbers.  
Deps/role: verifies month strip plus week column rendering.  
Risks/study: week 1 positioning in January.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-3s-month`
Purpose: Gregorian Sunday-first 3-month strip across boundary.  
Key config: Sunday-based headings.  
Deps/role: alternate-base counterpart to `bigyear-3m-month`.  
Risks/study: mis-shifted first-week cells.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-3sj-month`
Purpose: Julian Sunday-first 3-month strip across boundary.  
Key config: DOY numbers, Sunday-first.  
Deps/role: checks combined alternate-base Julian output.  
Risks/study: DOY/week-start coupling bugs.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-3sjw-month`
Purpose: Julian Sunday-first 3-month with week numbers across boundary.  
Key config: `j` + `w` + Sunday-first.  
Deps/role: high-combinatorial fixture.  
Risks/study: week 53 and DOY reset interaction.

## FILE: `sources/base-system/util-linux/tests/expected/cal/bigyear-3sw-month`
Purpose: Gregorian Sunday-first 3-month with week numbers around boundary.  
Key config: Sunday week base + week-number column.  
Deps/role: validates full matrix option behavior at extreme year values.  
Risks/study: cross-year week-number continuity.

## FILE: `sources/base-system/util-linux/tests/expected/cal/color`
Purpose: empty expected output sentinel for a color-mode scenario.  
Key config: no visible payload.  
Deps/role: verifies command path that should emit nothing.  
Risks/study: accidental stdout noise breaks test.

## FILE: `sources/base-system/util-linux/tests/expected/cal/color-first-day`
Purpose: ANSI-colored month highlighting first supported day (`0001-01-01`).  
Key config: escape sequences for header/weekend/today/highlight.  
Deps/role: validates exact ANSI token order and reset codes.  
Risks/study: brittle to color palette/escape formatting changes.

## FILE: `sources/base-system/util-linux/tests/expected/cal/color-last-day`
Purpose: ANSI-colored 3-month view around upper day edge (`9999/10000`) with highlighted last day.  
Key config: multi-month color rendering, highlight + resets.  
Deps/role: boundary + color correctness fixture.  
Risks/study: overflow/date-limit behavior and escape nesting.

## FILE: `sources/base-system/util-linux/tests/expected/cal/color-reformation-corner-cases-1`
Purpose: colored September 1752 with highlight near skipped reformation days.  
Key config: Gregorian reformation gap + ANSI highlight on day 2.  
Deps/role: validates historical-gap handling in colored mode.  
Risks/study: wrong missing-day window or bad highlight placement.

## FILE: `sources/base-system/util-linux/tests/expected/cal/color-reformation-corner-cases-2`
Purpose: same reformation month without special highlighted missing-edge day.  
Key config: colorized weekdays/weekends only.  
Deps/role: control case for corner-case set.  
Risks/study: hidden dependence between highlight logic and gap handling.

## FILE: `sources/base-system/util-linux/tests/expected/cal/color-reformation-corner-cases-3`
Purpose: second control variant for 1752 reformation in color mode.  
Key config: identical visible grid; different invocation path likely.  
Deps/role: ensures multiple code paths converge to same output.  
Risks/study: path-specific branching regressions.

## FILE: `sources/base-system/util-linux/tests/expected/cal/color-reformation-corner-cases-4`
Purpose: reformation month with highlight on first post-gap day (`14`).  
Key config: ANSI reverse/highlight around day 14.  
Deps/role: confirms target-day mapping through calendar discontinuity.  
Risks/study: day index computed in continuous vs discontinuous timeline.

## FILE: `sources/base-system/util-linux/tests/expected/cal/color-vertical`
Purpose: colored vertical-layout month output.  
Key config: weekday rows (`Su..Sa`) with colored day cells and highlight.  
Deps/role: verifies vertical rendering + color stack.  
Risks/study: alignment under escape sequences.

## FILE: `sources/base-system/util-linux/tests/expected/cal/color-vertical-week`
Purpose: colored vertical layout plus week-number row in green.  
Key config: vertical mode + week-number footer.  
Deps/role: tests additive feature rendering in colored vertical view.  
Risks/study: footer placement and color reset leakage.

## FILE: `sources/base-system/util-linux/tests/expected/cal/colorw`
Purpose: empty-output sentinel for color+week scenario variant.  
Key config: no text expected.  
Deps/role: protects against unintended output in disabled/unsupported path.  
Risks/study: debug prints or whitespace drift.

## FILE: `sources/base-system/util-linux/tests/expected/cal/colorw-first-day-week-numbers`
Purpose: colored first-day boundary with week-number column.  
Key config: ANSI + week numbers + first-day highlight.  
Deps/role: verifies combined formatting at lower date edge.  
Risks/study: left-column width + escape-sequence interactions.

## FILE: `sources/base-system/util-linux/tests/expected/cal/colorw-last-day-week-numbers`
Purpose: colored upper-bound boundary with week numbers across 3 months.  
Key config: highlight last day and week-number column colors.  
Deps/role: stress test for long colored lines and resets.  
Risks/study: week number correctness near year 10000.

## FILE: `sources/base-system/util-linux/tests/expected/cal/colorw-reformation-corner-cases-1-week-numbers`
Purpose: color + week-number rendering for Sep 1752 with highlight on day 2.  
Key config: Gregorian gap + ANSI + week numbers.  
Deps/role: compound corner-case regression fixture.  
Risks/study: inconsistent week-number computation through missing dates.

## FILE: `sources/base-system/util-linux/tests/expected/cal/colorw-reformation-corner-cases-2-week-numbers`
Purpose: control variant for reformation + color + week numbers.  
Key config: same grid without special highlight.  
Deps/role: checks stable base rendering for comparison.  
Risks/study: accidental variant divergence.

## FILE: `sources/base-system/util-linux/tests/expected/cal/colorw-reformation-corner-cases-3-week-numbers`
Purpose: second control variant for same reformation/week-number scenario.  
Key config: equivalent output, different invocation path likely.  
Deps/role: validates path equivalence.  
Risks/study: branch-specific side effects.

## FILE: `sources/base-system/util-linux/tests/expected/cal/colorw-reformation-corner-cases-4-week-numbers`
Purpose: highlight on Sep 14 in reformation month with week numbers.  
Key config: ANSI highlight + week numbers + skipped days.  
Deps/role: target-day correctness in discontinuous month.  
Risks/study: wrong row/column mapping for highlighted day.

## FILE: `sources/base-system/util-linux/tests/expected/cal/column-5`
Purpose: full-year display in 5 columns.  
Key config: non-default month column count (`5`).  
Deps/role: verifies pagination/line-wrapping of month blocks.  
Risks/study: spacing drift when terminal assumptions change.

## FILE: `sources/base-system/util-linux/tests/expected/cal/column-6`
Purpose: full-year display in 6 columns.  
Key config: month columns = `6`.  
Deps/role: layout stress with denser horizontal packing.  
Risks/study: header centering and block boundary alignment.

## FILE: `sources/base-system/util-linux/tests/expected/cal/column-auto`
Purpose: auto-column year layout.  
Key config: adaptive column count (here 3).  
Deps/role: regression for width-based auto layout decisions.  
Risks/study: environment-dependent width can make fixtures brittle.

## FILE: `sources/base-system/util-linux/tests/expected/cal/jan1753-3w`
Purpose: Sunday-based week-number view around Jan 1753.  
Key config: 3-month block with week numbers across reformation-era boundary.  
Deps/role: validates week numbers after historical gap period.  
Risks/study: week-year transitions around Dec/Jan.

## FILE: `sources/base-system/util-linux/tests/expected/cal/jan1753-monday`
Purpose: Monday-based counterpart of `jan1753-3w`.  
Key config: Monday week base + week numbers.  
Deps/role: ensures both week-base systems are correct post-1752 gap.  
Risks/study: one-day shift regressions.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-1m`
Purpose: baseline Gregorian Monday-first single month fixture (Sep 2006).  
Key config: plain numeric days.  
Deps/role: core sanity test for default non-Julian month view.  
Risks/study: fundamental layout regressions.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-1mj`
Purpose: baseline Julian Monday-first single month fixture.  
Key config: day-of-year numbers.  
Deps/role: baseline for Julian formatting.  
Risks/study: DOY conversion errors.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-1mjw`
Purpose: Julian Monday-first month with week numbers.  
Key config: `j` + `w`.  
Deps/role: validates combined numeric grid and week column.  
Risks/study: left column alignment.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-1mw`
Purpose: Gregorian Monday-first month with week numbers.  
Key config: `w` enabled.  
Deps/role: baseline week-number fixture.  
Risks/study: wrong week start in first row.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-1s`
Purpose: Gregorian Sunday-first single month baseline.  
Key config: Sunday-based headings/order.  
Deps/role: tests alternate week base default month rendering.  
Risks/study: shifted headers/cells.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-1sj`
Purpose: Julian Sunday-first single month baseline.  
Key config: `j` + Sunday week base.  
Deps/role: baseline for this option combination.  
Risks/study: DOY + week-base interaction.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-1sjw`
Purpose: Julian Sunday-first with week numbers.  
Key config: `j` + `w` + Sunday-first.  
Deps/role: verifies full combo in single-month mode.  
Risks/study: week column off-by-one.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-1sw`
Purpose: Gregorian Sunday-first with week numbers.  
Key config: Sunday-based week numbering layout.  
Deps/role: counterpart to `month-1mw`.  
Risks/study: row assignment differences by week base.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-3m`
Purpose: Gregorian Monday-first 3-month baseline.  
Key config: centered current month with neighbors.  
Deps/role: validates multi-month table composition.  
Risks/study: inter-month row-height normalization.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-3mj`
Purpose: Julian Monday-first 3-month baseline.  
Key config: DOY in multi-month strip.  
Deps/role: checks cross-month DOY continuity.  
Risks/study: month boundary numbering.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-3mjw`
Purpose: Julian Monday-first 3-month with week numbers.  
Key config: `j` + `w` + 3-month.  
Deps/role: verifies combined render in wider layout.  
Risks/study: first/last week placement in each month panel.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-3mw`
Purpose: Gregorian Monday-first 3-month with week numbers.  
Key config: week column in each panel.  
Deps/role: baseline combined fixture.  
Risks/study: column spacing under variable week labels.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-3s`
Purpose: Gregorian Sunday-first 3-month baseline.  
Key config: Sunday-based headers in all three panels.  
Deps/role: alternate-base multi-month reference.  
Risks/study: panel-specific day shift inconsistencies.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-3sj`
Purpose: Julian Sunday-first 3-month baseline.  
Key config: DOY + Sunday-first.  
Deps/role: reference for this combination.  
Risks/study: DOY row segmentation.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-3sjw`
Purpose: Julian Sunday-first 3-month + week numbers.  
Key config: full option combo.  
Deps/role: validates table width and week columns across three panels.  
Risks/study: week label overlap/alignment.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-3sw`
Purpose: Gregorian Sunday-first 3-month + week numbers.  
Key config: week numbers + Sunday base.  
Deps/role: counterpart to `month-3mw`.  
Risks/study: week-number basis mismatch.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-Sn201`
Purpose: extreme span output (very long multi-page 3-month blocks).  
Key config: large span parameter (`Sn201`), Sunday-first monthly grids.  
Deps/role: stress test for long-run generation and pagination consistency.  
Risks/study: performance, memory, and cumulative alignment drift.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-Sn21`
Purpose: large span output (`Sn21`) with repeated 3-month blocks.  
Key config: medium-long span test.  
Deps/role: validates sequence continuity and stable formatting over many months.  
Risks/study: off-by-one month progression.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-Sn3`
Purpose: normal span output (`Sn3`) baseline.  
Key config: short span around target month.  
Deps/role: quick regression for span feature.  
Risks/study: span anchor month placement.

## FILE: `sources/base-system/util-linux/tests/expected/cal/month-Sn51`
Purpose: very large span output (`Sn51`).  
Key config: long continuous month listing.  
Deps/role: broad regression for month iteration correctness.  
Risks/study: date iteration bugs over many years.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1m-month`
Purpose: Gregorian Sep 1752 month with missing days (reformation gap).  
Key config: Monday-first and gap `2 -> 14`.  
Deps/role: canonical historical-discontinuity fixture.  
Risks/study: gap handling and row packing.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1m-year`
Purpose: Gregorian Monday-first year-address baseline for 1752.  
Key config: January layout sanity for reformation year context.  
Deps/role: confirms non-September months unaffected.  
Risks/study: unintended global offset from gap logic.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1mj-month`
Purpose: Julian numbering for Sep 1752 with Gregorian gap representation.  
Key config: DOY jumps (`246 -> 258`) reflect skipped dates.  
Deps/role: validates gap-aware DOY mapping.  
Risks/study: continuity assumptions in DOY conversion.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1mj-year`
Purpose: Julian Monday-first year-address for 1752 baseline.  
Key config: January DOY start.  
Deps/role: control for year-level Julian rendering around gap year.  
Risks/study: year-wide state contamination from Sep special case.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1mjw-month`
Purpose: Sep 1752 Julian + week numbers (Monday-first).  
Key config: week numbers `36-38` with DOY jump.  
Deps/role: verifies week/gap/DOY combined logic.  
Risks/study: week line compaction after missing days.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1mjw-year`
Purpose: 1752 Julian Monday-first year-address with week numbers.  
Key config: first weeks in January.  
Deps/role: control fixture for `j+w` year mode.  
Risks/study: week base consistency.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1mw-month`
Purpose: Sep 1752 Gregorian Monday-first with week numbers.  
Key config: week rows around discontinuity.  
Deps/role: canonical reformation + week-number test.  
Risks/study: missing-day compression affecting week labels.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1mw-year`
Purpose: Gregorian 1752 Monday-first year-address with week numbers.  
Key config: January-only view control.  
Deps/role: verifies baseline week numbering in that year.  
Risks/study: unintended dependence on September gap path.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1s-month`
Purpose: Sep 1752 Gregorian Sunday-first month with gap.  
Key config: Sunday header + missing days.  
Deps/role: alternate-base reformation fixture.  
Risks/study: week-base-specific gap placement.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1s-year`
Purpose: 1752 Sunday-first year-address baseline.  
Key config: January control view.  
Deps/role: confirms baseline before applying special-month logic.  
Risks/study: Sunday-base drift.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1sj-month`
Purpose: Sep 1752 Julian Sunday-first month with DOY jump.  
Key config: day-of-year values skip range.  
Deps/role: combines Sunday-base, Julian, reformation.  
Risks/study: DOY+gap algorithm correctness.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1sj-year`
Purpose: 1752 Julian Sunday-first year-address control.  
Key config: January DOY baseline.  
Deps/role: base fixture for this mode.  
Risks/study: off-by-one placement.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1sjw-month`
Purpose: Sep 1752 Julian Sunday-first with week numbers.  
Key config: week rows `36-38`, DOY jump.  
Deps/role: key combination regression.  
Risks/study: week-number stability with discontinuous dates.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1sjw-year`
Purpose: 1752 Julian Sunday-first year-address with week numbers.  
Key config: January control for `j+w+s`.  
Deps/role: reference for parsing/render path.  
Risks/study: mode interaction regressions.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1sw-month`
Purpose: Sep 1752 Gregorian Sunday-first with week numbers.  
Key config: discontinuity + week numbers.  
Deps/role: counterpart to `sep1752-1mw-month`.  
Risks/study: week labels during skipped dates.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-1sw-year`
Purpose: 1752 Gregorian Sunday-first year-address with week numbers.  
Key config: January control.  
Deps/role: confirms stable year-mode rendering.  
Risks/study: week-base mismatch.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-3m-month`
Purpose: Gregorian 3-month window around Sep 1752 discontinuity (Mon-first).  
Key config: Aug/Sep/Oct with skipped Sep days.  
Deps/role: verifies neighbor-month integrity around reformation month.  
Risks/study: month-bridge row balancing.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-3mj-month`
Purpose: Julian 3-month around Sep 1752 with DOY jumps.  
Key config: DOY continuity through missing days representation.  
Deps/role: complex historical + numeric fixture.  
Risks/study: wrong DOY progression across month boundaries.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-3mjw-month`
Purpose: Julian 3-month around Sep 1752 with week numbers (Mon-first).  
Key config: `j+w`, discontinuity month centered.  
Deps/role: validates multi-panel week numbering with gap.  
Risks/study: duplicated/missing weeks.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-3mw-month`
Purpose: Gregorian 3-month around Sep 1752 with week numbers (Mon-first).  
Key config: discontinuity and week columns across panels.  
Deps/role: checks formatting symmetry across months with uneven rows.  
Risks/study: misaligned panel heights.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-3s-month`
Purpose: Gregorian Sunday-first 3-month around reformation.  
Key config: Sunday week base, skipped days in Sep.  
Deps/role: alternate-base historical fixture.  
Risks/study: start-day shifts around gap.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-3sj-month`
Purpose: Julian Sunday-first 3-month around reformation.  
Key config: DOY + Sunday-first + gap.  
Deps/role: full-combo historical multi-panel reference.  
Risks/study: DOY cell placement errors.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-3sjw-month`
Purpose: Julian Sunday-first 3-month + week numbers around reformation.  
Key config: `j+w+s`, discontinuity case.  
Deps/role: regression for maximum feature combination.  
Risks/study: week continuity across skipped date region.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-3sw-month`
Purpose: Gregorian Sunday-first 3-month + week numbers around reformation.  
Key config: week-numbered Sunday-base panels.  
Deps/role: counterpart to `sep1752-3mw-month`.  
Risks/study: week index drift due to missing days.

## FILE: `sources/base-system/util-linux/tests/expected/cal/sep1752-week-iso`
Purpose: week-addressed Gregorian output for Sep 1752 (`address by week number`).  
Key config: ISO-like week selection path.  
Deps/role: validates `weekarg`-style addressing semantics in gap year.  
Risks/study: ambiguity between locale/ISO week definitions.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-1mjv`
Purpose: vertical Julian Monday-first single-month view.  
Key config: weekdays as rows, DOY as columns.  
Deps/role: verifies vertical transpose formatting.  
Risks/study: sparse leading cells and padding.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-1mjwv`
Purpose: vertical Julian Monday-first + week-number row.  
Key config: `v` + `j` + `w`.  
Deps/role: ensures footer week row in vertical mode.  
Risks/study: row/column count mismatch.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-1mv`
Purpose: vertical Gregorian Monday-first single-month view.  
Key config: transpose without DOY.  
Deps/role: baseline vertical rendering fixture.  
Risks/study: alignment of short/long weekday rows.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-1mwv`
Purpose: vertical Gregorian Monday-first with week-number footer.  
Key config: `v` + week numbers.  
Deps/role: tests combined vertical+week rendering.  
Risks/study: footer positioning.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-1sjv`
Purpose: vertical Julian Sunday-first single-month view.  
Key config: Sunday row first + DOY.  
Deps/role: alternate-base vertical reference.  
Risks/study: weekday ordering bugs.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-1sjwv`
Purpose: vertical Julian Sunday-first with week-number footer.  
Key config: `v+j+w+s`.  
Deps/role: checks full option combo in vertical 1-month mode.  
Risks/study: spacing under wider numeric cells.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-1sv`
Purpose: vertical Gregorian Sunday-first single-month.  
Key config: Sunday-first transpose.  
Deps/role: baseline for Sunday vertical layout.  
Risks/study: row ordering errors.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-1swv`
Purpose: vertical Gregorian Sunday-first with week-number footer.  
Key config: `v+w+s`.  
Deps/role: verifies week footer with Sunday order.  
Risks/study: week footer values by base day.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-3mjv`
Purpose: vertical Julian 3-month view (sample shows Dec 2017–Feb 2018).  
Key config: multi-panel vertical, DOY values.  
Deps/role: checks panelized transpose mode.  
Risks/study: month boundary and leap-year-adjacent values.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-3mjwv`
Purpose: vertical Julian 3-month with week-number footer rows.  
Key config: `3m+v+j+w`.  
Deps/role: ensures each panel prints consistent footer week sequence.  
Risks/study: duplicated/shifted week numbers between panels.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-3mv`
Purpose: vertical Gregorian 3-month baseline.  
Key config: transposed multi-month grid.  
Deps/role: base fixture for `-3 -v` style rendering.  
Risks/study: inter-panel alignment.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-3mwv`
Purpose: vertical Gregorian 3-month with week-number footers.  
Key config: `3m+v+w`.  
Deps/role: validates week numbers in transposed multi-panel layout.  
Risks/study: footer width and column alignment.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-3sjv`
Purpose: vertical Julian Sunday-first 3-month view.  
Key config: Sunday row-first + DOY.  
Deps/role: alternate-base multi-panel vertical fixture.  
Risks/study: row ordering across panels.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-3sjwv`
Purpose: vertical Julian Sunday-first 3-month + week-number footers.  
Key config: `3m+v+j+w+s`.  
Deps/role: full-combination vertical regression.  
Risks/study: footer and panel synchronization.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-3sv`
Purpose: vertical Gregorian Sunday-first 3-month view.  
Key config: Sunday-first transposed panels.  
Deps/role: baseline Sunday vertical multi-month.  
Risks/study: day-row placement across month starts.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-3swv`
Purpose: vertical Gregorian Sunday-first 3-month with week-number footers.  
Key config: `3m+v+w+s`.  
Deps/role: verifies final combined non-Julian vertical mode.  
Risks/study: week sequence per panel.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-vSn201`
Purpose: extreme-span vertical output (`vSn201`), many sequential 3-month panels.  
Key config: large span + vertical transpose + Sunday-first.  
Deps/role: stress/perf/reference for long vertical runs.  
Risks/study: cumulative formatting drift and runtime cost.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-vSn21`
Purpose: large-span vertical output (`vSn21`).  
Key config: medium-long vertical span.  
Deps/role: validates month stepping and stable transpose formatting.  
Risks/study: off-by-one panel transitions.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-vSn3`
Purpose: normal-span vertical output (`vSn3`).  
Key config: short vertical span baseline.  
Deps/role: quick regression target for vertical span feature.  
Risks/study: anchor month positioning.

## FILE: `sources/base-system/util-linux/tests/expected/cal/vertical-vSn51`
Purpose: very-large-span vertical output (`vSn51`).  
Key config: long sequential vertical panels.  
Deps/role: comprehensive iteration correctness check.  
Risks/study: long-run memory/format robustness.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-1m-week53`
Purpose: Gregorian Monday-first month addressed by week `53` (Jan 2010).  
Key config: week-address argument path.  
Deps/role: validates selecting month context by week number.  
Risks/study: week-year ambiguity near New Year.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-1m-week53-color`
Purpose: color variant of `weekarg-1m-week53`, highlighting week number.  
Key config: reverse-video ANSI on selected week/day.  
Deps/role: ensures selection highlighting is exact.  
Risks/study: wrong token highlighted or reset leakage.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-1mj-week53`
Purpose: Julian counterpart of week-53 month addressing.  
Key config: DOY output + week arg.  
Deps/role: verifies week addressing in Julian mode.  
Risks/study: mismatch between DOY and week row.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-1mj-week53-color`
Purpose: colored Julian week-53 month-address fixture.  
Key config: ANSI highlight on selected week row.  
Deps/role: tests colored week selection in Julian output.  
Risks/study: highlight index off-by-one.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-3m-week40`
Purpose: Gregorian Monday-first 3-month output addressed by week `40`.  
Key config: target week centered in middle month (Oct 2013).  
Deps/role: tests week-address navigation in multi-month mode.  
Risks/study: wrong center month/window around target week.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-3m-week40-color`
Purpose: color variant for `week40` multi-month week addressing.  
Key config: reverse-video week-number/day selection.  
Deps/role: validates selection painting in 3-month grid.  
Risks/study: highlighting wrong panel row.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-3m-week52-color`
Purpose: colored week-52 selection around Dec 2000/Jan 2001.  
Key config: highlight selected week number and selected day (`31`).  
Deps/role: boundary-week selection regression.  
Risks/study: year crossover target-day mapping.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-3m-week53-color`
Purpose: colored week-53 selection around Dec 2009/Jan 2010.  
Key config: highlights both week row and week label `53`.  
Deps/role: validates rare week-53 selection path.  
Risks/study: incorrect existence/placement of week 53.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-3mj-week40`
Purpose: Julian Monday-first 3-month week-40 addressing.  
Key config: DOY + week-arg.  
Deps/role: counterpart to Gregorian weekarg fixture.  
Risks/study: week->date mapping in Julian mode.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-3mj-week40-color`
Purpose: colored version of Julian 3-month week-40 addressing.  
Key config: ANSI highlight of selected week/day.  
Deps/role: validates color selection overlays in Julian multi-month.  
Risks/study: highlight offset in numeric wide cells.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-3s-week40`
Purpose: Gregorian Sunday-first 3-month week-40 addressing.  
Key config: Sunday-based week indexing.  
Deps/role: ensures week-arg semantics under alternate week base.  
Risks/study: interpreting week 40 differently than Monday-base.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-3s-week54-color`
Purpose: colored Sunday-first week-54 edge case around Dec 2000.  
Key config: rare week `54` row and highlighted day `31`.  
Deps/role: confirms support for Sunday-based week count reaching 54.  
Risks/study: assumptions that max week is 53.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-3sj-week40`
Purpose: Julian Sunday-first 3-month week-40 addressing.  
Key config: DOY + Sunday week base.  
Deps/role: completes weekarg matrix across calendar modes.  
Risks/study: combined-mode mapping bugs.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-m-week40`
Purpose: Gregorian Monday-first 1-month week-40 addressed output.  
Key config: October 2013 centered by week number.  
Deps/role: single-month weekarg baseline.  
Risks/study: wrong month selected for week input.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-mj-week40`
Purpose: Julian Monday-first single-month week-40 addressed output.  
Key config: DOY + week address.  
Deps/role: single-month Julian weekarg baseline.  
Risks/study: start-row miscalculation.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-s-week40`
Purpose: Gregorian Sunday-first single-month week-40 addressed output.  
Key config: Sunday week base.  
Deps/role: weekarg baseline for Sunday-first non-Julian mode.  
Risks/study: week-numbering convention mismatch.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weekarg-sj-week40`
Purpose: Julian Sunday-first single-month week-40 addressed output.  
Key config: DOY + Sunday-first.  
Deps/role: completes single-month weekarg matrix.  
Risks/study: week row shift by one day.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weeknum`
Purpose: empty sentinel for week-number test harness path.  
Key config: no expected text.  
Deps/role: catches unintended output for control case.  
Risks/study: stray stdout breaks fixture.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weeknum-3mjw`
Purpose: Julian Monday-first 3-month with week numbers across selected years.  
Key config: multiple year samples (2000–2012) emphasizing edge weeks.  
Deps/role: broad regression corpus for week-number algorithm in Julian mode.  
Risks/study: leap years and week 53 transitions.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weeknum-3mw`
Purpose: Gregorian Monday-first 3-month with week numbers across edge years.  
Key config: repeated Dec/Jan/Feb slices.  
Deps/role: validates week numbering around year boundaries.  
Risks/study: ISO-week computation drift.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weeknum-3sjw`
Purpose: Julian Sunday-first 3-month week-number corpus.  
Key config: includes week 54 cases in Sunday convention.  
Deps/role: tests alternate week base in Julian counting.  
Risks/study: assumed max-week constraints.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weeknum-3sw`
Purpose: Gregorian Sunday-first 3-month week-number corpus.  
Key config: Dec/Jan/Feb slices, Sunday-based weeks.  
Deps/role: week-number algorithm regression for Sunday mode.  
Risks/study: week 53/54 handling.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weeknum-ymjw`
Purpose: Julian Monday-first year view with week numbers (multiple years).  
Key config: full 12-month pages for `2001,2002,2003,2009,2010,2011,2012`.  
Deps/role: end-to-end yearly week-number correctness corpus.  
Risks/study: long-page formatting and per-month week continuity.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weeknum-ymw`
Purpose: Gregorian Monday-first year view with week numbers (same multi-year set).  
Key config: month blocks with left week columns.  
Deps/role: canonical annual ISO-like week regression.  
Risks/study: month-to-month week increments and year rollover.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weeknum-ysjw`
Purpose: Julian Sunday-first year view with week numbers (multi-year set).  
Key config: Sunday-based annual week numbering.  
Deps/role: validates annual output in alternate base + Julian mode.  
Risks/study: 53/54-week behavior and consistency across months.

## FILE: `sources/base-system/util-linux/tests/expected/cal/weeknum-ysw`
Purpose: Gregorian Sunday-first year view with week numbers (multi-year set).  
Key config: Sunday-based annual grids.  
Deps/role: annual counterpart to `weeknum-3sw`.  
Risks/study: convention-dependent week numbering drift.

## FILE: `sources/base-system/util-linux/tests/expected/cal/year-ym`
Purpose: Gregorian Monday-first annual view baseline (2006).  
Key config: year layout without week numbers.  
Deps/role: foundational yearly rendering fixture.  
Risks/study: month block alignment/centering.

## FILE: `sources/base-system/util-linux/tests/expected/cal/year-ymj`
Purpose: Julian Monday-first annual view baseline (2006).  
Key config: DOY cells in 12-month year layout.  
Deps/role: foundational Julian annual rendering fixture.  
Risks/study: DOY widths and monthly boundaries.

## FILE: `sources/base-system/util-linux/tests/expected/cal/year-ymjw`
Purpose: Julian Monday-first annual view with week numbers (2006).  
Key config: `y+j+w`.  
Deps/role: yearly combined-mode regression.  
Risks/study: dense layout spacing and week correctness.

## FILE: `sources/base-system/util-linux/tests/expected/cal/year-ymw`
Purpose: Gregorian Monday-first annual view with week numbers (2006).  
Key config: `y+w` annual grid.  
Deps/role: canonical year+week fixture.  
Risks/study: first/last week numbering in annual context.

---

Study note across this group: these are all **golden output fixtures** for util-linux `cal`; the biggest maintenance risk is brittleness to formatting changes (spacing, locale, ANSI escapes) even when logic is correct. A practical review strategy is to diff by scenario family (`bigyear`, `sep1752`, `weekarg`, `weeknum`, `vertical`, `color`) and verify date math separately from text layout.


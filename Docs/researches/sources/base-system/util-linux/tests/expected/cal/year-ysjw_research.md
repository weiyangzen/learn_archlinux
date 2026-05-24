# Research: sources/base-system/util-linux/tests/expected/cal/year-ysjw

Source group: `group-009305-c32f989a26fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/cal/year-ys`
- **Purpose:** Golden output for `cal` full-year view of **2006** in **Gregorian mode**, with **Sunday-first weeks** and **no week-number column**.
- **Important symbols/config:**  
  - Title line: `Gregorian - Sunday-based week`  
  - 12-month year layout (3 months per row), abbreviated weekday headers `Su Mo ... Sa`.
- **Dependencies:** Depends on `cal` text renderer, calendar calculation logic, and stable English month/weekday labels/spacing.
- **Integration role:** Used by test harness as exact expected stdout; validates month alignment, day placement, and block formatting.
- **Risks:** Highly brittle to formatting changes (column width, spacing, headers), locale differences, or wording tweaks; semantic correctness and presentation are coupled.
- **Study notes:** Serves as baseline “plain year” case in this group; compare against `*-w` and `*-j*` variants to isolate week-number and Julian-mode behavior.

### `sources/base-system/util-linux/tests/expected/cal/year-ysj`
- **Purpose:** Golden output for `cal` year view of **2006** in **Julian day-of-year mode**, **Sunday-first**, without week numbers.
- **Important symbols/config:**  
  - Title: `Julian - Sunday-based week`  
  - Day cells show ordinal day numbers (`1..365`) instead of day-of-month values.  
  - Wider weekday labels (`Sun Mon Tue ... Sat`) due to 3-digit fields.
- **Dependencies:** Same renderer plus Julian conversion logic (Gregorian date -> day-of-year).
- **Integration role:** Verifies correct ordinal progression and carry across month boundaries while preserving Sunday-first grid layout.
- **Risks:** Sensitive to padding/field-width changes and header text; non-leap-year only (2006), so leap handling is not exercised here.
- **Study notes:** Good reference for validating transition points like Jan/Feb/Mar starts and year-end `365`.

### `sources/base-system/util-linux/tests/expected/cal/year-ysjw`
- **Purpose:** Golden output for **Julian mode + Sunday-first + week-number column** for year **2006**.
- **Important symbols/config:**  
  - Title: `Julian - Sunday-based week with week numbers`  
  - Leftmost numeric week column plus Julian day-of-year cells.
- **Dependencies:** Combines three logic paths: week-start policy, week-number calculation, and Julian day rendering.
- **Integration role:** Cross-feature regression guard for interaction effects (week numbers must align with Julian day rows).
- **Risks:** Most brittle file in this set due to compounded formatting constraints; week-number algorithm changes can cause broad diffs.
- **Study notes:** Use to detect whether row/week indexing remains stable when both alternate day representation and week labels are enabled.

### `sources/base-system/util-linux/tests/expected/cal/year-ysw`
- **Purpose:** Golden output for **Gregorian + Sunday-first + week numbers** for full year **2006**.
- **Important symbols/config:**  
  - Title: `Gregorian - Sunday-based week with week numbers`  
  - Left week-number column with regular day-of-month cells.
- **Dependencies:** Gregorian date layout plus week-number computation and fixed-width text formatting.
- **Integration role:** Baseline for week-number behavior in standard Gregorian rendering; pairs with `year-ys` to isolate `-w` effects.
- **Risks:** Exact-text fragility (spacing/header names); week-number definition changes (or locale-driven calendar conventions) can invalidate expected output.
- **Study notes:** Together with `year-ysjw`, this file helps separate issues in week-number logic from issues in Julian conversion logic.


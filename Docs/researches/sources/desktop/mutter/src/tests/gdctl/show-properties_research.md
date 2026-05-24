# Research: sources/desktop/mutter/src/tests/gdctl/show-properties

Source group: `group-011672-ca37df4ac775`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/mutter/src/tests/gdctl/show`
- **Purpose:** Golden/output fixture for baseline `gdctl show` display-state reporting (current monitor modes + logical monitor mapping, without full mode catalogs/properties).
- **Important symbols/config:** `Monitors`, per-monitor identity (`DP-*`, `Vendor`, `Product`, `Serial`), `Current mode`, `Preferences.Backlight`, `Logical monitors` (`Position`, `Scale`, `Transform`, `Primary`).
- **Dependencies:** Tied to `gdctl` text formatter, monitor model objects, and deterministic test monitor setup (two fake DP monitors).
- **Integration role:** Serves as expected output for regression tests validating default summary view and logical layout math (notably mixed fractional scales and offset position `(1536,0)`).
- **Risks:** Brittle to formatting changes (tree glyphs, spacing), float rendering precision (`1.6666666269302368`), connector naming changes, or backend defaults for primary/layout.
- **Study notes:** Compare against `show-modes`/`show-properties`/`show-verbose` to understand option layering; this file is the minimal “state snapshot” view.

### FILE: `sources/desktop/mutter/src/tests/gdctl/show-modes`
- **Purpose:** Golden fixture for mode-list view: extends baseline output with all available modes per monitor.
- **Important symbols/config:** `Modes (4)` blocks and per-mode entries (`WxH@Hz`) for each monitor; retains logical monitor section from baseline.
- **Dependencies:** Requires stable mode enumeration order from monitor backend/test fixture and stable formatting for mode lines.
- **Integration role:** Verifies CLI path that exposes capability inventory (available modes) rather than only active mode.
- **Risks:** Mode ordering and availability can vary if backend policy changes; ASCII tree structure is highly snapshot-sensitive; duplicate `└──` style branches make visual structure easy to break in refactors.
- **Study notes:** Delta from `show` is specifically “available modes” visibility; per-mode metadata is still absent here (that appears in `show-verbose`).

### FILE: `sources/desktop/mutter/src/tests/gdctl/show-properties`
- **Purpose:** Golden fixture for property-focused view: adds monitor/mode/global property maps and active mode details.
- **Important symbols/config:** Mode metadata (`Dimension`, `Refresh rate`, `Preferred scale`, `Supported scales`, `is-current`, `is-preferred`), monitor properties (`is-builtin`, `display-name`, `is-for-lease`, `color-mode`, `supported-color-modes`, `rgb-range`), global properties (`layout-mode`, `supports-changing-layout-mode`).
- **Dependencies:** Depends on property key naming and serialization from Mutter monitor stack and color/layout capability reporting.
- **Integration role:** Guards contract for external tooling/scripts that parse richer capability/properties output.
- **Risks:** Property key rename/add/remove will break snapshot tests; float/list formatting is fragile; color/layout defaults may vary by backend policy.
- **Study notes:** This file is the best map of the semantic property surface; use it to identify which fields are intended to be machine-visible in `gdctl`.

### FILE: `sources/desktop/mutter/src/tests/gdctl/show-verbose`
- **Purpose:** Max-detail golden fixture combining mode catalogs and full per-mode/per-monitor/per-layout properties.
- **Important symbols/config:** Superset structure: `Modes (4)` with full metadata for each mode, monitor properties, logical monitor properties, and global properties.
- **Dependencies:** Union of dependencies from `show-modes` and `show-properties`; especially sensitive to mode capability computation (`Supported scales`) and property emission.
- **Integration role:** End-to-end regression target for the most verbose CLI path; validates completeness and consistency across all reporting layers.
- **Risks:** Highest churn surface and most brittle snapshot due to volume, ordering, and float precision; small formatter changes cascade into large diffs.
- **Study notes:** Treat as canonical superset when investigating output regressions; differences from other fixtures should be explainable as strict feature-subset reductions.


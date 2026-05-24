# Research: sources/desktop/plasma-desktop/layout-templates/org.kde.plasma.desktop.emptyPanel/contents/layout.js

Source group: `group-011938-264533f16918`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/layout-templates/org.kde.plasma.desktop.emptyPanel/contents/layout.js`

### Purpose
Defines the initial placement and size of a newly created Plasma panel in the `emptyPanel` layout template. It tries to choose an unused screen edge before falling back to default behavior.

### Important Symbols / Configuration
- `new Panel`: creates the panel instance being configured.
- `panel.screen`: current screen of the new panel; used to scope collision checks.
- `panelIds`: list of existing panel IDs (provided by Plasma scripting environment).
- `panelById(id)`: resolves panel objects from IDs.
- `freeEdges`: local edge-availability map (`bottom/top/left/right`).
- `tmpPanel.location`: edge occupied by an existing panel.
- `panel.location`: selected final edge for the new panel.
- `gridUnit`: Plasma sizing unit; height is set via `panel.height = gridUnit * 2`.

### Dependencies
- Plasma desktop layout scripting API (`Panel`, `panelIds`, `panelById`, `gridUnit`).
- Assumes `location` values are string keys matching `freeEdges` (`"bottom"`, `"top"`, `"left"`, `"right"`).

### Integration Role
Runs as part of the layout template initialization to avoid stacking multiple panels on the same edge of the same screen. It improves default UX by preferring a free edge and setting a compact panel height.

### Risks / Edge Cases
- `for (i = 0; ...)` uses undeclared `i` (implicit global in non-strict JS), which can leak state across scripts.
- If `tmpPanel.location` is unexpected or missing, edge occupancy may be tracked incorrectly.
- When all edges are occupied, fallback sets `"top"` even though comment says “leave default value”; behavior and comment are slightly inconsistent.
- No explicit handling for multi-screen race/update timing beyond current `panelIds` snapshot.

### Study Notes
- Edge selection priority is fixed: `bottom -> top -> left -> right`.
- Occupancy checks are screen-local (`tmpPanel.screen == panelScreen`), so panels on other screens do not affect placement.
- New panel is explicitly excluded from occupancy checks via ID comparison.


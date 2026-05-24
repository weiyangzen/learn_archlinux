# Research: sources/desktop/plasma-desktop/layout-templates/org.kde.plasma.desktop.defaultPanel/contents/layout.js

Source group: `group-011936-4f8737175c29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/layout-templates/org.kde.plasma.desktop.defaultPanel/contents/layout.js`

### Purpose
Defines the default Plasma panel layout at desktop-template initialization time: panel sizing, optional width constraint for ultrawide screens, and the default widget sequence.

### Important symbols and configuration
- `panel = new Panel`: creates the panel instance through Plasma layout scripting API.
- `panelScreen = panel.screen`: captures the target screen for geometry checks.
- `panel.height = 2 * Math.ceil(gridUnit * 2.5 / 2)`: sets an even-numbered panel height, tuned for icons-only task manager usability.
- `maximumAspectRatio = 21/9`: cap logic for horizontal panels.
- Horizontal width cap block:
  - `geo = screenGeometry(panelScreen)`
  - `maximumWidth = ceil(geo.height * 21/9)`
  - If `geo.width > maximumWidth`, enforce centered fixed length via:
    - `panel.alignment = "center"`
    - `panel.minimumLength = panel.maximumLength = maximumWidth`
- Widget order:
  1. kickoff
  2. pager
  3. icontasks
  4. marginsseparator
  5. optional `kimpanel` (IME panel) based on locale whitelist
  6. systemtray
  7. digitalclock
  8. showdesktop
- Locale gating:
  - `langIds` whitelist of language IDs expected to commonly require IME backend support.
  - `if (langIds.indexOf(languageId) != -1) panel.addWidget("org.kde.plasma.kimpanel")`.

### Dependencies
- Plasma desktop layout scripting environment globals/APIs:
  - `Panel`, `screenGeometry(...)`, `gridUnit`, `languageId`.
- Plasmoid/plugin IDs must exist in runtime:
  - `org.kde.plasma.kickoff`, `pager`, `icontasks`, `marginsseparator`, `kimpanel`, `systemtray`, `digitalclock`, `showdesktop`.
- Behavior note in comment depends on `ShellCorona::addPanel` auto edge placement.

### Integration role
This file is a template component for default desktop panel provisioning. It influences first-run/user-reset layout consistency, especially panel ergonomics and default task/navigation/system widgets.

### Risks / maintenance concerns
- Static IME whitelist can drift from real distribution/backend behavior and locale variants.
- Locale match is exact; non-listed or differently formatted IDs may miss `kimpanel`.
- 21:9 width cap is policy-driven; may feel restrictive on some ultrawide workflows.
- Hardcoded widget IDs assume plugins are available; missing components could degrade template results.

### Study notes
- Validate how `languageId` is normalized in this scripting context (e.g., `zh_CN` vs `zh-CN` style).
- Check fallback behavior when optional widgets/plugins are unavailable.
- Compare with other layout templates to understand policy differences (panel size/alignment/IME handling).


# Research: sources/desktop/plasma-desktop/layout-templates/org.kde.plasma.desktop.appmenubar/contents/layout.js

Source group: `group-011934-4fb42df97ad4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/layout-templates/org.kde.plasma.desktop.appmenubar/contents/layout.js`

### Purpose
Defines a minimal Plasma layout template that creates a single top panel and places the global application menu widget on it.

### Important Symbols / Configuration
- `new Panel`: Instantiates a Plasma panel object.
- `panel.location = "top"`: Anchors panel to the top screen edge.
- `panel.height = Math.round(gridUnit * 1.5)`: Sets panel height relative to Plasma’s `gridUnit` sizing metric.
- `panel.addWidget("org.kde.plasma.appmenu")`: Inserts the AppMenu plasmoid (global menubar).

### Dependencies
- Plasma layout scripting runtime (provides `Panel`, `gridUnit`).
- Plasmoid plugin ID `org.kde.plasma.appmenu` must be installed/available.
- KDE Plasma shell layout template loading mechanism.

### Integration Role
This file is the executable layout definition for template `org.kde.plasma.desktop.appmenubar`; it is likely applied when selecting that desktop layout preset, producing a top global menubar panel.

### Risks / Edge Cases
- If `org.kde.plasma.appmenu` is missing, panel may be created without the intended widget.
- Hardcoded `top` location may conflict with existing user panel setups when applied.
- Height scaling (`1.5 * gridUnit`) may look too small/large across DPI or theme variations, though `gridUnit` helps adapt.

### Study Notes
- The script is intentionally minimal: no conditional logic, no fallback widget, no multi-screen handling.
- Useful as a reference for Plasma template basics: instantiate panel, set geometry, add widgets by plugin ID.


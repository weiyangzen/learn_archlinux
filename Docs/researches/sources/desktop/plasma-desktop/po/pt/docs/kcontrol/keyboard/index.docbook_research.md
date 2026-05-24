# Research: sources/desktop/plasma-desktop/po/pt/docs/kcontrol/keyboard/index.docbook

Source group: `group-012197-b355dcebf918`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt/docs/kcontrol/keyboard/index.docbook`

### Purpose
Portuguese (`pt`) DocBook user manual page for KDE Plasma’s Keyboard System Settings module (`kcontrol/keyboard`). It explains UI behavior and options for end users, not implementation code.

### Important symbols/configuration
- Document type and localization setup:
  - `<!DOCTYPE ... kdedbx45.dtd>` ties this file to KDE DocBook tooling.
  - Entity toggles include `% Portuguese "INCLUDE"` and `lang="&language;"`, indicating language-specific build behavior via shared entities.
- Metadata:
  - `<date>2016-03-18</date>`, `<releaseinfo>Plasma 5.7</releaseinfo>` suggest content age and target release context.
- Main content sections (`sect1`):
  - `hardware`: keyboard model, NumLock at startup, key repeat, delay/rate, test area.
  - `layouts`: layout indicator, switching policy (application/window/global/screen), shortcut types (X.org-managed vs Plasma-managed), adding/removing layouts, “extra layouts”/spare layouts concept and X.org limits.
  - `advanced`: advanced keyboard options and XKB/XKeyboardConfig reference.

### Dependencies
- KDE documentation toolchain and DTD (`kdedbx45.dtd`).
- Shared entity definitions for author/language tokens (`&Mike.McBride;`, `&plasma;`, `&GUI;`, etc.), likely resolved from project-wide DocBook entity files.
- External conceptual dependency on X11/XKB/X.org behavior (described in user-facing terms).

### Integration role
- Part of localized Plasma desktop documentation under `po/pt/docs`.
- Feeds help/manual output for Portuguese users in System Settings keyboard module.
- Bridges UI labels and platform behavior expectations, especially around layout switching and XKB constraints.

### Risks
- Staleness risk: references Plasma 5.7 (2016) and X11-centric behavior; may diverge from current Plasma/X11/Wayland realities.
- Terminology drift: translated UI strings may no longer exactly match current interface labels.
- External link durability risk (`freedesktop.org` URL could move/change).
- Behavior caveats are broad (“may not work” cases), which can confuse users without environment-specific guidance.

### Study notes
- Treat this as product documentation, not authoritative runtime logic.
- If researching current behavior, cross-check with:
  - Current Keyboard KCM source and UI strings.
  - Wayland vs X11 handling of layout switching and shortcuts.
  - Current XKeyboardConfig docs and updated Plasma docs.


# Research: sources/desktop/kwin/po/ru/docs/kcontrol/kwintabbox/index.docbook

Source group: `group-011136-a0c39bb1e16f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ru/docs/kcontrol/kwintabbox/index.docbook`

### Purpose
Russian DocBook user documentation for KWin’s Window Switcher (`Alt+Tab`) settings module in KDE System Settings. It explains behavior and configuration of two switcher profiles: **Primary** and **Alternative**.

### Important symbols / configuration surface
- Document metadata:
  - `<article id="kwintabbox" ...>`
  - Date: `31 декабря 2020 г.`
  - Release target: `plasma 5.21`
- Localization/DocBook entities and DTD:
  - KDE DocBook DTD `kdedbx45.dtd`
  - `%Russian` and language entity usage
  - KDE entities such as `&Alt;`, `&Tab;`, `&systemsettings;`, `&dolphin;`, `&Windows;`
- Core configuration groups described:
  - `visualization` (theme, preview/config button, “show selected window”, compositor fallback note)
  - `shortcuts` (8 total shortcuts across Primary/Alternative; all windows vs current app windows; forward/backward)
  - `content` (sorting mode, include “Show Desktop”, one window per app)
  - `filter-windows-by` (desktop, activities/rooms, screen, visibility)

### Dependencies
- KDE documentation toolchain and entity catalog for build-time entity resolution.
- Tight conceptual dependency on KWin/System Settings UI terminology and feature availability (Plasma 5.21 behavior).
- Cross-link to related module:
  - `help:/kcontrol/kwinscreenedges/index.html` (screen edges actions).

### Integration role
- Acts as localized end-user help for KWin tabbox settings in KDE docs hierarchy (`kcontrol/kwintabbox`).
- Supports discoverability of advanced window filtering and dual-profile shortcut workflows.
- Bridges UI labels and expected runtime behavior for Russian-speaking users.

### Risks / maintenance concerns
- **UI drift risk**: label names, available visualizations, or feature semantics may diverge from newer Plasma versions.
- **Terminology consistency**: words like “комнаты” (activities) and screen/activity semantics must match actual UI translations.
- **Behavioral caveat clarity**: compositor-disabled fallback and “active screen = mouse pointer screen” are critical but easy to miss if UI changes.

### Study notes
- This file is descriptive docs only, not executable logic.
- Key mental model: two independent switcher profiles, each with its own shortcuts + filtering strategy.
- Advanced workflow emphasized: combine sorting + per-app collapsing + desktop/screen/activity filters for context-specific switching.


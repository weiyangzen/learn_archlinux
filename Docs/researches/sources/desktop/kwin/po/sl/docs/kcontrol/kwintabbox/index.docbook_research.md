# Research: sources/desktop/kwin/po/sl/docs/kcontrol/kwintabbox/index.docbook

Source group: `group-011160-fc883a64d553`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/sl/docs/kcontrol/kwintabbox/index.docbook`

### Purpose
Slovenian DocBook user documentation for KWin’s Task Switcher (`kwintabbox`) settings page in KDE System Settings. It explains behavior and configuration of window switching (primarily `Alt+Tab`) for end users.

### Important symbols / configuration surface
- Document metadata: `<article id="kwintabbox" lang="&language;">`, date `30.01.2023`, release `&plasma; 5.27`.
- Localization and DocBook setup:
  - DocType: KDE DocBook XML v4.5 variant (`dtd/kdedbx45.dtd`).
  - Entities: `% Slovenian "INCLUDE"`, `% addindex "IGNORE"`.
- Main structure IDs map to settings areas:
  - `windows-navigating`
  - `visualization`
  - `shortcuts`
  - `content`
  - `filter-windows-by`
- User-visible option model covered in text:
  - Two profiles: `Glavna` (Main) and `Nadomestna` (Alternative).
  - Visualization plugins/themes (e.g., Breeze, Flip/cover-flow-like modes, downloadable switchers).
  - Shortcut groups for all windows vs current application, forward/backward actions.
  - Content ordering/filtering: stacking order vs recently used, show desktop entry, per-app single window, minimized sorting.
  - Filters: virtual desktops, activities, screens, minimized state.

### Dependencies and references
- Depends on KDE DocBook toolchain and entity definitions (`&Alt;`, `&Tab;`, `&Ctrl;`, `&systemsettings;`, `&dolphin;`, `&Windows;`, etc.).
- Embedded image reference: `taskswitcher.png`.
- Cross-doc help link dependency: `help:/kcontrol/kwinscreenedges/index.html` (screen edges module).
- Translator/author metadata included for attribution.

### Integration role
This file is part of the Slovenian (`po/sl`) localized documentation set for KWin desktop settings. It provides the localized help content shown/packaged with KDE docs and aligns user-facing terminology with the actual settings UI.

### Risks / maintenance concerns
- Version drift risk: content is pegged to Plasma 5.27; UI labels/behavior may change in later Plasma releases.
- Localization consistency risk: exact option labels must match current Slovenian UI strings; any mismatch harms discoverability.
- Possible text quality issue: one paragraph starts with option label `D` where context indicates Activities (`Dejavnosti`), suggesting a translation/editing artifact.
- Runtime fallback behavior note (compositing disabled) may become outdated if compositor handling changes.

### Study notes
- Treat section IDs as a map from docs to UI tabs when auditing behavior.
- Verify `taskswitcher.png` and help link target existence in built docs.
- For future updates, prioritize checking:
  - Shortcut limits/count (main+alternative bindings).
  - Filter semantics (active screen = mouse-pointer screen, not active-window screen).
  - Visualization availability/compositor dependency wording.


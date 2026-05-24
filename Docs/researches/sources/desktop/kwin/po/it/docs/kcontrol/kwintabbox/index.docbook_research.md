# Research: sources/desktop/kwin/po/it/docs/kcontrol/kwintabbox/index.docbook

Source group: `group-011054-6f3e8fe3abb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/po/it/docs/kcontrol/kwintabbox/index.docbook`

**Purpose**
- Italian DocBook help page for KWin’s Task Switcher (`Alt+Tab`) settings module in KDE System Settings.
- Explains user-facing behavior and configuration of the **Primary** and **Alternative** task switcher profiles.

**Important Symbols / Configuration Surface**
- Document metadata: `article id="kwintabbox"`, `lang="&language;"`, date `30/01/2023`, release `Plasma 5.27`.
- Main section IDs used for structured help navigation:  
  - `windows-navigating`  
  - `visualization`  
  - `shortcuts`  
  - `content`  
  - `filter-windows-by`
- Key configurable concepts documented:
  - Visualization style (`Brezza`, circular, stack, etc.), preview/config button, “show selected window”.
  - Keyboard shortcut sets (up to 4 forward/backward per Primary and Alternative mode; all windows vs current application).
  - Content ordering/filtering (`stacking order` vs `recently used`, include “Show Desktop”, one window per app, minimized sorting).
  - Filter axes (virtual desktops, activities, screens, minimized state).
- Assets/links referenced:
  - Screenshot file: `taskswitcher.png`
  - Help link to screen edges module: `help:/kcontrol/kwinscreenedges/index.html`

**Dependencies**
- KDE DocBook toolchain and DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`, `dtd/kdedbx45.dtd`.
- KDE entity catalogs/macros (`&Alt;`, `&Tab;`, `&systemsettings;`, `&plasma;`, app entities like `&dolphin;`).
- Localization build system under `po/it` for Italian documentation packaging.

**Integration Role**
- Feeds localized in-app/offline help for KWin Task Switcher settings.
- Acts as documentation contract for UI behavior/options in System Settings; translators and doc maintainers rely on these labels/semantics matching actual UI strings.

**Risks**
- Version drift: tied to Plasma 5.27; UI/options may differ in newer Plasma versions.
- Terminology drift in translations (e.g., Activities/Virtual Desktop wording) can confuse users if UI strings changed.
- Fragile entity/link dependencies: missing entities, moved help targets, or absent `taskswitcher.png` can break doc build/rendering.
- Potential mismatch between documented shortcut limits/options and current implementation.

**Study Notes**
- Useful as a canonical map of Task Switcher feature dimensions (view, shortcuts, content, filters).
- For source research, cross-check this doc against:
  - KWin TabBox config keys and defaults.
  - Current System Settings UI labels in Italian.
  - Help URL/module IDs for navigability consistency.


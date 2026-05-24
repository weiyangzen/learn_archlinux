# Research: sources/desktop/kwin/po/pt_BR/docs/kcontrol/kwintabbox/index.docbook

Source group: `group-011123-105a5e4ca42a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/pt_BR/docs/kcontrol/kwintabbox/index.docbook`

- **Path:** [index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/pt_BR/docs/kcontrol/kwintabbox/index.docbook)
- **Purpose:** Brazilian Portuguese DocBook user documentation for KWin’s Task Switcher (`Alt+Tab`) settings page in KDE System Settings. Explains behavior and all user-facing configuration groups.
- **Important symbols/configuration:**
  - Doc identity: `<article id="kwintabbox" lang="&language;">`
  - Metadata: `<date>30/01/2023</date>`, `<releaseinfo>&plasma; 5.27</releaseinfo>`
  - Two config profiles are central: `Principal` and `Alternativo`
  - Main sections (`sect2` IDs): `visualization`, `shortcuts`, `content`, `filter-windows-by`
  - Key documented options: sorting criterion, one-window-per-app, minimized ordering, virtual desktops, activities, screens, minimization filters
- **Dependencies:**
  - DocBook DTD: `dtd/kdedbx45.dtd`
  - KDE entity set/macros: `&language;`, `&plasma;`, key entities like `&Alt;`, `&Tab;`, `&Ctrl;`
  - Local image asset reference: `taskswitcher.png`
  - Cross-doc link: `help:/kcontrol/kwinscreenedges/index.html` (Screen Edges module)
- **Integration role:** Part of KWin localized docs tree (`po/pt_BR/...`), likely compiled into KDE Help/Handbook output for System Settings module `kwintabbox`.
- **Risks / maintenance concerns:**
  - **Version drift:** text targets Plasma 5.27; UI labels/options may differ in later Plasma releases.
  - **Translation drift:** translated labels must stay synchronized with upstream source strings to avoid mismatch in UI navigation.
  - **Asset/link fragility:** missing `taskswitcher.png` or changed help URL would degrade rendered docs.
  - **Behavioral nuance risk:** “active screen = mouse pointer screen” is explicitly documented and may be misunderstood if runtime behavior changes.
- **Study notes:**
  - This file is descriptive UX documentation, not implementation logic.
  - For correctness checks, compare against upstream English doc for `kwintabbox` and current Plasma UI labels.
  - Validate that referenced visualization names (`Breeze`, `Cover Switch`, `Flip Switch`, `Medium Rounded`) still exist in target build.


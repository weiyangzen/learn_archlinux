# Research: sources/desktop/kwin/po/ca/docs/kcontrol/kwintabbox/index.docbook

Source group: `group-010969-4d6d7e34d45b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/ca/docs/kcontrol/kwintabbox/index.docbook`

**Purpose**
- Catalan DocBook user documentation for KWin’s Task Switcher (`kwintabbox`) settings module in System Settings.
- Explains end-user behavior and configuration of window switching (primarily `Alt+Tab`) across two profiles: `Principal` and `Alternativa`.

**Important symbols / configuration surfaces**
- Doc metadata: `<article id="kwintabbox" lang="&language;">`, date `30 de gener de 2023`, release `plasma 5.27`.
- Localization entities: `% Catalan "INCLUDE"`, translator entity, KDE/plasma entities (`&plasma;`, `&systemsettings;`, `&dolphin;`, `&Alt;`, `&Tab;`).
- Main section IDs map to UI domains:
  - `windows-navigating` (overview)
  - `visualization` (switcher style, preview/config, “show selected window”)
  - `shortcuts` (up to 4 shortcuts per profile; forward/reverse for all windows and current app)
  - `content` (sorting, desktop-peek entry, one window per app, minimized ordering)
  - `filter-windows-by` (virtual desktops, activities, screens, minimized/visible filters)
- External help integration link: `help:/kcontrol/kwinscreenedges/index.html` (screen-edge actions).

**Dependencies**
- KDE DocBook toolchain and DTD: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`, `dtd/kdedbx45.dtd`.
- Shared KDE documentation entity sets/macros for product/version/keys.
- Screenshot asset dependency: `taskswitcher.png`.

**Integration role in repo/product**
- Part of localized (`po/ca`) desktop docs for KWin control modules.
- Serves as UX contract/documentation for Task Switcher options exposed in KWin/System Settings UI.
- Cross-references related module docs (screen edges), helping navigation across settings docs.

**Risks / maintenance concerns**
- UI-string drift risk: option labels (e.g., visualization names, filter labels) may diverge from current UI if upstream changes.
- Behavior drift risk around compositor fallback and screen-selection semantics.
- Link rot risk for `help:/...` target if module paths are renamed.
- Asset coupling risk if `taskswitcher.png` changes location/name.

**Study notes**
- This file is descriptive, not executable logic; best used to infer intended UX and option taxonomy.
- The “two profile” model (`Principal`/`Alternativa`) and filter composition rules are key for understanding expected task-switch behavior.
- Mentions subtle behavior: active screen is mouse-pointer screen, not necessarily focused-window screen.


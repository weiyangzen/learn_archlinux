# Research: sources/desktop/kwin/po/nl/docs/kcontrol/kwintabbox/index.docbook

Source group: `group-011096-94ff3bd315c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/nl/docs/kcontrol/kwintabbox/index.docbook`

**Purpose**
- Dutch (`nl`) DocBook page for KWin’s Task Switcher (`kwintabbox`) settings in System Settings.
- Explains user-facing behavior and configuration of Alt+Tab-style window switching, including primary/alternative profiles.

**Important symbols / configuration**
- Document metadata: `<article id="kwintabbox" lang="&language;">`, date `2023-01-30`, release `plasma 5.27`.
- Structural section IDs used for help navigation/anchors:
  - `windows-navigating`
  - `visualization`
  - `shortcuts`
  - `content`
  - `filter-windows-by`
- UI-config concepts documented:
  - Two config sets: **Hoofd** / **Alternatief**
  - Visualization modes (e.g., Breeze, 3D styles, downloadable switchers)
  - Shortcut groups (all windows vs current application; forward/backward)
  - Content ordering/filter options (stack order vs recently used, one window per app, minimized ordering)
  - Filters by virtual desktop, activity, screen, minimization state
- Assets/links:
  - Screenshot `taskswitcher.png`
  - Internal help link: `help:/kcontrol/kwinscreenedges/index.html` (Screen Edges module)

**Dependencies**
- DocBook KDE DTD and entities:
  - `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - `dtd/kdedbx45.dtd`
  - Entity sets like `%Dutch`, `%addindex`, plus many KDE entities (`&Alt;`, `&Tab;`, `&systemsettings;`, `&dolphin;`, etc.).
- Depends on KDE docs toolchain resolving entities, labels, and localized help URIs.

**Integration role**
- Part of localized KDE/KWin documentation tree (`po/nl/...`), likely consumed by KDE docs build and Help Center packaging.
- Provides translator-maintained NL content for the same logical page as upstream source docs.

**Risks / quality concerns**
- Multiple apparent language/typo issues that may reduce clarity:
  - Mixed-language fragment: “selected in the list”
  - Typos/grammar examples: “d lijst”, “vensers”, “ed”, awkward phrasing in several paragraphs.
- Potential staleness risk: content tied to Plasma `5.27`; behavior/UI names may diverge in newer Plasma releases.
- Screenshot/visualization names may drift if plugin names or defaults changed upstream.

**Study notes**
- Compare against current English source for this page to identify translation drift and outdated UI strings.
- Validate all `<guilabel>` and option names against current KWin settings UI for NL consistency.
- Run DocBook validation + link/entity checks to catch unresolved entities and help URI regressions.


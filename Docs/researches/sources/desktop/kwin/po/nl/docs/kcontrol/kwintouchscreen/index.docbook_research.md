# Research: sources/desktop/kwin/po/nl/docs/kcontrol/kwintouchscreen/index.docbook

Source group: `group-011097-b9154b70c0cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/nl/docs/kcontrol/kwintouchscreen/index.docbook`

### Purpose
Dutch DocBook user documentation page for KWin touchscreen edge gestures (`Aanraakschermgebaren`) in System Settings. It explains how swipes from screen edges trigger effects and how users assign effects per edge.

### Important symbols / configuration
- Doc type and language setup:
  - `<!DOCTYPE article ... kdedbx45.dtd>` (KDE DocBook variant)
  - Entity flags: `% addindex "IGNORE"`, `% Dutch "INCLUDE"` (language-selection mechanism)
- Root metadata:
  - `<article id="kwintouchscreen" lang="&language;">`
  - `<date>2021-04-10</date>`
  - `<releaseinfo>Plasma 5.20</releaseinfo>`
- Cross-module linkage:
  - `<ulink url="help:/kcontrol/kwineffects/index.html">` points to Desktop Effects help page
  - Mentions categories/groups users must configure: `Werkruimte` and `Vensterbeheer`

### Dependencies
- KDE documentation toolchain and DTD (`kdedbx45.dtd`)
- Shared entities for author/language substitution (`&Mike.McBride;`, `&Freek.de.Kruijf;`, `&language;`)
- Help system URI target `help:/kcontrol/kwineffects/index.html` must resolve
- Behavioral dependency on KWin effects configuration (context menu items depend on enabled effects)

### Integration role
Acts as localized (`po/nl`) help content for the KWin touchscreen KCM documentation set. It bridges UI behavior (edge squares, assigned effects, context menu state) with prerequisite configuration in the separate Desktop Effects module.

### Risks
- Translation drift vs actual UI labels/options in newer Plasma versions (document is tagged Plasma 5.20).
- Hardcoded help target could break if module paths or IDs change.
- Terminology/keyword quality risk (`blind` in keywordset appears unusual in this context) may affect search relevance.

### Study notes
- This is user-facing guidance, not implementation logic.
- Core UX model documented:
  - Swipe from edge → trigger effect.
  - Blue square = edge has assigned effect.
  - Gray square = no effect assigned.
  - Available effect choices are constrained by enabled Desktop Effects.
- For broader analysis, compare with other locale versions or current upstream English source to detect stale/misaligned instructions.


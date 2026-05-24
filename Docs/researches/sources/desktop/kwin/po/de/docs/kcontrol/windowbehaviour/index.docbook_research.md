# Research: sources/desktop/kwin/po/de/docs/kcontrol/windowbehaviour/index.docbook

Source group: `group-010989-d443e88ed5e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/kwin/po/de/docs/kcontrol/windowbehaviour/index.docbook](/home/sansha/Github/learn_archlinux/sources/desktop/kwin/po/de/docs/kcontrol/windowbehaviour/index.docbook)

**Purpose**
- German DocBook user documentation for KWin’s “Fensterverhalten” (Window Behavior) settings module in KDE System Settings.
- Explains behavior-level UX options: focus/activation, titlebar actions, window mouse actions, moving/snapping, and advanced placement/toolwindow rules.

**Important symbols / configuration**
- Doc root and metadata: `<article id="windowbehaviour" lang="&language;">`, `<date>2021-04-09</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
- Build/language controls: DocBook DTD `kdedbx45.dtd`, entities `%German "INCLUDE"`, `%addindex "IGNORE"`.
- Section IDs define anchor map for help navigation: `action-focus`, `titlebar-actions`, `window-actions`, `action-moving`, `action-advanced`.
- Key configurable concepts documented:
  - Focus policies (6 modes, incl. click-to-focus, focus-follows-mouse variants).
  - Focus stealing prevention levels (`Keine` → `Extrem`).
  - Raise behavior timing, titlebar click/double-click/wheel actions, maximize-button mouse mapping.
  - Snap zones (screen edge, window edge, screen center), geometry overlay, window placement modes.

**Dependencies**
- Depends on KDE DocBook entity/macros (`&kwin;`, `&plasma;`, `&Alt;`, `&Tab;`, etc.) and KDE documentation toolchain.
- Semantically coupled to KWin/KCM UI strings and actual available options in Plasma.

**Integration role**
- Acts as localized end-user help content for the KWin window behavior control module.
- Provides explanatory context for UI options and expected behavior, including caveats users may encounter in certain focus modes.

**Risks**
- Version drift risk: content is labeled Plasma 5.20 (2021), so options/labels may diverge from newer KWin UI.
- Translation/UI mismatch risk if option names changed upstream.
- Embedded `FIXME` comments indicate known incompleteness (missing action descriptions), reducing doc coverage.
- Some behavior warnings (e.g., `Aktivierung unter Mauszeiger` limitations with Alt+Tab and prevention logic) are easy to miss but high-impact.

**Study notes**
- Treat this file as behavior semantics documentation, not source-of-truth implementation.
- Useful cross-reference targets: focus policy names and anti-focus-steal levels when mapping user reports to KWin config behavior.
- Section/anchor IDs are good entry points for tooling that links UI help to specific settings panes.


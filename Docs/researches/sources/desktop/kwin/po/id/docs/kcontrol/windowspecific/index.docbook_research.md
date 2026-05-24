# Research: sources/desktop/kwin/po/id/docs/kcontrol/windowspecific/index.docbook

Source group: `group-011045-9f5a040a6de2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/po/id/docs/kcontrol/windowspecific/index.docbook`

### Purpose
- Indonesian (`po/id`) DocBook manual page for **KWin Window Rules** in KDE System Settings.
- Explains how users define per-window behavior overrides (matching rules + enforced attributes), with walkthrough examples and app workarounds.

### Important symbols and configuration
- Doc structure: `<book id="windowspecific" lang="&language;">` with many `<chapter>`/`<sect*>` sections.
- Localization/entity setup via DocBook DTD and entities:
  - `<!DOCTYPE ... "dtd/kdedbx45.dtd">`
  - `<!ENTITY % Indonesian "INCLUDE">`
  - Heavy KDE entity usage: `&kwin;`, `&systemsettings;`, `&FDLNotice;`, `&underFDL;`, app entities (`&kopete;`, `&Emacs;`, etc.).
- Metadata indicates content age/scope:
  - `<date>23-06-2016</date>`
  - `<releaseinfo>Plasma 5.8</releaseinfo>`
- Core conceptual anchors:
  - Rule matching (`window-matching`)
  - Rule evaluation order (`rule-evaluation`)
  - Attribute parameter modes (`Jangan Pengaruhi`, `Terapkan Secara Awal`, `Ingat`, `Paksa`, temporary apply/force variants)
- Extensive intra-doc links with `linkend` IDs and UI labels (`<guilabel>`, `<guibutton>`, `<menuchoice>`).

### Dependencies
- KDE DocBook toolchain and KDE entity catalogs must resolve all named entities.
- Referenced image assets (`fileref="*.png"`) must exist in expected doc resources.
- External links used as references:
  - KDE UserBase KWin Rules pages/history
  - Qt `qregexp` docs
  - KDE bug report URL

### Integration role in repository
- Serves as localized end-user documentation for KWin window-specific settings in KDE docs tree.
- Likely built into KDE help/manual output alongside other languages; complements source docs by translating user workflows and troubleshooting patterns.

### Risks
- **Version drift**: content targets Plasma 5.8 (2016); UI paths/options may differ in newer Plasma/KWin.
- **Terminology/translation consistency**: some phrasing appears awkward/inconsistent, which may reduce clarity for users.
- **Link/tech staleness**: references to `QRegExp` and `kcmshell5` can become outdated as frameworks/UI evolve.
- **Asset fragility**: many screenshot dependencies; missing files will break rendered docs.

### Study notes
- This file is documentation-only; no runtime behavior is implemented here.
- Useful for mapping user-facing rule semantics to actual KWin features (especially precedence/evaluation and parameter effects).
- For cross-checking behavior, pair this doc with current upstream KWin rule implementation/UI docs because this translation reflects historical Plasma 5.8 state.


# Research: sources/desktop/plasma-desktop/po/nl/docs/kcontrol/splashscreen/index.docbook

Source group: `group-012177-c89144ec88cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/nl/docs/kcontrol/splashscreen/index.docbook`

- **Purpose**: Dutch DocBook user documentation for the Plasma System Settings “Splash Screen” module (`Opstartscherm`), explaining how to preview, select, and download splash themes.
- **Important symbols/configuration**:
  - Doc type: KDE DocBook XML 4.5 variant (`dtd/kdedbx45.dtd`).
  - Entities toggled in DTD subset: `% addindex "IGNORE"`, `% Dutch "INCLUDE"`.
  - Root metadata: `<article id="splashscreen" lang="&language;">`, `<date>2021-04-08</date>`, `<releaseinfo>Plasma 5.20</releaseinfo>`.
  - UI labels documented: `Voorbeeld opstartscherm`, `Nieuwe opstartschermen ophalen...`, `Installeren`, `Toepassen`.
  - External link for theme retrieval: KDE Store (`store.kde.org`).
- **Dependencies**:
  - KDE documentation toolchain and shared entity definitions (e.g., `&language;`, `&Anne-Marie.Mahfouf.mail;`, `&Freek.de.Kruijf;`, `&systemsettings;`).
  - Screenshot assets referenced by filename: `splash-main.png`, `get-new-theme.png`.
  - Network access assumption for “Get New” workflow.
- **Integration role**:
  - Lives under `po/nl/docs`, so it is part of localized end-user help shipped with Plasma desktop docs.
  - Mirrors functional flow of the splash KCM: browse installed themes, preview, fetch new themes, apply selected theme.
- **Risks / maintenance concerns**:
  - Version drift: content anchored to Plasma 5.20 may not match newer UI behavior/text.
  - External URL consistency issue: `url="http://store.kde-look.org"` while visible text is `https://store.kde.org`.
  - Screenshot staleness can reduce trust if current UI differs.
  - Translation drift risk if source (likely English) changes and NL doc is not updated.
- **Study notes**:
  - Useful as a source of canonical Dutch UI terminology for splashscreen/KCM actions.
  - Confirms expected user journey and button-level interactions for QA or localization checks.



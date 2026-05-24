# Research: sources/desktop/plasma-desktop/po/sl/docs/kcontrol/kcm_recentFiles/index.docbook

Source group: `group-012266-13371b71c807`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sl/docs/kcontrol/kcm_recentFiles/index.docbook`

### Purpose
Slovenian DocBook help page for the Plasma System Settings module **Recent Files** (`kcm_recentFiles`), describing:
- history retention window,
- history-clearing actions,
- per-application tracking scope and blacklist behavior.

### Important symbols / configuration
- `<article id="kcm_recentFiles" lang="&language;">`: binds this document to the KCM help topic and localized language entity.
- Doc metadata:
  - `<date>30.11.2023</date>`
  - `<releaseinfo>Plasma 6.0</releaseinfo>`
- UI concepts documented via labels/menu items:
  - `Ohranjaj zgodovino`
  - `Počisti zgodovino` menu with forget-time options
  - tracking scope options (`Za vse aplikacije`, `Ne spominjaj se`, `Samo za posebne aplikacije`)
  - blacklist toggle (`Aplikacije na črnem seznamu, ki niso na seznamu`)

### Dependencies
- KDE DocBook stack:
  - DOCTYPE: `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - DTD file: `dtd/kdedbx45.dtd`
- Entity usage from shared KDE docs infrastructure:
  - `&language;`
  - `&plasma;`
- Translation ownership is in `po/sl/...` and depends on upstream source-doc structure.

### Integration role
This file is the Slovenian localized help content consumed by KDE documentation tooling and surfaced as contextual/manual help for the `kcm_recentFiles` settings module in Plasma desktop docs.

### Risks
- Likely markup/content quality issues in this snippet:
  - stray text fragment `guimenuitem` after “Pozabi zadnji dve uri” suggests tag/text corruption.
  - multiple missing spaces in visible strings (`Počistizgodovino`, `Pozabizadnjo uro`) may be localization formatting defects.
- If malformed XML is present, doc build/validation may fail; if merely textual corruption, rendered help quality degrades.

### Study notes
- Validate this file with XML/DocBook linting (`xmllint` + KDE doc build pipeline).
- Diff against source language/original `kcm_recentFiles` doc to confirm intended tag structure and option names.
- Verify Slovenian UI label wording against actual Plasma 6 UI strings for consistency.


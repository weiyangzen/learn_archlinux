# Research: sources/desktop/plasma-desktop/po/id/docs/kcontrol/paths/index.docbook

Source group: `group-012096-573a57fdb407`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/id/docs/kcontrol/paths/index.docbook`

**Purpose**
- Indonesian DocBook article for the Plasma “Paths/Locations” KCM documentation.
- Explains user-facing meaning of configurable default folders (Desktop, Autostart, Documents, Downloads, Movies, Pictures, Music) and what happens when applying path changes.

**Important symbols / configuration**
- `<!DOCTYPE article ... "dtd/kdedbx45.dtd">`: KDE DocBook variant dependency.
- Entity toggles:
  - `% Indonesian "INCLUDE"`: enables Indonesian language entity set.
  - `% addindex "IGNORE"`: disables index additions in this doc.
- `<article id="paths" lang="&language;">`: document identity + language bound through entity expansion.
- Metadata anchors:
  - `<date>10-12-2018</date>`
  - `<releaseinfo>Plasma 5.14</releaseinfo>`
  - translator credit in `<othercredit role="translator">`.
- UI semantic tags used for tooling/formatting: `<guilabel>`, `<guibutton>`, `<filename class="directory">`.
- Screenshot asset reference: `fileref="paths.png"`.

**Dependencies**
- KDE DocBook DTD and entity resolution (`&language;`, `&plasma;`, `&kde;`).
- Local image asset `paths.png`.
- KDE documentation build/localization pipeline for `po/id/docs/...`.

**Integration role**
- Serves as localized help content for the Plasma System Settings “Paths/Locations” module (`kcontrol/paths` docs subtree).
- Couples documentation text to UI labels and behavior of folder-location settings, including the “Apply” move-vs-don’t-move flow.

**Risks / maintenance concerns**
- Version staleness risk: explicitly tied to Plasma 5.14; UI/options may differ in newer Plasma.
- Terminology consistency risk: repeated use of “Alur” for “Path” may need validation against current Indonesian KDE glossary.
- UI drift risk: if labels/buttons change upstream, this localized doc can become mismatched.
- Asset risk: missing/renamed `paths.png` would degrade rendered docs.

**Study notes**
- Compare with upstream English source for semantic parity and untranslated nuance.
- Verify alignment with current XDG user-dirs behavior and current KCM wording.
- Check whether translation memory/glossary enforces preferred Indonesian term for “Path/Location” across KDE docs.


# Research: sources/desktop/plasma-desktop/po/fr/docs/kcontrol/paths/index.docbook

Source group: `group-012059-948abf4313c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/po/fr/docs/kcontrol/paths/index.docbook`

- **Purpose**: French DocBook user documentation for the Plasma System Settings module **“Emplacements”** (Paths), explaining configurable default user folders (Desktop, Documents, Downloads, Videos, Photos, Music) and migration behavior when paths change.
- **Important symbols/configuration**:  
  - `<article id="paths" lang="&language;">` identifies the KCM doc page and uses language entity indirection.  
  - DTD and locale toggles: `kdedbx45.dtd`, `% French "INCLUDE"`, `% addindex "IGNORE"`.  
  - Metadata anchors: `<date>05-09-2021</date>`, `<releaseinfo>Plasma 5.22</releaseinfo>`, KDE/Plasma keywords.  
  - UI semantics captured via `<variablelist>` + `<guilabel>` terms and `<guibutton>Appliquer</guibutton>`.  
  - Screenshot dependency: `paths.png`.
- **Dependencies**: KDE DocBook toolchain + KDE entity catalog resolution (`&plasma;`, `&kde;`, translator/reviewer entities), plus localized image asset `paths.png`.
- **Integration role**: Part of localized (`po/fr`) end-user help for Plasma Desktop; documents expected behavior of the Paths KCM and supports consistency between UI labels and help center/manual content.
- **Risks / maintenance concerns**:  
  - **Staleness risk**: release tagged Plasma 5.22; UI labels/behavior may have changed in newer Plasma versions.  
  - **Localization drift**: translated labels must stay synchronized with actual French UI strings.  
  - **Entity fragility**: unresolved translator/reviewer entities can break doc builds if global entity files change.  
  - **Behavioral mismatch risk**: note about auto-mounted drives and migration prompt must match current KCM logic.
- **Study notes**:  
  - Cross-check against upstream English source to detect translation omissions or outdated semantics.  
  - Verify that described folders map to current XDG user-dir handling in Plasma/KIO.  
  - Confirm whether the auto-mounted-drive restriction still exists in current code/UI before reusing this doc operationally.


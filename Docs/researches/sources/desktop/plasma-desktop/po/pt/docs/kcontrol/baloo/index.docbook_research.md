# Research: sources/desktop/plasma-desktop/po/pt/docs/kcontrol/baloo/index.docbook

Source group: `group-012192-40a3f2e85a57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/pt/docs/kcontrol/baloo/index.docbook`

### Purpose
Portuguese (pt) DocBook documentation page for KDE Plasma’s file-search settings module (`baloo`) in System Settings. It explains how Baloo indexing works at a user level and what defaults/exclusions apply.

### Important symbols / configuration surfaced
- Doc identity/metadata:
  - `<article id="baloo" lang="&language;">`
  - Date/release markers: `2016-08-26`, `Plasma 5.8`
- KDE entities and UI references:
  - `&systemsettings;`, `&krunner;`
  - UI labels: **Pesquisa**, **Excluir as Pastas**, **Activar a Pesquisa de Ficheiros**
- Behavioral defaults documented:
  - Default indexing scope is `$HOME`
  - Other disks/devices not indexed by default
  - Removable devices never indexed by default unless explicitly removed from excluded list
  - Global toggle to disable file search entirely

### Dependencies
- KDE DocBook toolchain:
  - `-//KDE//DTD DocBook XML V4.5-Based Variant V1.1//EN`
  - `dtd/kdedbx45.dtd`
- KDE documentation entity infrastructure (`&language;`, UI/product entities).
- Conceptual runtime dependency (documented, not implemented here): Baloo indexing service in Plasma.

### Integration role
Acts as localized end-user guidance tied to Plasma’s Baloo KCM (`kcontrol/baloo`). It bridges UI controls and expected indexing behavior for Portuguese-speaking users.

### Risks / maintenance concerns
- Potentially stale guidance (`Plasma 5.8`, 2016) vs newer Plasma/Baloo behavior.
- Localization drift risk if upstream English docs or UI labels changed.
- User confusion risk around “removing from excluded list” for removable media indexing (wording can be misread).

### Study notes
- Treat this as documentation/config UX contract, not executable logic.
- Cross-check with current upstream English `baloo` DocBook and live UI strings before relying on defaults in modern Plasma.
- Verify whether `$HOME`-only default and removable-device policy still match current Baloo implementation.


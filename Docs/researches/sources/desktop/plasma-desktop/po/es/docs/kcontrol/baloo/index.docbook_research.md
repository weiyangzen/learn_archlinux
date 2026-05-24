# Research: sources/desktop/plasma-desktop/po/es/docs/kcontrol/baloo/index.docbook

Source group: `group-012023-5f09705120aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/es/docs/kcontrol/baloo/index.docbook`

### Purpose
Spanish DocBook documentation page for the Plasma System Settings **File Search** module (Baloo). It explains user-facing indexing behavior, toggles, and folder-level inclusion/exclusion rules.

### Important symbols and configuration content
- XML/DocBook structure:
  - `<!DOCTYPE ... kdedbx45.dtd>` (KDE DocBook variant)
  - `<article id="baloo" lang="&language;">`
  - Entity switches: `% addindex "IGNORE"`, `% Spanish "INCLUDE"`
- Metadata:
  - `<date>2023-01-30</date>`
  - `<releaseinfo>Plasma 5.27</releaseinfo>`
  - Author/translator credits and keywords
- Core UI options documented:
  - `Activar búsqueda de archivos`
  - `Indexar también el contenido de los archivos`
  - `Indexar archivos y carpetas ocultos`
- Folder-specific behavior:
  - Default indexing is `$HOME` only
  - Removable media is not indexed by default
  - Per-folder state: `Indexado` / `No indexado`
  - Actions: start/stop indexing a folder, remove list entry
- External reference:
  - `https://community.kde.org/Baloo/Configuration`

### Dependencies
- KDE documentation toolchain and DTD/entity resolution (`kdedbx45.dtd`, shared entities like `&systemsettings;`, `&krunner;`, `&dolphin;`, `&kde;`, `&plasma;`, `&kfind;`).
- Baloo feature behavior as implemented in Plasma (doc describes these runtime options).
- External KDE community wiki page for advanced configuration details.

### Integration role
- Serves as localized help content for the Baloo KCM (`kcontrol`) in Plasma Desktop.
- Bridges UI controls in System Settings with expected indexing behavior across KDE apps (Dolphin, KRunner, Search widget).

### Risks / maintenance concerns
- Version drift: content is tied to Plasma 5.27; UI/behavior may differ in later Plasma releases.
- Localization quality risk: small textual issues exist (e.g., duplicated “usar usar”).
- External link fragility: community wiki URL may change or become stale.
- Entity dependency risk: build/render failure if shared KDE entities are missing or renamed.

### Study notes
- Compare against the source (likely English canonical DocBook) to detect untranslated or outdated option text.
- Validate that documented defaults (`$HOME`, removable media exclusion, hidden-file handling) still match current Baloo/KCM behavior.
- Check nearby locale files for consistency of option labels and terminology.

